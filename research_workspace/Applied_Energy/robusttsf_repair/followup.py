"""Follow-up comparison of causal point repair and forecast blending."""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np
import pandas as pd

from screen import (
    ROOT, TARGETS, SEEDS, baseline_scores, features, fit_mae, history_windows,
    synthetic_observations,
)

HERE = Path(__file__).resolve().parent
PREPARED = ROOT / "weight_ablation/prepared/prepared.npz"
OUTPUT = HERE / "followup_results"


def short_spike_history(series, origins, train_end, length, *, calibration_series=None):
    """Repair a large isolated reversal once its following observation is available."""
    starts = origins[:, None] - np.arange(length, 0, -1)
    windows = series[starts]
    rolling = pd.Series(series).shift(1).rolling(7, min_periods=5).median().to_numpy()
    calibration = series if calibration_series is None else calibration_series
    deltas = np.diff(calibration[:train_end])
    daily_scale = max(1e-6, 1.4826 * np.nanmedian(np.abs(deltas - np.nanmedian(deltas))))
    before = np.roll(series, 1)
    after = np.roll(series, -1)
    previous_move = series - before
    following_move = after - series
    midpoint = (before + after) / 2
    signal = (
        (np.abs(previous_move) > 3.0 * daily_scale)
        & (np.abs(following_move) > 3.0 * daily_scale)
        & (previous_move * following_move < 0)
        & (np.abs(before - after) <= 1.5 * daily_scale)
        & (np.abs(midpoint - rolling) <= 2.0 * daily_scale)
    )
    signal[[0, -1]] = False
    confirmed = signal[starts] & (starts + 1 < origins[:, None])
    # Half-repair keeps some of the initial excursion to hedge against brief genuine peaks.
    repaired = np.where(confirmed, 0.5 * (windows + midpoint[starts]), windows)
    latest = windows[:, -1]
    latest_baseline = np.median(windows[:, -7:-1], axis=1)
    stable = np.median(np.abs(windows[:, -7:-1] - latest_baseline[:, None]), axis=1) <= daily_scale
    latest_spike = stable & (np.abs(latest - latest_baseline) > 4.0 * daily_scale)
    hesitant = repaired.copy()
    hesitant[latest_spike, -1] = (latest[latest_spike] + latest_baseline[latest_spike]) / 2
    return repaired, hesitant, confirmed, latest_spike


def shifted_load(raw, boundaries, scale, seed):
    rng = np.random.default_rng(seed)
    shifted = raw.copy()
    regimes = np.zeros(raw.shape, dtype=bool)
    for start, end in zip(boundaries[:-1], boundaries[1:]):
        for sector, unit in enumerate(scale):
            sections = np.array_split(np.arange(start + 14, end - 26), 3)
            for section in sections:
                begin = rng.choice(section)
                length = rng.integers(10, 19)
                shift = rng.uniform(0.5, 1.5) * unit * rng.choice([-1, 1])
                shifted[begin:begin + length, sector] = np.maximum(
                    raw[begin:begin + length, sector] + shift, 0
                )
                regimes[begin:begin + length, sector] = True
    return shifted, regimes


