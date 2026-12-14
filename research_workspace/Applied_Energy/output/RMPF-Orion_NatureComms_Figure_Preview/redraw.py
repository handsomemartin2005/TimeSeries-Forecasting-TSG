"""Render a style review of manuscript Figures 8–11 from frozen results."""

import argparse
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator
import numpy as np
import pandas as pd


HERE = Path(__file__).resolve().parent
CURRENT = HERE.parent / "RMPF-Orion_Seven_Day_Holdout_Review"
SECTORS = {
    "y_agri": "Agriculture",
    "y_resident": "Residential",
    "y_proxy_industry": "Proxy commercial & industrial",
}
INK, BLUE, CORAL = "#222631", "#2c65ab", "#c46b56"
BLUE_LIGHT, CORAL_LIGHT = "#abcbe3", "#efb1a3"
GRID, FRAME = "#dedfe4", "#757981"
mpl.rcParams.update({
    "font.family": ["Times New Roman", "Arial"], "font.size": 8.5,
    "axes.titlesize": 9.3, "axes.labelsize": 9, "axes.linewidth": .6,
    "axes.edgecolor": FRAME, "axes.axisbelow": True,
    "text.color": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK,
    "xtick.labelsize": 8, "ytick.labelsize": 8,
    "xtick.major.size": 2.3, "ytick.major.size": 2.3,
    "xtick.major.pad": 2.5, "ytick.major.pad": 3,
    "legend.frameon": False, "legend.fontsize": 8.5,
    "pdf.fonttype": 42, "svg.fonttype": "none",
    "savefig.facecolor": "white",
})


def panel(ax, letter, title=None):
    ax.text(0, 1.062, letter, transform=ax.transAxes, va="bottom",
            ha="left", fontsize=12, weight="bold")
    if title:
        ax.set_title(title, pad=5)


def time_axis(ax, ticks=4):
    ax.grid(axis="y", color=GRID, lw=.5, ls=(0, (2, 2)))
    ax.yaxis.set_major_locator(MaxNLocator(ticks))


def forecast_trace(ax, frame):
    ax.plot(frame.date, frame.y_true, color=INK, lw=.92, zorder=3)
    ax.plot(frame.date, frame.y_fit_1step, color=BLUE, lw=1.0,
            ls=(0, (3, 1.45)), zorder=4)


def trace_key():
    return [Line2D([], [], color=INK, lw=1, label="Observed"),
            Line2D([], [], color=BLUE, lw=1, ls=(0, (3, 1.45)),
                   label="One-step forecast")]


def one_step(fits):
    # Keep the sector order, the 365-point samples and the common date scale.
    order = ("y_resident", "y_agri", "y_proxy_industry")
    fig, axes = plt.subplots(3, 1, sharex=True, figsize=(3.52, 3.7))
    fig.subplots_adjust(left=.18, right=.964, top=.83, bottom=.109, hspace=.51)
    for letter, sector, ax in zip("abc", order, axes):
        frame = fits[sector].tail(365)
        assert len(frame) == 365
        forecast_trace(ax, frame)
        time_axis(ax, 3)
        panel(ax, letter, SECTORS[sector])
    axes[-1].xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    axes[1].set_ylabel("Daily purchases")
    fig.legend(handles=trace_key(), loc="upper center", bbox_to_anchor=(.55, .988), ncol=2)
    return fig


