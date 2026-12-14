"""End-to-end paired fine-tuning from the existing Aurora TCRG checkpoint."""
from argparse import ArgumentParser
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch

import retrain_aurora as base

ARCHIVE = base.ROOT / "weight_ablation/results"
OUT = base.HERE / "warmstart_results"
SEEDS = (5252, 5253, 5254)


def run(output):
    base.EPOCHS = 6
    base.LEARNING_RATE = 2e-5
    torch.set_float32_matmul_precision("highest")
    context = json.loads(base.CONTEXT.read_text(encoding="utf-8"))
    if any(context["images"]):
        raise RuntimeError("Fixed vision cache expects the archived placeholder-image protocol")
    with np.load(base.PREPARED) as source:
        data = base.prepare({key: source[key] for key in source.files}, "later")
    output.mkdir(parents=True, exist_ok=True)
    files = {
        path.name: hashlib.sha256(path.read_bytes()).hexdigest()
        for path in (Path(__file__), Path(base.__file__), Path(base.PREPARED), base.HERE / "followup.py")
    }
    manifest = {
        "epochs": base.EPOCHS, "lr": base.LEARNING_RATE, "batch": base.BATCH,
        "folds": {"later": [*base.FOLDS["later"][:3], list(SEEDS)]},
        "test_stress_seeds": list(base.STRESS_SEEDS), "source_sha256": files,
    }
    path = output / "protocol.json"
    if path.exists() and json.loads(path.read_text(encoding="utf-8")) != manifest:
        raise RuntimeError("Output already uses a different experiment configuration")
    base.ablation.dump(path, manifest)
    cfg = base.AuroraConfig.from_json_file(str(base.ablation.ROOT / "teamC_aurora/aurora/config.json"))
    for sector in range(len(base.TARGETS)):
        folder = output / f"later__{base.TARGETS[sector]}__equal_numeric"
        folder.mkdir(exist_ok=True)
        base.record_test(None, data, "later", sector, "equal_numeric", 0).to_csv(folder / "predictions.csv", index=False)
    for seed in SEEDS:
        for sector, key in enumerate(base.ablation.TARGETS):
            sector_name = base.TARGETS[sector]
            folder = ARCHIVE / f"{key}__tail7__seed{seed}"
            paths = {arm: output / f"later__{sector_name}__{seed}__{arm}" for arm in base.ARMS}
            pending = [arm for arm in base.ARMS if not (paths[arm] / "predictions.csv").exists()]
            if not pending:
                continue
            base.ablation.seed_all(seed)
            model = base.AuroraForPrediction(cfg)
            archive = json.loads((folder / "result.json").read_text(encoding="utf-8"))
            init_digest = hashlib.sha256()
            for name, tensor in model.state_dict().items():
                init_digest.update(name.encode())
                init_digest.update(tensor.detach().contiguous().numpy().tobytes())
            if init_digest.hexdigest() != archive["initial_model_sha256"]:
                raise RuntimeError("Frozen encoder initialization differs from original checkpoint")
            state = torch.load(folder / "best_trainable.pt", map_location="cpu", weights_only=True)
            model.load_state_dict(state, strict=False)
            model.to(base.DEVICE)
            texts = [context["texts"][key][row] for row in data[6]]

            # Calibrate the cached inference path and then restore the already
            # trained running statistics from the checkpoint.
            base.install_context_cache(
                model, texts, data[8][("native", 0)][1][:, :, sector], np.flatnonzero(data[5] == "train")
            )
            model.load_state_dict(state, strict=False)
            initial = base.training_state(model)
            source_state_sha = hashlib.sha256((folder / "best_trainable.pt").read_bytes()).hexdigest()
            for arm in pending:
                job = paths[arm]
                job.mkdir(exist_ok=True)
                model.load_state_dict(initial, strict=False)
                best = base.fit(model, data, sector, arm, seed, job)
                preds = base.record_test(model, data, "later", sector, arm, seed)
                preds["best_epoch"] = best
                preds["initial_checkpoint_sha256"] = source_state_sha
                tmp = job / "predictions.tmp"
                preds.to_csv(tmp, index=False)
                tmp.replace(job / "predictions.csv")
            del model, initial, state
            base.summarize(output)
            torch.cuda.empty_cache()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path, default=OUT)
    run(parser.parse_args().output)
