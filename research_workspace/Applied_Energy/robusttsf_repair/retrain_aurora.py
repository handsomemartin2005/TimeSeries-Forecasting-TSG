"""Retrain Aurora with causal historical point repair and a paired TCRG control."""
from argparse import ArgumentParser
import hashlib
import json
from pathlib import Path
import sys
import time

import numpy as np
import pandas as pd
from PIL import Image
import torch

from followup import PREPARED, short_spike_history, shifted_load
from screen import ROOT, TARGETS, baseline_scores, features, fit_mae, history_windows, synthetic_observations

sys.path.insert(0, str(ROOT / "weight_ablation"))
import run as ablation
from aurora.configuration_aurora import AuroraConfig
from aurora.modeling_aurora import AuroraForPrediction
from aurora.ts_generation_mixin import TSGenerationMixin

HERE = Path(__file__).resolve().parent
OUT = HERE / "retrain_results"
CONTEXT = PREPARED.parent / "context.json"
DEVICE = "cuda"
HISTORY = 30
HORIZON = 7
BATCH = 48
EPOCHS = 10
LEARNING_RATE = 1e-4
FOLDS = {
    "earlier": ("2024-05-01", "2024-09-01", "2025-01-05", (5252,)),
    "later": ("2025-02-03", "2025-06-08", "2025-10-12", (5252, 5253, 5254)),
}
TRAIN_NOISE_SEED = 1009
STRESS_SEEDS = (1051, 1052, 1053, 1054, 1055)
ARMS = ("aurora_tcrg", "aurora_tcrg_repair")


def prepare(raw_cache, fold):
    dates = raw_cache["dates"]
    start_val, start_test, end_test, _ = FOLDS[fold]
    val, test, end = np.searchsorted(dates, [start_val, start_test, end_test])
    raw = raw_cache["raw"][:end]
    mean = np.nanmean(raw[:val], axis=0)
    scale = np.nanstd(raw[:val], axis=0)
    initial_origins = raw_cache["origins"]
    covers = (initial_origins + HORIZON) <= np.where(initial_origins < val, val,
                                                      np.where(initial_origins < test, test, end))
    context_rows = np.flatnonzero(covers)
    origins = initial_origins[context_rows]
    splits = np.where(origins < val, "train", np.where(origins < test, "validation", "test"))
    boundaries = (0, val, test, end)

    train_noise, _, _ = synthetic_observations(raw, boundaries, scale, TRAIN_NOISE_SEED, "spikes")
    observed_sets = {("native", 0): raw, ("augmentation", TRAIN_NOISE_SEED): train_noise}
    targets = {}
    for seed in STRESS_SEEDS:
        spikes, _, _ = synthetic_observations(raw, boundaries, scale, seed, "spikes")
        changes, _ = shifted_load(raw, boundaries, scale, seed)
        observed_sets[("spikes", seed)] = spikes
        observed_sets[("regime", seed)] = changes
        targets[("regime", seed)] = changes

    labels = history_windows(((raw - mean) / scale), origins + HORIZON, HORIZON)
    clean_normalized = (raw - mean) / scale
    inputs = {}
    for key, observed in observed_sets.items():
        normalized = (observed - mean) / scale
        plain = history_windows(normalized, origins, HISTORY)
        repaired = []
        for sector in range(raw.shape[1]):
            r, _, confirmed, _ = short_spike_history(
                normalized[:, sector], origins, val, HISTORY, calibration_series=clean_normalized[:, sector]
            )
            if confirmed[:, -1].any() or not np.array_equal(r[:, -1], plain[:, -1, sector]):
                raise RuntimeError("Latest observation was changed before confirmation")
            repaired.append(r)
        if key[0] in ("native", "augmentation"):
            weights, _ = baseline_scores(plain, splits == "train")
        else:
            weights = None
        inputs[key] = (observed, plain, np.stack(repaired, axis=2), weights)

    print(f"{fold}: " + str(dict(zip(*np.unique(splits, return_counts=True)))), flush=True)
    return dates, raw, mean, scale, origins, splits, context_rows, labels, inputs, targets


def device(data, dtype=torch.float32):
    return torch.as_tensor(data, dtype=dtype, device=DEVICE)