def weather(source):
    selected = source.load_correlation_rows()
    archive = pd.read_csv(source.CORR_PATH, index_col=0)
    names = {
        "temp_min": "Minimum temperature", "temp_mean": "Mean temperature",
        "temp_max": "Maximum temperature", "feels_mean": "Apparent temperature",
        "wind_mean": "Wind speed", "pres_mean": "Air pressure",
        "rh_mean": "Relative humidity", "evap_sum": "Evaporation",
        "sun_sum": "Sunshine duration", "precip_sum": "Precipitation",
        "cloud_mean": "Cloud cover", "rad_sum": "Radiation",
    }
    variables = sorted(set().union(*(set(rows.feature) for rows in selected.values())))
    data = archive.loc[list(SECTORS), variables].T
    data = data.loc[data.abs().max(axis=1).sort_values(ascending=False).index]
    baseline = pd.read_csv(
        HERE.parent / "RMPF-Orion_Overleaf_Review_2026-12-05/qa/weather_coefficients.csv",
        index_col=0,
    )
    pd.testing.assert_frame_equal(data, baseline)

    fig, axes = plt.subplots(1, 3, sharey=True, figsize=(7.1, 3.92))
    fig.subplots_adjust(left=.228, right=.975, top=.81, bottom=.146, wspace=.105)
    slots = np.arange(len(data))
    for letter, (sector, title), ax in zip("abc", SECTORS.items(), axes):
        coefficients = data[sector].to_numpy()
        highlighted = data.index.isin(selected[sector].feature)
        colors = np.where(coefficients > 0, BLUE_LIGHT, CORAL_LIGHT)
        accents = np.where(coefficients > 0, BLUE, CORAL)
        ax.barh(slots, coefficients, height=.65, color=colors,
                edgecolor=np.where(highlighted, accents, "none"), linewidth=.57)
        ax.axvline(0, color=FRAME, lw=.63)
        ax.set_xticks([-.6, -.3, 0, .3, .6], ["−0.6", "−0.3", "0", "0.3", "0.6"])
        ax.set_xlim(-1.045, 1.045)
        ax.set_yticks(slots, [names[feature] for feature in data.index])
        ax.tick_params(axis="y", length=0)
        for row, (value, accent) in enumerate(zip(coefficients, accents)):
            side = np.sign(value)
            ax.text(value + side * .045, row, f"{value:+.2f}".replace("-", "−"),
                    ha="left" if side > 0 else "right", va="center", color=accent,
                    fontsize=7.4, weight="bold" if highlighted[row] else "normal")
        panel(ax, letter, title if sector != "y_proxy_industry" else "Proxy C&I")
    axes[0].set_ylim(len(data) - .45, -.55)
    axes[1].set_xlabel("Pearson correlation coefficient")
    fig.legend(handles=[Patch(facecolor=BLUE_LIGHT, label="Positive"),
                        Patch(facecolor=CORAL_LIGHT, label="Negative"),
                        Patch(facecolor="white", edgecolor=FRAME, label="Top eight by magnitude")],
               loc="upper center", bbox_to_anchor=(.59, .986), ncol=3)
    return fig


def local_errors(source):
    windows = {run["key"]: source.load_recent_fit(run, n=120) for run in source.RUNS}
    start = min(frame.date.min() for frame in windows.values()) - pd.Timedelta(days=2)
    end = max(frame.date.max() for frame in windows.values()) + pd.Timedelta(days=2)
    fig, axes = plt.subplots(2, 3, sharex=True, figsize=(7.1, 3.37))
    fig.subplots_adjust(left=.108, right=.974, top=.81, bottom=.159, wspace=.33, hspace=.33)
    for i, (sector, name) in enumerate(SECTORS.items()):
        load, error = axes[:, i]
        frame = windows[sector]
        forecast_trace(load, frame)
        panel(load, "abc"[i], name if sector != "y_proxy_industry" else "Proxy C&I")
        residual = frame.y_fit_1step - frame.y_true
        for sign, color in [(1, BLUE_LIGHT), (-1, CORAL_LIGHT)]:
            error.fill_between(frame.date, 0, residual, where=sign * residual >= 0,
                               interpolate=True, color=color, alpha=.85, lw=0)
        error.plot(frame.date, residual, color="#536477", lw=.62)
        error.axhline(0, color=FRAME, lw=.55, ls=(0, (3, 2)))
        limit = residual.abs().max() * 1.11
        error.set_ylim(-limit, limit)
        for ax in (load, error):
            ax.set_xlim(start, end)
            time_axis(ax, 3)
        panel(error, "def"[i])
        error.xaxis.set_major_locator(mdates.MonthLocator(interval=1, bymonthday=1))
        error.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    axes[0, 0].set_ylabel("Daily load")
    axes[1, 0].set_ylabel("Signed error")
    axes[1, 1].set_xlabel("Date (2025)")
    fig.legend(handles=[*trace_key(), Patch(facecolor=BLUE_LIGHT, label="Overprediction"),
                        Patch(facecolor=CORAL_LIGHT, label="Underprediction")],
               loc="upper center", bbox_to_anchor=(.54, .99), ncol=4)
    return fig


