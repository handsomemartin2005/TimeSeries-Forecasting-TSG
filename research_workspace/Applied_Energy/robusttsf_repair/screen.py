"""Paired daily-load backtest for the three RobustTSF repair proposals."""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse
from scipy.optimize import linprog
from sklearn.linear_model import Ridge

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "weight_ablation"))
from core import fit_window_trend, position_weights, soft_weights

TARGETS = ("agriculture", "residential", "commercial_industrial")
LAGS = (1, 2, 3, 4, 5, 6, 7, 8, 14, 21, 28, 30)
SEEDS = (5252, 5253, 5254, 5255, 5256)


def features(windows, origins, dates, pending=None):
    calendar = pd.DatetimeIndex(dates[origins])
    weekday = 2 * np.pi * calendar.dayofweek.to_numpy() / 7
    annual = 2 * np.pi * calendar.dayofyear.to_numpy() / 365.25
    time = np.column_stack((np.sin(weekday), np.cos(weekday), np.sin(annual), np.cos(annual)))
    lags = windows[:, -np.array(LAGS)]
    # Put a separate coefficient on yesterday's level and regularize the remaining
    # lags as changes around it, so the same head includes persistence.
    memory = np.column_stack((lags[:, 0], lags[:, 1:] - lags[:, :1]))
    if pending is None:
        pending = np.zeros(len(windows))
    return np.column_stack((np.ones(len(windows)), memory, time, pending))


def fit_mae(views, labels, weights=None, penalty=0.013, worst=False):
    """Minimize MAE or the per-example maximum MAE over candidate histories."""
    views = np.asarray(views)
    cases, rows, cols = views.shape
    if weights is None:
        weights = np.ones(rows)
    slack_index = np.tile(np.arange(rows), cases)
    slack = sparse.csr_matrix(
        (np.ones(cases * rows), (np.arange(cases * rows), slack_index)),
        shape=(cases * rows, rows),
    )
    design = sparse.csr_matrix(views.reshape(-1, cols))
    # beta = beta_plus - beta_minus, with the intercept left unpenalized.
    upper = sparse.hstack((design, -design, -slack))
    lower = sparse.hstack((-design, design, -slack))
    beta_cost = np.r_[0.0, np.full(cols - 1, penalty)]
    signed_target = np.tile(labels, cases)
    slack_cost = weights / weights.sum()
    if not worst:
        slack_cost = np.tile(slack_cost / cases, cases)
        eye = sparse.eye(cases * rows)
        upper = sparse.hstack((design, -design, -eye))
        lower = sparse.hstack((-design, design, -eye))
    result = linprog(
        np.r_[beta_cost, beta_cost, slack_cost],
        A_ub=sparse.vstack((upper, lower)).tocsc(),
        b_ub=np.r_[signed_target, -signed_target],
        bounds=(0, None),
        method="highs",
    )
    if not result.success:
        raise RuntimeError(result.message)
    return result.x[:cols] - result.x[cols:2 * cols]


def history_windows(values, origins, length):
    return values[origins[:, None] - np.arange(length, 0, -1)]


def baseline_scores(windows, train):
    trend = np.stack(
        [[fit_window_trend(window[:, sector]) for sector in range(windows.shape[2])]
         for window in windows]
    ).transpose(0, 2, 1)
    scores = np.sum(np.abs(windows - trend) * position_weights("tail7", windows.shape[1])[None, :, None],
                    axis=(1, 2))
    soft, cutoff = soft_weights(scores, train)
    return soft, (scores <= cutoff).astype(float)


def synthetic_observations(raw, boundaries, scale, seed, kind):
    """Perturb inputs on the calendar. Immutable raw serves as next-day truth."""
    rng = np.random.default_rng(seed)
    observed = raw.copy()
    notices = np.zeros(raw.shape, dtype=np.int8)
    reference = np.full(len(raw), np.nan)
    for start, end in zip(boundaries[:-1], boundaries[1:]):
        for sector, unit in enumerate(scale):
            positions = rng.choice(np.arange(start + 8, end - 4),
                                   size=max(1, round((end - start) * 0.07)), replace=False)
            used = set()
            for day in sorted(positions):
                if not np.isfinite(raw[day, sector]):
                    continue
                if kind == "spikes":
                    magnitude = rng.uniform(0.5, 1.5) * unit
                    observed[day, sector] = max(0, raw[day, sector] + rng.choice((-1, 1)) * magnitude)
                    if np.isfinite(raw[day]).all():
                        reference[day] = raw[day].sum()
                elif not used.intersection(range(day, day + 4)) and np.isfinite(raw[day:day + 4, sector]).all():
                    # Split release over day 1 and day 3. Notifications carry direction,
                    # without giving the shifted amount or the observed original value.
                    debt = min(raw[day, sector] * 0.45, rng.uniform(0.5, 1.5) * unit)
                    first_share = rng.uniform(0.25, 0.75)
                    observed[day, sector] -= debt
                    observed[day + 1, sector] += debt * first_share
                    observed[day + 3, sector] += debt * (1 - first_share)
                    notices[day, sector] = -1
                    notices[day + 1, sector] = 1
                    notices[day + 3, sector] = 1
                    used.update(range(day, day + 4))
    return observed, notices, reference


