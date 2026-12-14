
"""Render the experimental figures at the manuscript's two-column width."""

import argparse
from pathlib import Path
import re
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle
from matplotlib.ticker import MaxNLocator, StrMethodFormatter
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FIGURES = HERE / "figure/experiments"
BLUE, INK, GOLD = "#206fa8", "#202124", "#c99512"
mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
    "font.size": 8, "axes.titlesize": 9, "axes.linewidth": .6,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7.2,
    "legend.frameon": False, "pdf.fonttype": 42, "svg.fonttype": "none",
})


def strip(ax, title):
    height = 12 / (ax.get_position().height * ax.figure.get_figheight() * 72)
    ax.add_patch(Rectangle((0, 1), 1, height, transform=ax.transAxes,
                           facecolor="#e2e5e7", edgecolor="#484c52", lw=.55, clip_on=False))
    ax.text(.5, 1 + height/2, title, transform=ax.transAxes, ha="center",
            va="center", size=8.2)


def time_axis(ax, dates, interval):
    ax.set_xlim(*dates)
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=interval))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    ax.yaxis.set_major_locator(MaxNLocator(4))
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.set_axisbelow(True)
    ax.grid(color="#e6e9eb", linewidth=.55)
    ax.tick_params(length=2.3, pad=2)


def correlation(source):
    selected = source.load_correlation_rows()
    archive = pd.read_csv(source.CORR_PATH, index_col=0)
    keys = [run["key"] for run in source.RUNS]
    names = [run["title"] for run in source.RUNS]
    variables = set().union(*(set(frame.feature) for frame in selected.values()))
    coefficients = archive.loc[keys, sorted(variables)].T
    assert np.isfinite(coefficients.to_numpy()).all()
    coefficients = coefficients.loc[coefficients.abs().max(axis=1).sort_values(ascending=False).index]
    coefficients.to_csv(HERE / "qa/weather_coefficients.csv")
    marked = {target: set(frame.feature) for target, frame in selected.items()}
    labels = {
        "temp_min": "Minimum temperature", "temp_mean": "Mean temperature",
        "temp_max": "Maximum temperature", "feels_mean": "Apparent temperature",
        "wind_mean": "Wind speed", "pres_mean": "Air pressure", "rh_mean": "Relative humidity",
        "evap_sum": "Evaporation", "sun_sum": "Sunshine duration", "precip_sum": "Precipitation",
        "cloud_mean": "Cloud cover", "rad_sum": "Radiation",
    }
    fig, ax = plt.subplots(figsize=(7.1, 3.75))
    fig.subplots_adjust(left=.29, right=.90, bottom=.18, top=.89)
    cmap = LinearSegmentedColormap.from_list("correlation", ["#194b7e", "#f7f9fb", "#ad4139"])
    norm = TwoSlopeNorm(vmin=-1, vcenter=0, vmax=1)
    heat = ax.imshow(coefficients, cmap=cmap, norm=norm, aspect="auto")
    ax.set_xticks(range(len(names)), names)
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(coefficients)), [labels[name] for name in coefficients.index])
    ax.tick_params(axis="both", length=0, pad=5)
    for row, variable in enumerate(coefficients.index):
        for col, target in enumerate(keys):
            value = coefficients.loc[variable, target]
            chosen = variable in marked[target]
            if chosen:
                ax.add_patch(Rectangle((col-.475, row-.475), .95, .95,
                                       fill=False, ec="#30383f", lw=.74))
            ax.text(col, row, f"{value:+.2f}", ha="center", va="center",
                    color="white" if abs(value) > .52 else INK,
                    weight="bold" if chosen else "normal", size=7.4)
    bar = fig.colorbar(heat, cax=fig.add_axes([.40, .107, .39, .024]), orientation="horizontal")
    bar.set_ticks([-1, -.5, 0, .5, 1])
    bar.ax.set_title("Pearson correlation", size=7.5, pad=3)
    bar.ax.tick_params(length=2, labelsize=6.7, pad=2)
    return fig, [ax]


def recent(source):
    windows = [source.load_recent_fit(run, n=120) for run in source.RUNS]
    xlim = (min(frame.date.min() for frame in windows) - pd.Timedelta(days=3),
            max(frame.date.max() for frame in windows) + pd.Timedelta(days=3))
    fig, axes = plt.subplots(3, 2, figsize=(7.1, 4.65), sharex=True)
    fig.subplots_adjust(left=.122, right=.968, bottom=.12, top=.871, hspace=.49, wspace=.27)
    for i, (run, frame) in enumerate(zip(source.RUNS, windows)):
        actual, errors = axes[i]
        actual.plot(frame.date, frame.y_true, color=INK, lw=1.12)
        actual.plot(frame.date, frame.y_fit_1step, color=BLUE, lw=1.22)
        residue = (frame.y_fit_1step - frame.y_true).to_numpy()
        limit = max(abs(residue)) * 1.11
        errors.set_ylim(-limit, limit)
        errors.axhline(0, color="#676d74", linestyle="--", lw=.62)
        for sign, color in [(1, "#6eadd2"), (-1, "#d0847b")]:
            errors.fill_between(frame.date, 0, residue, where=sign * residue >= 0,
                                interpolate=True, color=color, alpha=.54, lw=0)
        errors.plot(frame.date, residue, color="#566573", lw=.70)
        for ax in (actual, errors):
            time_axis(ax, xlim, 31)
        strip(actual, run["title"])
        strip(errors, run["title"])
    axes[1, 0].set_ylabel("Daily load", labelpad=4)
    axes[1, 1].set_ylabel("Prediction − observation", labelpad=4)
    fig.legend([Line2D([], [], color=INK), Line2D([], [], color=BLUE),
                Patch(color="#6eadd2"), Patch(color="#d0847b")],
               ["Observed", "One-step fit", "Overprediction", "Underprediction"],
               loc="upper center", bbox_to_anchor=(.53, .998), ncol=4)
    return fig, axes.ravel()


