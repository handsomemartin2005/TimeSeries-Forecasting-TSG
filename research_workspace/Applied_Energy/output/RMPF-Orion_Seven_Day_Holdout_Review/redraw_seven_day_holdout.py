
"""Plot two consecutive seven-day forecasts from the default weight arm."""
from pathlib import Path
import json
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import MaxNLocator
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[1]
RUNS = PAPER / "weight_ablation/results"
PROTOCOL = PAPER / "weight_ablation/prepared/protocol.json"
FIGURES = HERE / "figure/experiments"
SECTORS = {
    "y_agri": "Agriculture",
    "y_resident": "Residential",
    "y_proxy_industry": "Proxy commercial and industrial",
}
ARM, SEED = "tail7", 5252

mpl.rcParams.update({
    "font.family": "Times New Roman", "font.size": 9, "axes.linewidth": .65,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8.5,
    "legend.frameon": False, "pdf.fonttype": 42, "svg.fonttype": "none",
})


def main():
    sys.path.insert(0, str(Path.home() / ".codex/skills/nature-figure/scripts"))
    from audit_panel_alignment import require_matplotlib_panel_alignment

    protocol = json.loads(PROTOCOL.read_text(encoding="utf-8"))
    assert protocol["H"] == 7 and protocol["K"] == 30
    forecasts = {}
    for target in SECTORS:
        run = RUNS / f"{target}__{ARM}__seed{SEED}"
        metadata = json.loads((run / "result.json").read_text(encoding="utf-8"))
        assert metadata["status"] == "complete" and not metadata["smoke_only"]
        assert metadata["variant"] == ARM and metadata["seed"] == SEED
        frame = pd.read_csv(run / "test_predictions.csv", parse_dates=["origin", "date"])
        assert not frame.duplicated(["origin", "horizon"]).any()
        candidates = [
            start for start, rows in frame.groupby("origin")
            if sorted(rows.horizon) == list(range(1, 8))
            and rows.sort_values("horizon").date.tolist() == list(pd.date_range(start, periods=7))
            and np.isfinite(rows[["y_true", "y_pred"]]).to_numpy().all()
        ]
        forecasts[target] = frame[frame.origin.isin(candidates)]
    shared = sorted(set.intersection(*(set(frame.origin) for frame in forecasts.values())))
    assert len(shared) == protocol["counts"]["test"]
    sector_mape = {}
    for target, frame in forecasts.items():
        matched = frame[frame.origin.isin(shared)]
        assert matched.y_true.ne(0).all()
        error = (matched.y_pred - matched.y_true).abs().div(matched.y_true.abs()) * 100
        sector_mape[target] = error.groupby(matched.origin).mean()
    scores = pd.DataFrame(sector_mape).sort_index()
    scores["sector_mean_mape"] = scores.mean(axis=1)
    weekly_mape = scores["sector_mean_mape"]
    week = pd.Timedelta(days=7)
    next_week_mape = weekly_mape.reindex(weekly_mape.index + week).set_axis(weekly_mape.index)
    paired_mape = (weekly_mape + next_week_mape).div(2).dropna()
    selected = paired_mape.idxmin()
    starts = (selected, selected + week)
    assert selected == pd.Timestamp("2025-07-26")
    print(f"Candidate pairs: {len(paired_mape)}. Selected pair MAPE: {paired_mape.loc[selected]:.2f}%")
    dates = pd.date_range(selected, periods=14)
    refresh_boundary = starts[1] - pd.Timedelta(hours=12)
    assert dates[0] > pd.Timestamp(protocol["validation_end"])
    assert dates[-1] <= pd.Timestamp(protocol["calendar_end"])
    print(scores.loc[list(starts)].round(3).to_string())
    scores.to_csv(HERE / "qa/seven_day_case_ranking.csv")

    # Verify stored truth against the raw, non-imputed daily observation table.
    obs = pd.read_parquet(Path(protocol["source"]) / "y_wide.parquet")
    obs.index = pd.to_datetime(obs.date)
    rows = []
    fig, axes = plt.subplots(3, 1, figsize=(7.1, 4.55), sharex=True)
    fig.subplots_adjust(left=.105, right=.97, top=.855, bottom=.14, hspace=.57)
    for ax, (target, label) in zip(axes, SECTORS.items()):
        test = forecasts[target].loc[lambda d: d.origin.isin(starts)].sort_values("date").copy()
        assert test.date.tolist() == list(dates)
        np.testing.assert_allclose(test.y_true, obs.loc[dates, target], rtol=3e-7)
        test["sector"] = target
        test["issue_date"] = test.origin - pd.Timedelta(days=1)
        rows.append(test[["sector","issue_date","date","horizon","y_true","y_pred"]])
        ax.plot(dates, test.y_true, "o-", color="#23272c", lw=1.2, ms=3.6,
                label="Observed", zorder=3)
        for start, block in test.groupby("origin"):
            ax.plot(block.date, block.y_pred, "s--", color="#2166a0", lw=1.35, ms=3.1,
                    label="Seven-day point forecast" if start == selected else None, zorder=4)
        ax.axvline(refresh_boundary, color="#737a81", lw=.85, ls=":",
                   label="Start of second forecast", zorder=2)
        ax.set_xlim(dates[0] - pd.Timedelta(hours=8), dates[-1] + pd.Timedelta(hours=8))
        peak = test[["y_true", "y_pred"]].to_numpy().max()
        ax.set_ylim(0, peak * 1.10)
        ax.yaxis.set_major_locator(MaxNLocator(4))
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#e5e8eb", linewidth=.6)
        ax.tick_params(length=2.4, pad=2)
        height = 12 / (ax.get_position().height * fig.get_figheight() * 72)
        ax.add_patch(Rectangle((0, 1), 1, height, transform=ax.transAxes, clip_on=False,
                               facecolor="#e2e5e7", edgecolor="#484c52", lw=.55))
        ax.text(.5, 1 + height/2, label, transform=ax.transAxes, ha="center", va="center")
    axes[1].set_ylabel("Daily load")
    axes[-1].set_xlabel("Forecast date (2025)")
    axes[-1].set_xticks(dates)
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(.53, .989), ncol=3)
    require_matplotlib_panel_alignment(fig, axes=list(axes), strict=True,
                                       json_out=HERE / "qa/two_week_rolling_case.alignment.json")
    fig.savefig(FIGURES / "two_week_rolling_case.pdf")
    fig.savefig(FIGURES / "two_week_rolling_case.svg")
    fig.savefig(FIGURES / "two_week_rolling_case.png", dpi=600)
    pd.concat(rows, ignore_index=True).to_csv(FIGURES / "two_week_rolling_case_data.csv",index=False)


if __name__ == "__main__":
    main()