def reference_candidates(raw_windows, reference_windows, mean, scale, sector):
    """Enumerate nonnegative reconciliations, all compatible with the simulated total."""
    views = np.repeat(raw_windows[:, :, sector][None, ...], 4, axis=0)
    for row, offset in np.argwhere(np.isfinite(reference_windows)):
        original = raw_windows[row, offset]
        corrected = reference_windows[row, offset]
        difference = corrected - original.sum()
        if np.isclose(difference, 0):
            continue
        # Proportional allocation is always feasible. Allocate all mismatch to
        # each possible individual sector when it remains nonnegative.
        if original.sum() > 0:
            default = original * (corrected / original.sum())
        else:
            default = np.full(len(TARGETS), corrected / len(TARGETS))
        views[0, row, offset] = default[sector]
        for candidate in range(len(TARGETS)):
            if original[candidate] + difference >= 0:
                views[candidate + 1, row, offset] = original[sector] + (difference if candidate == sector else 0)
            else:
                views[candidate + 1, row, offset] = default[sector]
    return (views - mean[sector]) / scale[sector]


def local_context(series):
    lagged = pd.Series(series).shift(1)
    rolling = lagged.rolling(7, min_periods=4).median()
    return np.column_stack((lagged, lagged.shift(6), rolling))


def training_repairs(series, days, windows, labels, train, dates, length, lower_bound):
    """Approve on a late training block using models frozen on an early block."""
    train_rows = np.flatnonzero(train)
    calibration_start = days[train_rows[int(0.60 * len(train_rows))]]
    train_end = days[train_rows[-1]]
    context = local_context(series)
    prefix = train & (days < calibration_start)
    local_fit = (np.arange(len(series)) < calibration_start) & np.isfinite(series) & np.isfinite(context).all(axis=1)
    local = Ridge(alpha=1.0).fit(context[local_fit], series[local_fit])
    local_errors = series[local_fit] - local.predict(context[local_fit])
    scale = max(1e-6, 1.4826 * np.median(np.abs(local_errors - np.median(local_errors))))
    predictor = fit_mae(features(windows[prefix], days[prefix], dates)[None], labels[prefix])
    calibration = train & (days >= calibration_start)
    cal_days = days[calibration]
    cal_windows = windows[calibration]
    cal_labels = labels[calibration]
    before = np.abs(features(cal_windows, cal_days, dates) @ predictor - cal_labels)
    repaired = {key: series.copy() for key in ("local", "downstream", "joint", "dual")}
    candidate_count = 0
    accepted_counts = defaultdict(int)


    # One proposal per date using the tail of a causal L1 trend up to and
    # including the suspicious observation.
    for day in range(calibration_start, train_end - length + 1):
        recent = series[day - length:day + 1]
        if len(recent) != length + 1 or not np.isfinite(recent).all() or not np.isfinite(context[day]).all():
            continue
        trend = fit_window_trend(recent)
        candidate = max(lower_bound, trend[-1])
        if abs(candidate - series[day]) < 2.5 * scale:
            continue
        candidate_count += 1
        local_prediction = local.predict(context[day:day + 1])[0]
        local_gain = (abs(series[day] - local_prediction) - abs(candidate - local_prediction)) / scale
        depends = (cal_days > day) & (cal_days <= day + length)
        if depends.sum() < 3:
            continue
        trial = cal_windows[depends].copy()
        row = np.arange(len(trial))
        position = day - cal_days[depends] + length
        trial[row, position] = candidate
        after = np.abs(features(trial, cal_days[depends], dates) @ predictor - cal_labels[depends])
        downstream_gain = float(np.mean(before[depends] - after) / scale)
        decision = {
            "local": local_gain > 0.15,
            "downstream": downstream_gain > 0.02,
            "joint": 0.5 * local_gain + 0.5 * downstream_gain > 0.085,
            "dual": local_gain > 0.15 and downstream_gain > 0.02,
        }
        for rule, approve in decision.items():
            if approve:
                repaired[rule][day] = candidate
                accepted_counts[rule] += 1
    return repaired, {"proposals": candidate_count, **{key: accepted_counts[key] for key in repaired}}