def install_context_cache(model, texts, clean_windows, train_indices):
    """Cache fixed encoder outputs. Projections and attention still train in Aurora."""
    encoder = model.model
    model.eval()
    text = encoder.TextEncoder
    vision = encoder.VisionEncoder
    tokens = TSGenerationMixin.tokenizer(texts, padding="max_length", truncation=True,
                                           max_length=125, return_tensors="pt")
    tokens = {key: value.to(DEVICE) for key, value in tokens.items()}
    white = Image.new("RGB", (224, 224), "white")
    with torch.no_grad():
        text_features = []
        for start in range(0, len(texts), 24):
            batch = {key: value[start:start + 24] for key, value in tokens.items()}
            text_features.append(text.extract_bert_features(batch)[2])
        text_features = torch.cat(text_features)
        patch = vision.extract_vit_features(vision.processor([white], type="real").to(DEVICE))[1]

        original_text = text.extract_bert_features
        original_vision = vision.extract_vit_features
        original_processor = vision.processor.forward

        def enable_cache():
            text.extract_bert_features = lambda batch: (None, None, text_features[batch["input_ids"].reshape(-1)], None)
            vision.extract_vit_features = lambda row_ids: (None, patch.expand(len(row_ids), -1, -1))
            vision.processor.forward = lambda row_ids, type: row_ids

        enable_cache()
        # Calibrate BatchNorm using shared clean training histories. A random
        # network in eval before this pass has poorly scaled running statistics.
        model.train()
        text.model.eval()
        vision.model.eval()
        for idx in np.array_split(train_indices, 16):
            rows = device(idx, torch.long)
            x = device(clean_windows[idx])
            model(input_ids=x, labels=x[:, -HORIZON:], robust_weight=torch.ones(len(idx), device=DEVICE),
                  text_input_ids=rows[:, None], vision_ids=rows)
        model.eval()

        # Compare cached and direct evaluation after the common calibration.
        check_rows = train_indices[:BATCH]
        examples = device(clean_windows[check_rows])
        cached = predict_batch(model, examples, device(check_rows, torch.long))
        text.extract_bert_features = original_text
        vision.extract_vit_features = original_vision
        vision.processor.forward = original_processor
        expected = model(
            input_ids=examples, vision_ids=[white] * len(check_rows), max_output_length=HORIZON,
            prediction_head="linear", **{f"text_{key}": value[check_rows] for key, value in tokens.items()},
        ).logits[:, 0]
        torch.testing.assert_close(cached, expected, rtol=0.002, atol=0.001)
        enable_cache()


def predict_batch(model, x, context_ids):
    return model(input_ids=x, text_input_ids=context_ids[:, None], vision_ids=context_ids,
                 max_output_length=HORIZON, prediction_head="linear").logits[:, 0]


def predict(model, x, rows):
    model.eval()
    with torch.no_grad():
        return torch.cat([predict_batch(model, batch, context) for batch, context in
                          zip(x.split(BATCH), rows.split(BATCH))])


def training_state(model):
    names = {name for name, value in model.named_parameters() if value.requires_grad}
    names.update(name for name, _ in model.named_buffers())
    return {name: value.detach().clone() for name, value in model.state_dict().items() if name in names}