def seven_days(source):
    fig, axes = plt.subplots(3, 1, figsize=(7.1, 4.62), sharex=True)
    fig.subplots_adjust(left=.12, right=.963, bottom=.124, top=.872, hspace=.47)
    for ax, run in zip(axes, source.RUNS):
        history, future = source.load_future_forecast(run)
        assert len(history) == 21 and len(future) == 7
        ax.axvspan(future.date.min()-pd.Timedelta(hours=12),
                   future.date.max()+pd.Timedelta(hours=12), color="#f0f5fa", lw=0)
        ax.axvline(future.date.min()-pd.Timedelta(hours=12), color="#707980", ls="--", lw=.7)
        ax.plot(history.date, history.y_true, "o-", color=INK, lw=1.05, ms=2.15, zorder=4)
        ax.plot(history.date, history.y_fit_1step, color="#7b9cb2", ls="--", lw=1)
        ax.fill_between(future.date, future.pred_p10, future.pred_p90, color="#adcde6", lw=0)
        ax.plot(future.date, future.pred_point, "o-", color=BLUE, lw=1.23, ms=2.65)
        time_axis(ax, (history.date.min()-pd.Timedelta(days=.7),
                       future.date.max()+pd.Timedelta(days=.7)), 5)
        strip(ax, run["title"])
    axes[1].set_ylabel("Daily load")
    fig.legend([Line2D([], [], color=INK, marker="o", ms=2.5),
                Line2D([], [], color="#7b9cb2", ls="--"),
                Line2D([], [], color=BLUE, marker="o", ms=3),
                Patch(color="#adcde6")],
               ["Observed", "Historical one-step fit", "Forecast median", "P10–P90"],
               loc="upper center", bbox_to_anchor=(.53, .998), ncol=4)
    return fig, axes


def benchmark(source, snapshot):
    method_names = [
        "Naive-last", "Drift", "Seasonal naive", "Moving average", "Exponential smoothing",
        "Ridge", "ElasticNet", "Random Forest", "ExtraTrees", "HistGradientBoosting",
        "NLinear", "DLinear", "PatchTST", "RMPF-Orion",
    ]
    data = pd.read_csv(snapshot).pivot(index="method", columns="target", values="MAPE(%)").loc[method_names]
    text = (HERE / "tsg_sections/experiments.tex").read_text(encoding="utf-8")
    table = text.split(r"\label{tab:word4}", 1)[1].split(r"\end{table}", 1)[0]
    rows = re.findall(r"^M(\d+) & (.+?) \\\\$",
                      table, flags=re.MULTILINE)
    displayed = np.array([[float(v) for v in numbers.split(" & ")][1::2] for _, numbers in rows])
    assert [int(code) for code, _ in rows] == list(range(1, 15))
    keys = [run["key"] for run in source.RUNS]
    np.testing.assert_array_equal(displayed, data.loc[:, keys].to_numpy())
    fig, axes = plt.subplots(3, 1, figsize=(7.1, 4.51), sharex=True, sharey=True)
    fig.subplots_adjust(left=.12, right=.965, bottom=.109, top=.875, hspace=.44)
    colors = ["#8da7bd"] * 5 + ["#6583a4"] * 5 + ["#65a6aa"] * 3 + [GOLD]
    positions = np.arange(14)
    for ax, run in zip(axes, source.RUNS):
        values = data[run["key"]]
        ax.bar(positions, values, width=.66, color=colors)
        ax.set_ylim(0, 38)
        ax.set_yticks([0, 10, 20, 30])
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_axisbelow(True)
        ax.tick_params(length=2, pad=2)
        ax.set_xlim(-.75, 13.75)
        ax.set_xticks(positions, [f"M{i}" for i in range(1, 15)])
        for i, value in enumerate(values):
            ax.text(i, value+.77, f"{value:.2f}", ha="center", va="bottom",
                    color="#725000" if i == 13 else INK, size=6.35,
                    weight="bold" if i == 13 else "normal")
        strip(ax, run["title"])
    axes[1].set_ylabel("MAPE (%)")
    fig.legend([Patch(color=colors[i]) for i in (0, 5, 10, 13)],
               ["Statistical", "Machine learning", "Deep learning", "RMPF-Orion"],
               loc="upper center", bbox_to_anchor=(.54, .995), ncol=4)
    return fig, axes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-root", type=Path, required=True)
    parser.add_argument("--figure-tools", type=Path, required=True)
    parser.add_argument("--snapshot", type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(args.figure_tools))
    from audit_panel_alignment import require_matplotlib_panel_alignment
    sys.path.insert(0, str(args.model_root / "FOR_PAPER"))
    import plot_three_sector_analysis as source

    plots = [
        ("weather_correlation", correlation(source)),
        ("recent_forecast_errors", recent(source)),
        ("seven_day_forecast", seven_days(source)),
        ("benchmark_mape", benchmark(source, args.snapshot)),
    ]
    for name, (fig, axes) in plots:
        require_matplotlib_panel_alignment(fig, axes=list(axes), strict=True,
                                           json_out=HERE / "qa" / f"{name}.alignment.json")
        fig.savefig(FIGURES / f"{name}.pdf")
        fig.savefig(FIGURES / f"{name}.svg")
        fig.savefig(FIGURES / f"{name}.png", dpi=600)
        plt.close(fig)


if __name__ == "__main__":
    main()