def run_spike_screen(cache):
    dates, raw, origins, splits, mean, scale = [
        cache[key] for key in ("dates", "raw", "origins", "splits", "mean", "scale")
    ]
    train = splits == "train"
    test = splits == "test"
    boundaries = [0, origins[splits == "validation"][0], origins[test][0], len(raw)]
    length = 30
    records = []
    for scenario in ("native", "spikes", "regime"):
        for seed in (0,) if scenario == "native" else SEEDS:
            target = raw
            contamination = np.zeros(raw.shape, dtype=bool)
            regime = np.zeros(raw.shape, dtype=bool)
            if scenario == "spikes":
                observed, _, _ = synthetic_observations(raw, boundaries, scale, seed, "spikes")
                contamination = ~np.isclose(observed, raw, atol=1e-8, rtol=0, equal_nan=True)
            elif scenario == "regime":
                observed, regime = shifted_load(raw, boundaries, scale, seed)
                target = observed
            else:
                observed = raw
            normalized = (observed - mean) / scale
            windows = history_windows(normalized, origins, length)
            if scenario == "native":
                soft = cache["w_tail7"]
            else:
                soft, _ = baseline_scores(windows, train)

            for sector, name in enumerate(TARGETS):
                raw_windows = windows[:, :, sector]
                y = (target[origins, sector] - mean[sector]) / scale[sector]
                plain = features(raw_windows, origins, dates)
                confirmed, tentative, changes, latest = short_spike_history(
                    normalized[:, sector], origins, boundaries[1], length
                )
                confirmed_x = features(confirmed, origins, dates)
                tentative_x = features(tentative, origins, dates)
                # Test the inference edit with the same fitted weights first.
                # Train+test repair adds the matching preprocessing during fitting.
                cases = {
                    "tcrg_soft": (plain, plain),
                    "confirmed_inference": (plain, confirmed_x),
                    "confirmed_train_and_inference": (confirmed_x, confirmed_x),
                    "tentative_latest": (confirmed_x, tentative_x),
                }
                recent = history_windows(contamination[:, sector], origins, length)[:, -7:].any(axis=1)
                near_transition = (regime[origins, sector] != regime[origins - 1, sector])
                near_transition |= regime[origins - 1, sector] != regime[origins - 3, sector]
                for method, (fit_x, predict_x) in cases.items():
                    model = fit_mae(fit_x[None, train], y[train], soft[train])
                    prediction = np.maximum(predict_x[test] @ model * scale[sector] + mean[sector], 0)
                    records.append(pd.DataFrame({
                        "scenario": scenario, "seed": seed, "sector": name, "method": method,
                        "date": dates[origins[test]], "y_true": target[origins[test], sector],
                        "y_pred": prediction, "recent_contamination": recent[test],
                        "near_transition": near_transition[test],
                        "confirmed_last_7": changes[test, -7:].any(axis=1), "latest_candidate": latest[test],
                    }))
        print(f"Completed causal repair comparison for {scenario}", flush=True)

    frame = pd.concat(records, ignore_index=True)
    metrics = []
    cohorts = {"all": np.ones(len(frame), dtype=bool), "recent_contamination": frame.recent_contamination,
               "near_transition": frame.near_transition}
    for name, mask in cohorts.items():
        result = metric_rows(frame.loc[mask], ["scenario", "seed", "sector", "method"])
        result["subset"] = name
        metrics.append(result)
    metrics = pd.concat(metrics, ignore_index=True)
    group_cols = ["scenario", "seed", "sector", "subset"]
    baseline = metrics[metrics.method == "tcrg_soft"].set_index(group_cols).mae
    metrics["mae_change_pct"] = 100 * (metrics.mae / baseline.reindex(pd.MultiIndex.from_frame(
        metrics[group_cols])).to_numpy() - 1)
    frame.to_csv(OUTPUT / "causal_repair_predictions.csv", index=False)
    metrics.to_csv(OUTPUT / "causal_repair_metrics.csv", index=False)
    metrics.groupby(["scenario", "subset", "method"])[["mae_change_pct", "mape", "n"]].mean().to_csv(
        OUTPUT / "causal_repair_summary.csv"
    )


def metric_rows(frame, group):
    frame = frame.copy()
    assert np.isfinite(frame[["y_true", "y_pred"]]).all().all()
    frame["ae"] = (frame.y_true - frame.y_pred).abs()
    frame["ape"] = 100 * frame.ae / frame.y_true.abs().where(frame.y_true.abs() > 1e-8)
    return frame.groupby(group).agg(
        mae=("ae", "mean"), mape=("ape", "mean"), n=("ae", "size"), valid_mape=("ape", "count")
    ).reset_index()