def ledger_history(values, notices, origins, length, reset):
    """Causal unsettled energy estimate with a three-day maximum delay."""
    histories = []
    states = []
    starts = origins - length if reset else np.array([0])
    series_pairs = zip(starts, origins) if reset else [(0, len(values))]
    for start, end in series_pairs:
        corrected = values.copy()
        pending = np.zeros(len(values))
        active_day = -4
        debt = 0.0
        for day in range(start, end):
            if not np.isfinite(values[day]):
                continue
            if day - active_day > 3:
                debt = 0.0
            trailing = corrected[max(start, day - 7):day]
            trailing = trailing[np.isfinite(trailing)]
            expected = np.median(trailing) if len(trailing) >= 3 else values[day]
            if notices[day] == -1:
                active_day = day
                debt = max(expected - values[day], 0.0)
                corrected[day] += debt
            if notices[day] == 1:
                release = min(debt, max(values[day] - expected, 0.0))
                corrected[day] -= release
                debt -= release
            if day - active_day >= 3:
                debt = 0.0
            pending[day] = debt
        if reset:
            histories.append(corrected[start:end])
            states.append(pending[end - 1])
        else:
            return history_windows(corrected, origins, length), pending[origins - 1]
    return np.asarray(histories), np.asarray(states)


def run_scenario(data, kind, seed):
    dates, raw, origins, splits, mean, scale, length = data
    train = splits == "train"
    val = splits == "validation"
    test = splits == "test"
    boundaries = [0, origins[val][0], origins[test][0], len(raw)]
    if kind == "native":
        observed = raw.copy()
        notices = np.zeros(raw.shape, dtype=int)
        reference = np.full(len(raw), np.nan)
        soft = NATIVE_WEIGHTS
        hard = (soft >= 1).astype(float)
    else:
        observed, notices, reference = synthetic_observations(raw, boundaries, scale, seed, kind)
        z_windows = history_windows((observed - mean) / scale, origins, length)
        soft, hard = baseline_scores(z_windows, train)

    raw_windows = history_windows(observed, origins, length)
    windows = (raw_windows - mean) / scale
    changed = ~np.isclose(observed, raw, rtol=0, atol=1e-8, equal_nan=True)
    date_features = {}
    for j, sector in enumerate(TARGETS):
        labels = (raw[origins, j] - mean[j]) / scale[j]
        base = features(windows[:, :, j], origins, dates)
        raw_series = (observed[:, j] - mean[j]) / scale[j]
        repairs, counts = training_repairs(raw_series, origins, windows[:, :, j], labels, train, dates,
                                           length, -mean[j] / scale[j])
        date_features[sector] = counts
        arm_inputs = {
            "persistence": (base, base, None, False),
            "no_filter": (base, base, None, False),
            "robusttsf_hard": (base, base, hard, False),
            "tcrg_soft": (base, base, soft, False),
        }
        for rule, repaired in repairs.items():
            repaired_windows = history_windows(repaired, origins, length)
            repaired_features = features(repaired_windows, origins, dates)
            arm_inputs[f"repair_{rule}"] = (repaired_features, base, None, False)
            if rule == "dual":
                arm_inputs["repair_dual_soft"] = (repaired_features, base, soft, False)

        if kind == "spikes":
            refs = reference_candidates(raw_windows, history_windows(reference, origins, length), mean, scale, j)
            views = np.stack([features(view, origins, dates) for view in refs])
            arm_inputs["total_single"] = (views[:1], views[:1], None, False)
            arm_inputs["total_mean"] = (views, views, None, False)
            arm_inputs["total_worst"] = (views, views, None, True)
        if kind == "delay":
            for rule, reset in (("ledger_carry", False), ("ledger_reset", True)):
                adjusted, pending = ledger_history(observed[:, j], notices[:, j], origins, length, reset)
                ledger_input = features((adjusted - mean[j]) / scale[j], origins, dates, pending / scale[j])
                arm_inputs[rule] = (ledger_input, ledger_input, None, False)

        # A large *observed* daily change cohort is defined by the training 90th
        # percentile. It is not labelled as a metering fault or confirmed event.
        change = np.abs(raw[origins, j] - raw[origins - 1, j])
        swing = change >= np.quantile(change[train], 0.90)
        recent_noise = history_windows(changed[:, j], origins, length)[:, -7:].any(axis=1)
        for name, (train_x, inference_x, weights, worst) in arm_inputs.items():
            if name == "persistence":
                predictions = observed[origins - 1, j].copy()
            else:
                train_x = train_x[None] if train_x.ndim == 2 else train_x
                inference_x = inference_x[None] if inference_x.ndim == 2 else inference_x
                model = fit_mae(train_x[:, train], labels[train], None if weights is None else weights[train],
                                worst=worst)
                scenarios = inference_x @ model
                forecasts = (scenarios.min(axis=0) + scenarios.max(axis=0)) / 2 if worst else scenarios.mean(axis=0)
                predictions = forecasts * scale[j] + mean[j]

            yield pd.DataFrame({
                "scenario": kind, "seed": seed, "sector": sector, "method": name,
                "split": splits[~train], "date": dates[origins[~train]],
                "y_true": raw[origins[~train], j], "y_pred": np.maximum(predictions[~train], 0),
                "large_change": swing[~train], "recent_contamination": recent_noise[~train],
            }), counts


