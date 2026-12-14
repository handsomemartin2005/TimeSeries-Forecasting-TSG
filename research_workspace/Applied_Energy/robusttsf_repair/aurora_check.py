"""Paired Aurora forecast-head check using the archived TCRG checkpoints."""
import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from PIL import Image

from screen import TARGETS, history_windows, training_repairs

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "weight_ablation"))
import run as ablation
from aurora.configuration_aurora import AuroraConfig
from aurora.modeling_aurora import AuroraForPrediction
from aurora.ts_generation_mixin import TSGenerationMixin

PREPARED = ROOT / "weight_ablation/prepared"
ARCHIVE = ROOT / "weight_ablation/results"
OUTPUT = Path(__file__).parent / "aurora_results"
SEEDS = (5252, 5253, 5254)
DEVICE = "cuda"
BATCH_SIZE = 8
EPOCHS = 12


def extracts(model, inputs, tokens, row_indices):
    activations, forecasts = [], []
    captured = []

    def capture(_module, args):
        captured.append(args[0][:, 0].detach())

    handle = model.linear_head.register_forward_pre_hook(capture)
    try:
        with torch.no_grad():
            for start in range(0, len(inputs), BATCH_SIZE):
                rows = row_indices[start:start + BATCH_SIZE]
                history = inputs[start:start + BATCH_SIZE]
                kwargs = {f"text_{key}": values[rows] for key, values in tokens.items()}
                pred = model(input_ids=history, vision_ids=[Image.new("RGB", (224, 224), "white")] * len(rows),
                             **kwargs, max_output_length=7, prediction_head="linear").logits[:, 0]
                forecasts.append(pred)
                activations.append(captured.pop())
    finally:
        handle.remove()
    return torch.cat(activations), torch.cat(forecasts)


def head_forecast(head, hidden, history):
    return head(hidden)[:, :7] * (history.std(dim=1, unbiased=False, keepdim=True) + 1e-5) + history.mean(
        dim=1, keepdim=True
    )


def tune_head(original, hidden, histories, labels, weights, train_rows, val_rows, seed):
    head = copy.deepcopy(original).eval()
    optimizer = torch.optim.AdamW(head.parameters(), lr=2e-5, weight_decay=0.01)
    rng = torch.Generator().manual_seed(seed)
    best_loss = float("inf")
    best_state = None
    best_epoch = None
    # Use the existing checkpoint as initialization, with the same train rows,
    # matched optimizer budget, and identical held-out validation for each arm.
    for epoch in range(EPOCHS + 1):
        if epoch:
            shuffle = torch.randperm(len(train_rows), generator=rng).split(64)
            for subset in shuffle:
                rows = train_rows[subset]
                pred = head_forecast(head, hidden[rows], histories[rows])
                loss = (weights[rows] * (pred - labels[rows]).abs().mean(dim=1)).mean()
                optimizer.zero_grad(set_to_none=True)
                loss.backward()
                optimizer.step()
        with torch.no_grad():
            validation = head_forecast(head, hidden[val_rows], histories[val_rows])
            error = (validation[:, 0] - labels[val_rows, 0]).abs().mean().item()
        if error < best_loss:
            best_loss, best_epoch = error, epoch
            best_state = {key: tensor.detach().clone() for key, tensor in head.state_dict().items()}
    head.load_state_dict(best_state)
    return head, best_loss, best_epoch