def blend_results(source, cache):
    forecasts = pd.read_csv(source)
    assert set(forecasts.split) == {"validation", "test"}
    assert forecasts.groupby(["sector", "seed", "method"]).size().eq(239).all()
    primary = forecasts.query("method in ['aurora_tcrg_refit', 'aurora_dual_plus_tcrg']").copy()
    days, values = cache["dates"], cache["raw"]
    raw = pd.DataFrame(values, index=pd.DatetimeIndex(days), columns=TARGETS)
    numeric = pd.read_csv(HERE / "screen_results/predictions.csv").query(
        "scenario == 'native' and method == 'tcrg_soft'"
    ).set_index(["sector", "date"])
    evaluations = []
    options = []
    for (sector, seed, method), group in primary.groupby(["sector", "seed", "method"]):
        group = group.sort_values("date").reset_index(drop=True)
        table_dates = pd.DatetimeIndex(group.date)
        p = group.y_pred.to_numpy()
        y = group.y_true.to_numpy()
        day_before = raw[sector].shift(1).reindex(table_dates).to_numpy()
        simple = numeric.loc[[(sector, d) for d in group.date], "y_pred"].to_numpy()
        val = group.split.eq("validation").to_numpy()
        test = ~val
        conditions = {"aurora": p, "persistence": day_before, "lag_calendar_tcrg": simple}
        for anchor_name, anchor in (("persistence", day_before), ("lag_calendar", simple)):
            candidates = {}
            for weight in (0.25, 0.50, 0.75, 1.0):
                candidates[f"static_{weight}"] = weight * p + (1 - weight) * anchor
            for lookback in (7, 28):
                # Shift the errors by a day so every weight uses settled past labels only.
                err_p = pd.Series(np.abs(p - y)).shift(1).rolling(lookback, min_periods=3).mean()
                err_anchor = pd.Series(np.abs(anchor - y)).shift(1).rolling(lookback, min_periods=3).mean()
                score = (err_p + 1e-8) / (err_anchor + 1e-8)
                weights = (1 / (1 + score ** 2)).clip(0.05, 0.95).fillna(0.5).to_numpy()
                candidates[f"dynamic_{lookback}"] = weights * p + (1 - weights) * anchor
            for recipe, pred in candidates.items():
                options.append(pd.DataFrame({
                    "sector": sector, "seed": seed, "aurora_input": method, "anchor": anchor_name,
                    "recipe": recipe, "date": group.date, "split": group.split,
                    "y_true": y, "y_pred": pred,
                }))

        conservative = {
            "numeric_50_50": (simple + day_before) / 2,
        }
        for reference_name, reference in (("lag", simple), ("persistence", day_before)):
            for lookback in (7, 28):
                model_error = pd.Series(np.abs(p - y)).shift(1).rolling(lookback, min_periods=3).mean()
                reference_error = pd.Series(np.abs(reference - y)).shift(1).rolling(
                    lookback, min_periods=3
                ).mean()
                advantage = (reference_error - model_error) / (reference_error + 1e-8)
                weight = advantage.clip(0, 0.5).fillna(0).to_numpy()
                conservative[f"gated_{reference_name}_{lookback}"] = reference + weight * (p - reference)
        for name, pred in conservative.items():
            options.append(pd.DataFrame({
                "sector": sector, "seed": seed, "aurora_input": method, "anchor": "numeric_first",
                "recipe": name, "date": group.date, "split": group.split, "y_true": y, "y_pred": pred,
            }))
        for name, pred in (conditions | conservative).items():
            evaluations.append(pd.DataFrame({
                "sector": sector, "seed": seed, "aurora_input": method, "method": name,
                "date": group.date[test], "y_true": y[test], "y_pred": pred[test],
            }))

    choices = pd.concat(options, ignore_index=True)
    val = metric_rows(choices[choices.split == "validation"],
                      ["sector", "seed", "aurora_input", "anchor", "recipe"])
    val.to_csv(OUTPUT / "blend_validation_candidates.csv", index=False)
    val = val.groupby(["sector", "aurora_input", "anchor", "recipe"], as_index=False).mae.mean()
    # Select static and dynamic recipes independently on the earlier block,
    # across the three seeds but separately for each sector and Aurora input.
    val["family"] = val.recipe.str.split("_").str[0]
    val.loc[val["anchor"].eq("numeric_first"), "family"] = "numeric_first"
    group_keys = ["sector", "aurora_input", "family"]
    winners = val.sort_values(["mae", "anchor", "recipe"]).groupby(group_keys, as_index=False).first()
    winners.to_csv(OUTPUT / "blend_validation_selection.csv", index=False)
    for chosen in winners.itertuples():
        subset = choices[(choices.sector == chosen.sector) & (choices.aurora_input == chosen.aurora_input)
                         & (choices.anchor == chosen.anchor) & (choices.recipe == chosen.recipe)
                         & (choices.split == "test")].copy()
        subset["method"] = f"{chosen.family}_blend"
        evaluations.append(subset.drop(columns=["anchor", "recipe", "split"]))
    eval_frame = pd.concat(evaluations, ignore_index=True)
    assert not eval_frame.duplicated(["sector", "seed", "aurora_input", "method", "date"]).any()
    assert eval_frame.groupby(["sector", "seed", "aurora_input", "method"]).size().eq(120).all()
    eval_frame.to_csv(OUTPUT / "blend_predictions.csv", index=False)
    metric_rows(eval_frame, ["sector", "seed", "aurora_input", "method"]).to_csv(
        OUTPUT / "blend_metrics.csv", index=False
    )


if __name__ == "__main__":
    ap = ArgumentParser()
    ap.add_argument("mode", choices=("repair", "blend"))
    args = ap.parse_args()
    OUTPUT.mkdir(exist_ok=True)
    with np.load(PREPARED) as cache:
        if args.mode == "repair":
            run_spike_screen(cache)
        else:
            blend_results(OUTPUT / "aurora_base/predictions.csv", cache)