def summarize(predictions):
    rows = []
    test = predictions.loc[predictions["split"] == "test"]
    for subset, frame in (("all", test), ("large_change", test[test.large_change]),
                          ("recent_contamination", test[test.recent_contamination])):
        for group, data in frame.groupby(["scenario", "seed", "sector", "method"], sort=True):
            y = data.y_true.to_numpy()
            error = data.y_pred.to_numpy() - y
            nonzero = np.abs(y) > 1e-8
            rows.append(dict(zip(("scenario", "seed", "sector", "method"), group), subset=subset,
                             n=len(y), mae=np.mean(np.abs(error)), rmse=np.sqrt(np.mean(error ** 2)),
                             mape=100 * np.mean(np.abs(error[nonzero] / y[nonzero]))))
    metrics = pd.DataFrame(rows)
    id_cols = ["scenario", "seed", "sector", "subset"]
    control = metrics.loc[metrics.method == "tcrg_soft", id_cols + ["mae"]].rename(columns={"mae": "control_mae"})
    metrics = metrics.merge(control, on=id_cols, validate="many_to_one")
    metrics["mae_change_pct"] = 100 * (metrics.mae / metrics.control_mae - 1)
    return metrics


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--scenario", choices=("native", "spikes", "delay"), nargs="+",
                        default=["native", "spikes", "delay"])
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    prepared = ROOT / "weight_ablation/prepared"
    protocol = json.loads((prepared / "protocol.json").read_text(encoding="utf-8"))
    with np.load(prepared / "prepared.npz") as cache:
        data = tuple(cache[key] for key in ("dates", "raw", "origins", "splits", "mean", "scale"))
        NATIVE_WEIGHTS = cache["w_tail7"].astype(float)
    data += (protocol["K"],)
    reports = []
    repairs = []
    for scenario in args.scenario:
        for seed in (0,) if scenario == "native" else SEEDS:
            for frame, counts in run_scenario(data, scenario, seed):
                reports.append(frame)
                if frame.method.iloc[0] == "repair_dual":
                    repairs.append({"scenario": scenario, "seed": seed, "sector": frame.sector.iloc[0]} | counts)
            print(f"{scenario} seed {seed} complete", flush=True)
    predictions = pd.concat(reports, ignore_index=True)
    if not np.isfinite(predictions[["y_true", "y_pred"]]).all().all():
        raise RuntimeError("Nonfinite prediction")
    keys = ["scenario", "seed", "sector", "method", "split", "date"]
    if predictions.duplicated(keys).any():
        raise RuntimeError("Duplicate prediction")
    matches = predictions.groupby([key for key in keys if key != "method"]).y_true.nunique()
    if not matches.eq(1).all():
        raise RuntimeError("Methods use inconsistent targets")
    predictions.to_csv(args.out / "predictions.csv", index=False)
    metrics = summarize(predictions)
    metrics.to_csv(args.out / "metrics.csv", index=False)
    macro = metrics.groupby(["scenario", "method", "subset"]).agg(
        mape=("mape", "mean"), mae_change_pct=("mae_change_pct", "mean"),
        mean_test_days=("n", "mean"), sector_seed_pairs=("mae", "size"),
    )
    macro.to_csv(args.out / "macro.csv")
    pd.DataFrame(repairs).to_csv(args.out / "training_repairs.csv", index=False)