def fit(model, dataset, sector, arm, seed, ckpt):
    _, _, _, _, origins, splits, _, labels, inputs, _ = dataset
    idx = 2 if arm.endswith("_repair") else 1
    train = np.flatnonzero(splits == "train")
    val = np.flatnonzero(splits == "validation")
    y = device(labels[:, :, sector])
    all_rows = device(np.arange(len(origins)), torch.long)

    # Same clean and corrupted histories and unchanged labels in the two arms.
    native = inputs[("native", 0)]
    noise = inputs[("augmentation", TRAIN_NOISE_SEED)]
    x_train = torch.cat([device(s[idx][train, :, sector]) for s in (native, noise)])
    weights = torch.cat([device(s[3][train]) for s in (native, noise)])
    context_rows = all_rows[np.tile(train, 2)]
    x_val = [device(s[idx][val, :, sector]) for s in (native, noise)]
    optimizer = torch.optim.AdamW((p for p in model.parameters() if p.requires_grad), lr=LEARNING_RATE,
                                  weight_decay=0.01, betas=(0.9, 0.95), fused=True)
    RNG = torch.Generator().manual_seed(seed)
    ablation.seed_all(seed)
    history = []
    best = float("inf")
    started = time.perf_counter()
    for epoch in range(1, EPOCHS + 1):
        model.train()
        model.model.TextEncoder.model.eval()
        model.model.VisionEncoder.model.eval()
        losses = []
        for batch in torch.randperm(len(x_train), generator=RNG).split(BATCH):
            rows = context_rows[batch]
            optimizer.zero_grad(set_to_none=True)
            loss = model(input_ids=x_train[batch], labels=y[rows], robust_weight=weights[batch],
                         text_input_ids=rows[:, None], vision_ids=rows).loss
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            optimizer.step()
            losses.append(loss.detach())
        avg_loss = torch.stack(losses).mean().item()
        val_maes = [float((predict(model, x, all_rows[val])[:, 0] - y[val, 0]).abs().mean()) for x in x_val]
        selection = np.mean(val_maes)
        if not np.isfinite([avg_loss, selection]).all():
            raise RuntimeError("Nonfinite training loss or validation MAE")
        if selection < best:
            best = selection
            best_epoch = epoch
            best_state = training_state(model)
        history.append({"epoch": epoch, "loss": avg_loss, "val_native_mae_scaled": val_maes[0],
                        "val_spikes_mae_scaled": val_maes[1], "seconds": time.perf_counter() - started})
        if epoch in (1, EPOCHS):
            print(f"{ckpt.name}, epoch {epoch}, validation MAE {selection:.4f}, elapsed {history[-1]['seconds']:.1f}s",
                  flush=True)
    pd.DataFrame(history).to_csv(ckpt / "training.csv", index=False)
    torch.save({name: value.cpu() for name, value in best_state.items()}, ckpt / "best_trainable.pt")
    model.load_state_dict(best_state, strict=False)
    return best_epoch


def record_test(model, dataset, fold, sector, arm, init_seed):
    dates, raw, mean, scale, origins, splits, _, labels, inputs, targets = dataset
    te = np.flatnonzero(splits == "test")
    tr = np.flatnonzero(splits == "train")
    rows = device(te, torch.long)
    idx = 2 if arm.endswith("_repair") else 1
    native = inputs[("native", 0)]
    if model is None:
        x = features(native[1][:, :, sector], origins, dates)
        beta = fit_mae(x[None, tr], labels[tr, 0, sector], native[3][tr])
    predictions = []
    for (scenario, stress_seed), (observed, plain, repaired, _) in inputs.items():
        if scenario == "augmentation":
            continue
        if model is None:
            p = features(plain[te, :, sector], origins[te], dates) @ beta * scale[sector] + mean[sector]
            p = (p + observed[origins[te] - 1, sector]) / 2
        else:
            window = (repaired if idx == 2 else plain)[te, :, sector]
            p = predict(model, device(window), rows)[:, 0].cpu().numpy() * scale[sector] + mean[sector]
        if scenario == "spikes":
            changed = ~np.isclose(raw[:, sector], observed[:, sector], equal_nan=True)
            recent = history_windows(changed, origins[te], HISTORY)[:, -7:].any(axis=1)
        else:
            recent = np.zeros(len(te), dtype=bool)
        truth = targets.get((scenario, stress_seed), raw)[origins[te], sector]
        predictions.append(pd.DataFrame({
            "fold": fold, "sector": TARGETS[sector], "init_seed": init_seed, "method": arm,
            "scenario": scenario, "stress_seed": stress_seed, "date": dates[origins[te]],
            "y_true": truth, "y_pred": np.maximum(p, 0), "recent_contamination": recent,
            "inputs_changed": (plain[te, :, sector] != repaired[te, :, sector]).any(axis=1),
        }))
    return pd.concat(predictions, ignore_index=True)


def summarize(output):
    paths = sorted(output.glob("*/predictions.csv"))
    predictions = pd.concat([pd.read_csv(p) for p in paths], ignore_index=True)
    keys = ["fold", "sector", "init_seed", "method", "scenario", "stress_seed"]
    assert not predictions.duplicated(keys + ["date"]).any()
    assert predictions.groupby([k for k in keys if k not in ("method", "init_seed")] + ["date"]).y_true.nunique().eq(1).all()
    assert np.isfinite(predictions[["y_pred", "y_true"]]).all().all()
    predictions["ae"] = (predictions.y_pred - predictions.y_true).abs()
    positive = predictions.y_true.abs().where(predictions.y_true.abs() > 1e-8)
    predictions["ape"] = 100 * predictions.ae / positive
    reports = []
    for name, frame in (("all", predictions), ("recent_contamination", predictions[predictions.recent_contamination])):
        metrics = frame.groupby(keys).agg(
            mae=("ae", "mean"), mape=("ape", "mean"), mape_n=("ape", "count"), n=("ae", "size")
        ).reset_index()
        reports.append(metrics.assign(subset=name))
    metrics = pd.concat(reports, ignore_index=True)
    metrics.to_csv(output / "metrics.csv", index=False)
    primary = metrics.groupby(["fold", "scenario", "subset", "method"]).agg(
        mae=("mae", "mean"), mape=("mape", "mean"), pairs=("mae", "size")
    )
    primary.to_csv(output / "summary.csv")


