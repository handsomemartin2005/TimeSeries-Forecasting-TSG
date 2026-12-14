"""Plot all archived rolling one-step forecasts on a shared test calendar."""

from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator, StrMethodFormatter
import numpy as np
import pandas as pd


HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[1] / "artifacts/experiment_revision"
sys.path.insert(0, str(Path.home() / ".codex/skills/nature-figure/scripts"))
from audit_panel_alignment import require_matplotlib_panel_alignment

SECTORS = {
    "y_agri": "Agriculture",
    "y_resident": "Residential",
    "y_proxy_industry": "Proxy C&I",
}
COLORS = {
    "Naive-last": "#826742",
    "Drift": "#ad6550",
    "Seasonal naive": "#966296",
    "Moving average": "#768651",
    "Exponential smoothing": "#a17582",
    "Ridge": "#2f8379",
    "ElasticNet": "#896035",
    "Random Forest": "#9d8035",
    "ExtraTrees": "#678c9a",
    "HistGradientBoosting": "#a64c6c",
    "NLinear": "#4f769d",
    "DLinear": "#557454",
    "PatchTST": "#745abc",
    "RMPF-Orion": "#1459a3",
}
OBSERVED = "#161c23"
LABELS = {"HistGradientBoosting": "Hist. gradient boosting"}
LINESTYLES = ["-", (0, (4, 1.7)), (0, (2, 1.5)), "-.", "-"]

mpl.rcParams.update({
    "font.family": ["Times New Roman", "Arial"],
    "font.size": 10,
    "figure.facecolor": "white",
    "axes.labelcolor": OBSERVED,
    "text.color": OBSERVED,
    "axes.edgecolor": "#777e86",
    "axes.linewidth": .65,
    "axes.axisbelow": True,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "xtick.major.size": 2.6,
    "ytick.major.size": 2.6,
    "legend.frameon": False,
    "legend.fontsize": 9.2,
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
})


def load_data():
    data = pd.read_csv(ARCHIVE / "baseline_predictions.csv", parse_dates=["date"])
    keys = ["target", "date"]
    assert set(data["split"]) == {"test"}
    assert set(data["target"]) == set(SECTORS)
    assert set(data["model"]) == set(COLORS)
    assert not data.duplicated([*keys, "model"]).any()
    assert np.isfinite(data[["y_true", "y_pred"]].to_numpy()).all()
    counts = data.groupby(keys).agg(models=("model", "nunique"), actual=("y_true", "nunique"))
    assert counts.models.eq(len(COLORS)).all() and counts.actual.eq(1).all()
    dates = data.groupby("target").date.agg(set)
    shared = pd.DatetimeIndex(sorted(set.intersection(*dates)))[-30:]
    assert len(shared) == 30
    pd.testing.assert_index_equal(shared, pd.date_range(shared[0], shared[-1]))
    window = data[data.date.isin(shared)].copy()
    assert window.groupby(["target", "model"]).size().eq(len(shared)).all()
    return data, window, shared


def export_results(data, window):
    window.loc[:, ["date", "target", "model", "y_true", "y_pred"]].sort_values(
        ["target", "date", "model"]
    ).to_csv(HERE / "forecast_values.csv", index=False)
    panels = []
    for label, rows in [("displayed_30_days", window), ("archived_test_per_sector", data)]:
        errors = rows.y_pred.sub(rows.y_true).abs()
        valid_mape = rows.y_true.abs().gt(1e-8)
        report = rows.assign(
            absolute_error=errors,
            absolute_percentage_error=100 * errors.div(rows.y_true.abs().where(valid_mape)),
        ).groupby(["target", "model"], as_index=False).agg(
            n=("absolute_error", "size"),
            mae=("absolute_error", "mean"),
            n_mape=("absolute_percentage_error", "count"),
            mape_pct=("absolute_percentage_error", "mean"),
        )
        report.insert(0, "scope", label)
        panels.append(report.sort_values(["target", "mae", "model"]))
    pd.concat(panels, ignore_index=True).to_csv(HERE / "mae_mape_by_model.csv", index=False)


def plot(window, dates):
    fig, axes = plt.subplots(1, 3, figsize=(10.7, 4.95), sharex=True)
    fig.subplots_adjust(left=.075, right=.978, bottom=.267, top=.873, wspace=.27)
    style = {model: (color, LINESTYLES[index % len(LINESTYLES)])
             for index, (model, color) in enumerate(COLORS.items())}
    style["RMPF-Orion"] = (COLORS["RMPF-Orion"], "-")
    for letter, (sector, title), ax in zip("abc", SECTORS.items(), axes):
        rows = window[window.target.eq(sector)]
        prediction = rows.pivot(index="date", columns="model", values="y_pred").reindex(dates)
        actual = rows.drop_duplicates("date").set_index("date").y_true.reindex(dates)
        for model, (color, dash) in style.items():
            orion = model == "RMPF-Orion"
            ax.plot(dates, prediction[model], color=color, linestyle=dash,
                    lw=1.65 if orion else .85, alpha=1 if orion else .79,
                    zorder=4 if orion else 2, solid_capstyle="round")
        ax.plot(dates, actual, color=OBSERVED, lw=1.45, marker="o",
                ms=2.8, mfc="white", mew=.8, zorder=5, solid_capstyle="round")
        ax.set_box_aspect(1)
        ax.set_xlim(dates[0] - pd.Timedelta(hours=10), dates[-1] + pd.Timedelta(hours=10))
        ax.set_xticks(dates[[0, 7, 14, 21, 29]])
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
        ax.yaxis.set_major_locator(MaxNLocator(5))
        ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
        ax.grid(axis="y", color="#e2e6eb", linewidth=.52, linestyle=(0, (2, 2)))
        ax.set_title(title, size=11, pad=5)
        ax.text(0, 1.018, letter, transform=ax.transAxes, va="bottom", fontsize=13, weight="bold")
    axes[0].set_ylabel("Observed and predicted daily load")
    fig.text(.526, .156, "Test date (2025)", ha="center", size=10)

    handles = [Line2D([], [], color=OBSERVED, lw=1.45, marker="o", ms=3.2,
                      mfc="white", mew=.8, label="Observed")]
    for model in ["RMPF-Orion", *[name for name in COLORS if name != "RMPF-Orion"]]:
        color, dash = style[model]
        handles.append(Line2D([], [], color=color, linestyle=dash,
                              lw=1.6 if model == "RMPF-Orion" else 1,
                              label=LABELS.get(model, model)))
    fig.legend(handles=handles, ncol=5, loc="lower center", bbox_to_anchor=(.522, -.002),
               handlelength=2.5, columnspacing=1.65, labelspacing=.52)
    fig.text(.526, .976, "Rolling one-step forecast comparison", fontsize=15,
             weight="bold", ha="center", va="top")
    fig.text(.526, .927, "Archived rerun and final 30 test dates shared across sectors",
             fontsize=10, color="#48566a", ha="center", va="top")
    report = require_matplotlib_panel_alignment(fig, strict=True,
                                               json_out=HERE / "panel_alignment.json")
    assert report["verdict"] == "PASS"
    fig.canvas.draw()
    for ax in axes:
        bound = ax.get_window_extent()
        assert abs(bound.width - bound.height) < 1
    stem = HERE / "multi_model_forecast"
    fig.savefig(stem.with_suffix(".pdf"))
    fig.savefig(stem.with_suffix(".png"), dpi=350)
    plt.close(fig)


if __name__ == "__main__":
    archive, preview, shared = load_data()
    export_results(archive, preview)
    plot(preview, shared)