def rolling_case():
    data = pd.read_csv(CURRENT / "figure/experiments/two_week_rolling_case_data.csv",
                       parse_dates=["issue_date", "date"])
    dates = pd.date_range("2025-07-26", "2025-08-08")
    separator = dates[7] - pd.Timedelta(hours=12)
    assert len(data) == len(SECTORS) * len(dates)
    case_mape = (data.y_pred.sub(data.y_true).div(data.y_true).abs().mean() * 100)
    assert round(case_mape, 2) == 12.49
    fig, axes = plt.subplots(3, 1, sharex=True, figsize=(7.1, 4.52))
    fig.subplots_adjust(left=.115, right=.976, top=.853, bottom=.124, hspace=.49)
    for (sector, name), letter, ax in zip(SECTORS.items(), "abc", axes):
        rows = data.loc[data.sector.eq(sector)].sort_values("date")
        assert rows.date.tolist() == list(dates)
        ax.plot(rows.date, rows.y_true, "o-", color=INK, lw=1.03, ms=3.3,
                markerfacecolor="white", markeredgewidth=.78, zorder=3)
        for _, week in rows.groupby("issue_date"):
            assert week.horizon.tolist() == list(range(1, 8))
            ax.plot(week.date, week.y_pred, "s--", color=BLUE, lw=1.19,
                    ms=3.0, markeredgewidth=.52, zorder=4)
        ax.axvline(separator, color="#8f7ca1", lw=.84, ls=":", zorder=2)
        ax.set_ylim(0, rows[["y_true", "y_pred"]].to_numpy().max() * 1.12)
        time_axis(ax, 3)
        panel(ax, letter, name)
    axes[-1].set_xlim(dates[0] - pd.Timedelta(hours=8), dates[-1] + pd.Timedelta(hours=8))
    axes[-1].set_xticks(dates)
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    axes[-1].set_xlabel("Forecast date (2025)")
    axes[1].set_ylabel("Daily load")
    fig.legend(handles=[
        Line2D([], [], color=INK, marker="o", markerfacecolor="white", ms=3.5, label="Observed"),
        Line2D([], [], color=BLUE, ls="--", marker="s", ms=3.3, label="Seven-day point forecast"),
        Line2D([], [], color="#8f7ca1", ls=":", label="Start of second forecast"),
    ], loc="upper center", bbox_to_anchor=(.545, .987), ncol=3)
    return fig


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-root", type=Path, required=True)
    parser.add_argument("--figure-tools", type=Path, required=True)
    args = parser.parse_args()
    sys.path[:0] = [str(args.figure_tools), str(args.model_root / "FOR_PAPER")]
    from audit_panel_alignment import require_matplotlib_panel_alignment
    import plot_three_sector_analysis as source
    import plot_forecasting_performance_paper_ready as performance

    fits = {}
    for run in performance.RUNS:
        frame, _, _ = performance.load_run(run)
        fit = frame.loc[performance.eval_mask(frame)].sort_values("date")
        assert fit.date.is_unique
        fits[run["key"]] = fit

    figures, qa = HERE / "figures", HERE / "qa"
    figures.mkdir(exist_ok=True)
    qa.mkdir(exist_ok=True)
    for name, fig in [
        ("fig08_one_step", one_step(fits)),
        ("fig09_weather_correlation", weather(source)),
        ("fig10_local_error", local_errors(source)),
        ("fig11_two_week_rolling", rolling_case()),
    ]:
        require_matplotlib_panel_alignment(fig, strict=True,
                                           json_out=qa / f"{name}.alignment.json")
        fig.savefig(figures / f"{name}.pdf")
        fig.savefig(figures / f"{name}.png", dpi=600)
        fig.savefig(figures / f"{name}.svg")
        plt.close(fig)


if __name__ == "__main__":
    main()
