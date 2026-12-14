"""Audit matched retraining predictions and report the change caused by repair."""
from argparse import ArgumentParser
import json
from pathlib import Path

import numpy as np
import pandas as pd


def audit(folder):
    protocol = json.loads((folder / "protocol.json").read_text(encoding="utf-8"))
    sectors = ("agriculture", "residential", "commercial_industrial")
    methods = ("aurora_tcrg", "aurora_tcrg_repair", "equal_numeric")
    files = []
    for fold, (_, start, stop, seeds) in protocol["folds"].items():
        for sector in sectors:
            jobs = [(method, seed, f"{fold}__{sector}__{seed}__{method}")
                    for seed in seeds for method in methods[:2]]
            jobs.append(("equal_numeric", 0, f"{fold}__{sector}__equal_numeric"))
            for method, seed, directory in jobs:
                job = folder / directory
                table = pd.read_csv(job / "predictions.csv")
                for col, value in (("fold", fold), ("sector", sector), ("method", method), ("init_seed", seed)):
                    assert table[col].eq(value).all(), (directory, col)
                assert table.date.min() >= start and table.date.max() < stop
                assert set(table.scenario) == {"native", "spikes", "regime"}
                assert table.groupby("scenario").stress_seed.nunique().to_dict() == {
                    "native": 1, "regime": len(protocol["test_stress_seeds"]), "spikes": len(protocol["test_stress_seeds"])
                }
                if method != "equal_numeric":
                    assert (job / "best_trainable.pt").stat().st_size > 0
                    assert int(table.best_epoch.iloc[0]) <= protocol["epochs"]
                files.append(table)

    table = pd.concat(files, ignore_index=True)
    assert len(files) == len(list(folder.glob("*/predictions.csv")))
    keys = ["fold", "sector", "scenario", "stress_seed", "date"]
    assert not table.duplicated(keys + ["init_seed", "method"]).any()
    assert table.groupby(keys).y_true.nunique().eq(1).all()
    assert table.groupby(keys).recent_contamination.nunique().eq(1).all()
    assert table.groupby(keys).inputs_changed.nunique().eq(1).all()
    assert np.isfinite(table[["y_pred", "y_true"]]).all().all()
    for fold, part in table.groupby("fold"):
        expected = 1 + 2 * len(protocol["folds"][fold][-1])
        assert part.groupby(keys).size().eq(expected).all()

    matched = table[table.method != "equal_numeric"].pivot(
        index=keys + ["init_seed", "y_true", "recent_contamination", "inputs_changed"],
        columns="method", values="y_pred",
    ).reset_index()
    for method in methods[:2]:
        matched[method] = (matched[method] - matched.y_true).abs()
    group_cols = ["fold", "sector", "init_seed", "scenario", "stress_seed"]
    details = []
    subsets = (("all", matched), ("recent_contamination", matched[matched.recent_contamination]),
               ("confirmed_repair_in_history", matched[matched.inputs_changed]))
    for subset, frame in subsets:
        comparison = frame.groupby(group_cols).agg(
            control_mae=("aurora_tcrg", "mean"), repair_mae=("aurora_tcrg_repair", "mean"),
            days=("y_true", "size"),
        ).reset_index()
        comparison["mae_delta_pct"] = 100 * (comparison.repair_mae / comparison.control_mae - 1)
        details.append(comparison.assign(subset=subset))
    details = pd.concat(details, ignore_index=True)
    details.to_csv(folder / "paired_changes.csv", index=False)
    mean = details.groupby(["fold", "scenario", "subset"]).agg(
        mean_paired_mae_delta_pct=("mae_delta_pct", "mean"),
        pairs_improved=("mae_delta_pct", lambda values: int((values < 0).sum())),
        pairs=("mae_delta_pct", "size"),
        average_days=("days", "mean"),
    ).reset_index()
    mean.to_csv(folder / "paired_summary.csv", index=False)
    print(f"Verified {len(files)} runs and {len(table)} predictions")
    print(table.drop_duplicates(["fold", "date"]).groupby("fold").date.agg(["min", "max", "size"]).to_string())
    print(mean.round(4).to_string(index=False))


if __name__ == "__main__":
    ap = ArgumentParser()
    ap.add_argument("folder", type=Path)
    audit(ap.parse_args().folder)