def run(args):
    ablation.seed_all(0)
    torch.set_float32_matmul_precision("highest")
    ctx = json.loads(CONTEXT.read_text(encoding="utf-8"))
    if any(ctx["images"]):
        raise RuntimeError("Fixed vision cache expects the archived placeholder-image protocol")
    with np.load(PREPARED) as source:
        loaded = {key: source[key] for key in source.files}
    args.output.mkdir(parents=True, exist_ok=True)
    manifest = {
        "folds": FOLDS, "batch": BATCH, "epochs": EPOCHS, "lr": LEARNING_RATE,
        "training_noise_seed": TRAIN_NOISE_SEED, "test_stress_seeds": STRESS_SEEDS,
        "data_sha256": hashlib.sha256(PREPARED.read_bytes()).hexdigest(),
        "aurora_source_sha256": hashlib.sha256((ablation.ROOT / "teamC_aurora/aurora/modeling_aurora.py").read_bytes()).hexdigest(),
        "retrain_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "repair_source_sha256": hashlib.sha256((HERE / "followup.py").read_bytes()).hexdigest(),
        "selection": "mean next-day validation MAE on native and one augmented view",
        "repair_threshold_calibration": "unaltered training period in each split, shared for both native and synthetic histories",
    }
    path = args.output / "protocol.json"
    if path.exists() and json.loads(path.read_text(encoding="utf-8")) != json.loads(json.dumps(manifest)):
        raise RuntimeError("Output already uses a different experiment configuration")
    ablation.dump(path, manifest)
    cfg = AuroraConfig.from_json_file(str(ablation.ROOT / "teamC_aurora/aurora/config.json"))
    for fold in args.folds:
        dataset = prepare(loaded, fold)
        context_rows = dataset[6]
        for sector in range(len(TARGETS)):
            folder = args.output / f"{fold}__{TARGETS[sector]}__equal_numeric"
            folder.mkdir(exist_ok=True)
            record_test(None, dataset, fold, sector, "equal_numeric", 0).to_csv(folder / "predictions.csv", index=False)
        for seed in FOLDS[fold][-1]:
            for sector, target in enumerate(TARGETS):
                folders = {arm: args.output / f"{fold}__{target}__{seed}__{arm}" for arm in ARMS}
                pending = [arm for arm in ARMS if not (folders[arm] / "predictions.csv").exists()]
                if not pending:
                    continue
                ablation.seed_all(seed)
                model = AuroraForPrediction(cfg).to(DEVICE)
                texts = [ctx["texts"][ablation.TARGETS[sector]][row] for row in context_rows]
                clean = dataset[8][("native", 0)][1][:, :, sector]
                install_context_cache(model, texts, clean, np.flatnonzero(dataset[5] == "train"))
                initial = training_state(model)
                for arm in pending:
                    folder = folders[arm]
                    folder.mkdir(exist_ok=True)
                    model.load_state_dict(initial, strict=False)
                    selected_epoch = fit(model, dataset, sector, arm, seed, folder)
                    outputs = record_test(model, dataset, fold, sector, arm, seed)
                    outputs["best_epoch"] = selected_epoch
                    staged = folder / "predictions.tmp"
                    outputs.to_csv(staged, index=False)
                    staged.replace(folder / "predictions.csv")
                del model, initial
                summarize(args.output)
                torch.cuda.empty_cache()


if __name__ == "__main__":
    ap = ArgumentParser()
    ap.add_argument("--folds", choices=tuple(FOLDS), nargs="+", default=["later", "earlier"])
    ap.add_argument("--output", type=Path, default=OUT)
    args = ap.parse_args()
    run(args)