def run_one(cache, context, j, seed, output, with_validation):
    sector_key = ablation.TARGETS[j]
    folder = ARCHIVE / f"{sector_key}__tail7__seed{seed}"
    raw, dates, origins, splits, mean, scale = [cache[k] for k in ("raw", "dates", "origins", "splits", "mean", "scale")]
    values = cache["values"][:, j]
    train = splits == "train"
    length = 30
    z = history_windows(values, origins, length)
    labels = values[origins[:, None] + np.arange(7)]
    repaired, counts = training_repairs(values, origins, z, labels[:, 0], train, dates, length, -mean[j] / scale[j])
    repaired = history_windows(repaired["dual"], origins, length)
    changed = train & (z != repaired).any(axis=1)
    changed_rows = np.flatnonzero(changed)
    a = torch.as_tensor(z, dtype=torch.float32, device=DEVICE)
    b = a.clone()
    b[changed_rows] = torch.as_tensor(repaired[changed_rows], dtype=torch.float32, device=DEVICE)
    y = torch.as_tensor(labels, dtype=torch.float32, device=DEVICE)
    soft = torch.as_tensor(cache["w_tail7"], dtype=torch.float32, device=DEVICE)
    train_rows = torch.as_tensor(np.flatnonzero(train), device=DEVICE)
    val_rows = torch.as_tensor(np.flatnonzero(splits == "validation"), device=DEVICE)
    test_rows = np.flatnonzero(splits == "test")
    ablation.seed_all(seed)
    cfg = AuroraConfig.from_json_file(str(ablation.ROOT / "teamC_aurora/aurora/config.json"))
    model = AuroraForPrediction(cfg)
    digest = hashlib.sha256()
    for name, tensor in model.state_dict().items():
        digest.update(name.encode())
        digest.update(tensor.detach().cpu().contiguous().numpy().tobytes())
    expected = json.loads((folder / "result.json").read_text(encoding="utf-8"))["initial_model_sha256"]
    if digest.hexdigest() != expected:
        raise RuntimeError("Archived checkpoint initialization could not be reproduced")
    state = torch.load(folder / "best_trainable.pt", map_location="cpu", weights_only=True)
    model.load_state_dict(state, strict=False)
    model.to(DEVICE).eval()
    tokenized = TSGenerationMixin.tokenizer(context["texts"][sector_key], padding="max_length", truncation=True,
                                           max_length=125, return_tensors="pt")
    tokens = {key: val.to(DEVICE) for key, val in tokenized.items()}
    encoded = []
    for split in ("train", "validation", "test"):
        rows = np.flatnonzero(splits == split)
        encoded.append(extracts(model, a[rows], tokens, rows))
    original_hidden, checkpoint_pred = (torch.cat(parts) for parts in zip(*encoded))
    with torch.no_grad():
        torch.testing.assert_close(head_forecast(model.linear_head, original_hidden, a), checkpoint_pred,
                                   rtol=1e-4, atol=1e-4)
    checkpoint_test = checkpoint_pred[test_rows, 0].cpu().numpy() * scale[j] + mean[j]
    verified = pd.read_csv(folder / "test_predictions.csv").query("horizon == 1")
    if not np.array_equal(verified.date.to_numpy(), dates[origins[test_rows]]):
        raise RuntimeError("Archived dates differ")
    archived_values = verified.y_pred.to_numpy()
    replay_mean_abs_gap = float(np.abs(checkpoint_test - archived_values).mean())
    if replay_mean_abs_gap > 0.01 * float(np.abs(verified.y_true - archived_values).mean()):
        raise RuntimeError(f"Replay mean absolute gap exceeds 1% of archived MAE: {replay_mean_abs_gap}")
    changed_hidden = original_hidden.clone()
    if changed_rows.size:
        changed_hidden[changed_rows], _ = extracts(model, b[changed_rows], tokens, changed_rows)

    result = []
    eval_rows = np.r_[val_rows.cpu().numpy(), test_rows] if with_validation else test_rows
    for arm, hidden, history, weights in (
        ("aurora_tcrg_archive", original_hidden, a, soft),
        ("aurora_tcrg_refit", original_hidden, a, soft),
        ("aurora_dual_plus_tcrg", changed_hidden, b, soft),
        ("aurora_no_filter_refit", original_hidden, a, torch.ones_like(soft)),
        ("aurora_dual_only_refit", changed_hidden, b, torch.ones_like(soft)),
    ):
        if arm == "aurora_tcrg_archive":
            val_pred = checkpoint_pred[val_rows, 0].cpu().numpy() * scale[j] + mean[j]
            pred = np.r_[val_pred, archived_values] if with_validation else archived_values
            val_metric = float((checkpoint_pred[val_rows, 0] - y[val_rows, 0]).abs().mean())
            epoch = 0
        else:
            head, val_metric, epoch = tune_head(model.linear_head, hidden, history, y, weights, train_rows, val_rows, seed)
            with torch.no_grad():
                pred = head_forecast(head, hidden[eval_rows], history[eval_rows])[:, 0].cpu().numpy() * scale[j] + mean[j]
        frame = pd.DataFrame({
            "sector": TARGETS[j], "seed": seed, "method": arm, "date": dates[origins[eval_rows]],
            "y_true": raw[origins[eval_rows], j], "y_pred": pred, "train_repairs": counts["dual"],
            "changed_train_windows": len(changed_rows), "best_epoch": epoch, "validation_mae": val_metric * scale[j],
            "archive_replay_mean_abs_gap": replay_mean_abs_gap,
        })
        if with_validation:
            frame["split"] = splits[eval_rows]
        result.append(frame)
    result = pd.concat(result, ignore_index=True)
    result.to_csv(output / f"{sector_key}_{seed}.csv", index=False)
    print(f"{sector_key} seed {seed} complete, {len(changed_rows)} windows changed", flush=True)
    return result


def summarize(frames, output):
    pred = pd.concat(frames, ignore_index=True)
    pred.to_csv(output / "predictions.csv", index=False)
    if "split" in pred:
        pred = pred.loc[pred.split == "test"].copy()
    pred["ae"] = np.abs(pred.y_true - pred.y_pred)
    pred["ape"] = np.abs(pred.ae / pred.y_true) * 100
    cols = ["sector", "seed", "method"]
    metrics = pred.groupby(cols).agg(
        mae=("ae", "mean"), mape=("ape", "mean"), n=("y_true", "size"),
        best_epoch=("best_epoch", "first"), validation_mae=("validation_mae", "first"),
    ).reset_index()
    metrics.to_csv(output / "metrics.csv", index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--with-validation", action="store_true")
    args = parser.parse_args()
    output = OUTPUT.parent / "followup_results/aurora_base" if args.with_validation else OUTPUT
    output.mkdir(parents=True, exist_ok=True)
    context = json.loads((PREPARED / "context.json").read_text(encoding="utf-8"))
    if any(context["images"]):
        raise RuntimeError("This archive protocol uses placeholder images for every window")
    frames = []
    with np.load(PREPARED / "prepared.npz", allow_pickle=False) as loaded:
        cache = {key: loaded[key] for key in loaded.files}
    for seed in SEEDS:
        for j, sector in enumerate(ablation.TARGETS):
            saved = output / f"{sector}_{seed}.csv"
            frames.append(pd.read_csv(saved) if saved.exists() else run_one(cache, context, j, seed, output, args.with_validation))
            summarize(frames, output)
