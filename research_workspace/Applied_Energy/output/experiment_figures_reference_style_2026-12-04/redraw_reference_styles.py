
"""Redraw four reference layouts using archived RMPF-Orion results."""

import argparse
import json
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.patches import ConnectionPatch, Patch, Polygon, Rectangle
from matplotlib.ticker import MaxNLocator, StrMethodFormatter
import numpy as np
import pandas as pd
from shapely.geometry import box, shape

OUT = Path(__file__).resolve().parent
PAPER = OUT.parents[1]
SECTORS = {
    "y_agri": ("Agriculture", "20260311_190359"),
    "y_resident": ("Residential", "20260307_123508"),
    "y_proxy_industry": ("Proxy industry", "20260313_025516"),
}
BLUE, CYAN, MAGENTA, RED = "#0634df", "#00b7c7", "#d774e7", "#e43642"
INK, GREY, GRID = "#131313", "#8a8a86", "#e7e7e7"
BANDS = {80: "#ccd5ee", 70: "#a9bec9", 50: "#6daed1"}
MODELS = ["Observed", "RMPF-Orion", "Ridge", "NLinear", "Naive-last"]
MODEL_COLORS = dict(zip(MODELS, [RED, BLUE, CYAN, MAGENTA, GREY]))
mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
    "font.size": 8, "axes.titlesize": 8.5, "axes.linewidth": .70,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7.2,
    "legend.frameon": False, "pdf.fonttype": 42, "svg.fonttype": "none",
    "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
})


def letter(ax, label, inside=False):
    x, y = (.025, .96) if inside else (0, 1.055)
    ax.text(x, y, label, transform=ax.transAxes, size=11, weight="bold",
            ha="left", va="top" if inside else "bottom", zorder=11)


def date_ticks(ax, interval, style="%b %d"):
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=interval))
    ax.xaxis.set_major_formatter(mdates.DateFormatter(style))


def plot_grid(ax, both=False):
    ax.set_axisbelow(True)
    ax.grid(axis="both" if both else "y", color=GRID, linewidth=.64)


def panel_label(ax, title):
    strip = Rectangle((0, 1), 1, .068, transform=ax.transAxes, facecolor="#d9d9d9",
                      edgecolor="#383838", lw=.65, clip_on=False)
    ax.add_patch(strip)
    ax.text(.5, 1.034, title, transform=ax.transAxes, ha="center", va="center",
            size=7.5, clip_on=False)


def calendar_plate(artifacts):
    raw = pd.read_csv(artifacts / "baseline_comparison_plot_data.csv", parse_dates=["date"])
    data = raw[raw.target.eq("y_proxy_industry")].pivot(index="date", columns="model", values="y_pred")
    dates = pd.date_range("2025-06-16", periods=112, freq="D")
    data = data.loc[dates, MODELS]
    assert np.isfinite(data.to_numpy()).all()
    error = data[MODELS[1:]].sub(data["Observed"], axis="index").abs()
    scale = mpl.colors.Normalize(data.min().min(), data.max().max())
    err_scale = mpl.colors.Normalize(0, error["RMPF-Orion"].max())

    fig = plt.figure(figsize=(12, 7.9))
    top = fig.add_gridspec(2, 7, left=.068, right=.978, bottom=.497, top=.895,
                           wspace=.19, hspace=.37)
    bottom = fig.add_gridspec(1, 4, left=.068, right=.978, bottom=.125, top=.347, wspace=.29)
    axes = []
    weekday_limit = 1.12 * max(frame.groupby(frame.index.dayofweek).mean().max().max()
                               for frame in (error.iloc[:56], error.iloc[56:]))
    headers = MODELS + ["Orion absolute error", "Weekday MAE"]
    for row in range(2):
        period = slice(row * 56, (row + 1) * 56)
        d, e = data.iloc[period], error.iloc[period]
        for col in range(7):
            ax = fig.add_subplot(top[row, col])
            axes.append(ax)
            letter(ax, chr(97 + row * 7 + col))
            if row == 0:
                ax.set_title(headers[col], pad=9)
            if col < 6:
                values, norm, cmap = (d[headers[col]], scale, "Blues") if col < 5 else (e["RMPF-Orion"], err_scale, "Purples")
                im = ax.imshow(values.to_numpy().reshape(8, 7), aspect="auto", norm=norm, cmap=cmap)
                if col < 5:
                    load_image = im
                else:
                    err_image = im
                ax.set_xticks(range(7), list("MTWTFSS"), fontsize=6)
                ax.set_yticks(range(0, 8, 2), d.index[::14].strftime("%b %d") if col == 0 else [])
                ax.tick_params(length=0, pad=2)
                border = {0: RED, 1: BLUE, 2: CYAN, 5: MAGENTA}.get(col, INK)
                for spine in ax.spines.values():
                    spine.set_color(border)
                    spine.set_linewidth(1.8 if col in {0, 1, 2, 5} else .55)
                    if col == 0:
                        spine.set_linestyle((0, (1.1, 1.9)))
            else:
                means = e.groupby(e.index.dayofweek).mean()
                for model in MODELS[1:]:
                    ax.plot(means.index, means[model], color=MODEL_COLORS[model], lw=1.25)
                ax.set_xticks(range(7), list("MTWTFSS"), fontsize=6)
                ax.set_ylim(0, weekday_limit)
                ax.yaxis.set_major_locator(MaxNLocator(3))
                ax.tick_params(length=2, pad=1.5)
                ax.spines[["top", "right"]].set_visible(False)
        fig.text(.018, axes[row*7].get_position().y0 + axes[row*7].get_position().height/2,
                 f"{d.index[0]:%b %d} to\n{d.index[-1]:%b %d}", ha="center",
                 va="center", rotation=90, rotation_mode="anchor", fontsize=7.4)

    for image, rect, title in [
        (load_image, [.14, .438, .52, .014], "Daily load (data units)"),
        (err_image, [.71, .438, .14, .014], "Absolute error"),
    ]:
        bar = fig.colorbar(image, cax=fig.add_axes(rect), orientation="horizontal")
        bar.ax.tick_params(length=2, labelsize=6.6)
        bar.locator = MaxNLocator(5 if title.startswith("Daily") else 2)
        bar.update_ticks()
        bar.set_label(title, fontsize=7, labelpad=4)

    lim = (data.min().min() - 40, data.max().max() + 40)
    for i in range(4):
        ax = fig.add_subplot(bottom[i])
        axes.append(ax)
        d = data.iloc[i * 28:(i + 1) * 28]
        for model in MODELS:
            ax.plot(d.index, d[model], color=MODEL_COLORS[model], lw=1.28 if model in MODELS[:2] else .72,
                    alpha=1 if model in MODELS[:2] else .62)
        ax.set_title(f"{d.index[0]:%b %d} to {d.index[-1]:%b %d}", pad=7)
        ax.set_ylim(*lim)
        ax.set_xlim(d.index[0], d.index[-1])
        ax.yaxis.set_major_locator(MaxNLocator(4))
        date_ticks(ax, 10)
        ax.tick_params(length=2, pad=2)
        if i:
            ax.tick_params(labelleft=False)
        else:
            ax.set_ylabel("Daily load")
        letter(ax, chr(111 + i))
    fig.legend([Line2D([], [], color=MODEL_COLORS[m], lw=1.5) for m in MODELS],
               MODELS, ncol=5, loc="lower center", bbox_to_anchor=(.52, .022))
    fig.text(.5, .979, "Proxy industry  |  Rolling one-day predictions, 2025", ha="center", fontsize=11)
    return fig, axes


def forecast_strip(model_root):
    fig = plt.figure(figsize=(12, 7.8))
    top = fig.add_gridspec(1, 2, left=.068, right=.86, top=.882, bottom=.557, wspace=.12)
    bottom = fig.add_gridspec(1, 3, left=.068, right=.976, top=.420, bottom=.136, wspace=.22)
    pred_dir = model_root / "teamC_aurora/outputs/prediction"
    case = pd.read_csv(model_root / "FOR_PAPER/figs/proxy_industry_detail/proxy_backtest_forecast_7day.csv",
                       parse_dates=["date"])
    assert len(case) == 7
    axes = []

    def draw(ax, label, name, history, forecast, point, pairs, days, origin=None):
        plot_grid(ax, both=True)
        for level, lower, upper in pairs:
            assert (forecast[lower] <= forecast[upper]).all()
            ax.fill_between(forecast.date, forecast[lower], forecast[upper], color=BANDS[level], lw=0)
        ax.plot(history.date, history.y_true, "o-", color="#101010", lw=1.05, ms=2.6, zorder=4)
        ax.plot(forecast.date, forecast[point], "o-", color="#236fa7", lw=1.12, ms=3, zorder=5)
        if origin is not None:
            ax.axvline(origin, color="#6b6b70", lw=.7, dashes=(2.5, 2.5))
        ax.set_xlim(history.date.min() - pd.Timedelta(days=.6), forecast.date.max() + pd.Timedelta(days=.6))
        ax.yaxis.set_major_locator(MaxNLocator(5))
        ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
        date_ticks(ax, days)
        ax.tick_params(length=2.5, pad=2)
        lo, hi = ax.get_ylim()
        ax.set_ylim(lo, hi + .11 * (hi - lo))
        panel_label(ax, name)
        letter(ax, label, inside=True)
        axes.append(ax)

    for i, target in enumerate(SECTORS):
        sector, run_id = SECTORS[target]
        run = pred_dir / target / f"pred_{run_id}"
        fit = pd.read_csv(run / "fit_1step.csv", parse_dates=["date"])
        future = pd.read_csv(run / "forecast_future.csv", parse_dates=["date"])
        assert len(future) == 7 and future.date.min() == fit.date.max() + pd.Timedelta(days=1)
        history = fit.loc[fit.is_observed.eq(1), ["date", "y_true"]].tail(28 if i < 2 else 20)
        point = next(c for c in future if c.startswith("pred_point"))
        ax = fig.add_subplot(top[i] if i < 2 else bottom[0])
        draw(ax, "abc"[i], f"{sector}  |  Oct 2025 forecast", history, future, point,
             [(80, "pred_p10", "pred_p90")], 7, future.date.min())
        if i in {0, 2}:
            ax.set_ylabel("Daily load (data units)")
        if i == 2:
            origin = case.date.min()
            past = fit.loc[fit.date.between(origin - pd.Timedelta(days=19),
                                           origin - pd.Timedelta(days=1)) & fit.is_observed.eq(1),
                           ["date", "y_true"]]
            history = pd.concat([past, case[["date", "y_true_future"]].rename(columns={"y_true_future": "y_true"})])
            for col, suffix, title in [(1, "_model", "model quantiles"), (2, "", "calibrated quantiles")]:
                ax = fig.add_subplot(bottom[col])
                pairs = [(80, f"pred_p10{suffix}", f"pred_p90{suffix}"),
                         (70, f"pred_p15{suffix}", f"pred_p85{suffix}"),
                         (50, f"pred_p25{suffix}", f"pred_p75{suffix}")]
                draw(ax, "de"[col-1], f"Proxy backtest  |  Dec 2024  |  {title}",
                     history, case, "pred_point", pairs, 7, origin)
            common = (min(ax.get_ylim()[0] for ax in axes[-2:]), max(ax.get_ylim()[1] for ax in axes[-2:]))
            for ax in axes[-2:]:
                ax.set_ylim(*common)

    fig.legend([Line2D([], [], color="#236fa7", marker="o", ms=3),
                Patch(color=BANDS[80]), Patch(color=BANDS[70]), Patch(color=BANDS[50]),
                Line2D([], [], color=INK, marker="o", ms=3)],
               ["Orion median", "P10–P90", "P15–P85", "P25–P75", "Observations"],
               loc="center left", bbox_to_anchor=(.874, .709), labelspacing=1.0)
    fig.text(.068, .053, "The October forecasts share an origin of 11 Oct 2025. "
             "Panels d–e show the same selected historical case on 24–30 Dec 2024.", fontsize=7.7)
    return fig, axes


def tcrg_trace(model_root):
    source = model_root / "teamB/outputs/run_teamB_jiaozuo_20260228_184032/processed"
    weights = pd.read_csv(source / "window_scores_and_weights.csv", parse_dates=["window_end"]).tail(180)
    load = pd.read_parquet(source / "y_wide.parquet").set_index("date").sort_index()
    load.index = pd.to_datetime(load.index)
    load = load.loc[weights.window_end, list(SECTORS)]
    assert len(load) == len(weights) and weights.tau.nunique() == 1
    w = weights.weight.to_numpy()
    score = weights.score.to_numpy()
    tau = weights.tau.iat[0]
    assert np.allclose(w, np.minimum(1, tau / np.maximum(score, 1e-12)))
    flagged = (score > tau)
    indices = np.flatnonzero(flagged & ~np.r_[False, flagged[:-1]])
    dates = weights.window_end
    episodes = dates.iloc[indices]
    fig = plt.figure(figsize=(12, 7.2))
    grid = fig.add_gridspec(5, 1, height_ratios=[.74, .74, .74, 1.53, 1.58],
                            left=.087, right=.844, bottom=.096, top=.937, hspace=.68)
    axes = [fig.add_subplot(grid[i]) for i in range(5)]
    for i, (ax, (sector, (name, _))) in enumerate(zip(axes, SECTORS.items())):
        ax.plot(load.index, load[sector], color=["#3f5f9d", "#6dd1c1", "#6dd1c1"][i], lw=1.8)
        ax.text(1, .95, name, ha="right", va="top", transform=ax.transAxes, fontsize=7.5)
    main = axes[3]
    main.plot(dates, score, color="#70c4da", lw=2.15)
    main.plot(dates, np.where(flagged, score, np.nan), color="#067ba2", lw=2.25)
    main.scatter(dates[flagged], score[flagged], color="#067ba2", s=6, zorder=5)
    main.axhline(tau, color="#565656", linestyle="--", lw=1)
    main.set_title("TCRG window anomaly score", pad=5)
    main.set_ylabel("Score")
    final = axes[4]
    final.axhspan(0, 1, color="#edf5fa")
    final.fill_between(dates, 0, w, color="#bdbdbd", linewidth=0)
    final.plot(dates, w, color="#6d6d6d", lw=.95)
    final.set_ylim(0, 1.08)
    final.set_yticks([0, .5, 1])
    final.set_title("Training weight assigned to each window", pad=5)
    final.set_ylabel("Weight")
    for i, ax in enumerate(axes):
        for day in episodes:
            ax.axvline(day, color="#f3ba00", linestyle=(0, (4, 2)), lw=1, zorder=3)
        ax.set_xlim(dates.min(), dates.max())
        ax.spines[["right", "top"]].set_visible(False)
        ax.tick_params(axis="both", length=2.8, pad=2)
        if i != 4:
            ax.yaxis.set_major_locator(MaxNLocator(3))
        if i in {2, 4}:
            ax.xaxis.set_major_locator(mdates.MonthLocator())
            ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
        else:
            ax.set_xticks([])
    fig.text(.018, .795, "Daily load (data units)", rotation=90, rotation_mode="anchor", ha="center", va="center")
    fig.text(.465, .98, "Daily load observations", ha="center", fontsize=9)
    for first, second in [(2, 3), (3, 4)]:
        y = (axes[first].get_position().y0 + axes[second].get_position().y1)/2
        fig.text(.466, y, "↓", ha="center", va="center", size=13, weight="bold")
    fig.legend([Line2D([], [], color="#70c4da", lw=2), Line2D([], [], color="#067ba2", lw=2),
                Line2D([], [], color="#565656", lw=1, ls="--"),
                Line2D([], [], color="#f3ba00", lw=1.3, ls="--"), Patch(color="#bdbdbd")],
               ["Window score", "Score above threshold", f"Threshold {tau:.2f}", "Start of flagged run", "Window weight"],
               loc="center left", bbox_to_anchor=(.853, .375), labelspacing=.72)
    fig.text(.09, .031, "Dates denote the last observed day in each input window. April to October 2025.",
             fontsize=7.4)
    return fig, axes


def plot_geometry(ax, geom, **kwargs):
    xmin, xmax = ax.get_xlim()
    ymin, ymax = ax.get_ylim()
    extent = box(xmin, ymin, xmax, ymax)
    clipped = shape(geom).buffer(0).intersection(extent)
    polygons = [clipped] if clipped.geom_type == "Polygon" else getattr(clipped, "geoms", [])
    for polygon in polygons:
        if polygon.geom_type == "Polygon" and not polygon.is_empty:
            ax.add_patch(Polygon(polygon.exterior.coords, closed=True, **kwargs))


def scope_and_performance(artifacts):
    fig = plt.figure(figsize=(12, 3.72))
    grid = fig.add_gridspec(1, 3, left=.031, right=.968, bottom=.225, top=.78,
                           width_ratios=[1.2, .94, 1.2], wspace=.21)
    west, local, bar = (fig.add_subplot(grid[i]) for i in range(3))
    countries = json.loads((OUT / "east_asia_natural_earth.geojson").read_text(encoding="utf-8"))
    henan = json.loads((OUT / "henan_natural_earth.geojson").read_text(encoding="utf-8"))
    city = (113.24, 35.22)
    west.set_xlim(66, 143)
    west.set_ylim(17, 54.2)
    local.set_xlim(109, 119)
    local.set_ylim(30.42, 37.3)
    for feature in countries["features"]:
        name = feature["properties"]["name"]
        plot_geometry(west, feature["geometry"], facecolor="#d3d8da" if name == "China" else "#eef0ee",
                      edgecolor="#fafaf9", lw=.4)
    west.scatter(*city, s=29, color="#2c82f4", edgecolor="white", lw=.5, zorder=5)
    west.text(103.8, 39.1, "Jiaozuo", fontsize=8, weight="bold", ha="center")
    west.plot([108.2, city[0]], [38.6, city[1]], color=INK, lw=.72)
    scale_box = (110.3, 32.0, 7.2, 5.4)
    west.add_patch(Rectangle(scale_box[:2], *scale_box[2:], fill=False, linewidth=.9, zorder=4))
    plot_geometry(local, henan, facecolor="#d1d7d9", edgecolor="#f8f8f6", lw=.55)
    lx, ly = city
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            local.add_patch(Rectangle((lx + .57*(dx-.5), ly + .50*(dy-.5)), .57, .50,
                                      fc="#ee999a", ec="#815455", alpha=.53, lw=.48))
    local.scatter(*city, color="#2c82f4", s=32, zorder=5)
    local.annotate("Historical load", xy=city, xytext=(110.54, 36.43),
                   size=8, weight="bold", color="#1d71d7",
                   arrowprops={"arrowstyle": "-", "color": INK, "lw": .72})
    local.text(112.65, 30.87, "Weather and event context",
               size=7.8, weight="bold", color="#a52e36", va="center", ha="center")
    local.plot([lx+.87, 113.87, 113.87], [ly-.51, 33.08, 31.34],
               color=INK, lw=.72)
    for y, pos in [(scale_box[1] + scale_box[3], 1), (scale_box[1], 0)]:
        con = ConnectionPatch(xyA=(scale_box[0] + scale_box[2], y), coordsA=west.transData,
                              xyB=(0, pos), coordsB=local.transAxes, lw=.75, ls=(0, (4, 3)),
                              color=INK, zorder=4, clip_on=False)
        fig.add_artist(con)
    for ax, title in [(west, "Study Area"), (local, "Problem Formulation"), (bar, "Model Performance")]:
        ax.set_title(title, family="serif", weight="bold", fontsize=12.4, pad=11)
    for ax in [west, local]:
        ax.set_facecolor("#f8f8f6")
        ax.set_xticks([])
        ax.set_yticks([])
    snap = pd.read_csv(artifacts / "historical_baseline_snapshot.csv")
    methods = ["RMPF-Orion", "Ridge", "NLinear", "DLinear", "PatchTST"]
    values = snap[snap.target.eq("y_proxy_industry")].set_index("method").loc[methods, "MAPE(%)"]
    loc = np.arange(5)
    colors = ["#d2a000", "#526ca7", "#71b0c4", "#c3b167", "#338689"]
    bar.bar(loc, values, width=.61, color=colors)
    bar.set_xticks(loc, methods, size=7.2, fontfamily="serif", fontweight="bold")
    bar.set_xlim(-.57, 4.65)
    bar.set_ylim(0, 9.4)
    bar.set_yticks([0, 2, 4, 6, 8])
    bar.set_ylabel("MAPE (%)", family="serif", fontweight="bold", labelpad=5)
    bar.spines[["top", "right"]].set_visible(False)
    bar.tick_params(axis="x", length=0, pad=5)
    bar.tick_params(axis="y", length=2, pad=2)
    for idx, value in enumerate(values):
        bar.text(idx, value+.14, f"{value:.2f}", ha="center", va="bottom",
                 size=9.4, family="serif", weight="bold")
    fig.text(.029, .077, "Jiaozuo, Henan  |  Natural Earth", fontsize=7.2, color="#585858")
    fig.text(local.get_position().x0, .077, "Squares illustrate spatial context.", fontsize=7.2, color="#585858")
    fig.text(bar.get_position().x0, .077, "Proxy industry  |  archived holdout comparison", fontsize=7.2, color="#585858")
    return fig, [west, local, bar]


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--model-root", type=Path, required=True)
    args.add_argument("--figure-tools", type=Path, default=Path.home() / ".codex/skills/nature-figure/scripts")
    opts = args.parse_args()
    sys.path.insert(0, str(opts.figure_tools))
    from audit_panel_alignment import require_matplotlib_panel_alignment

    artifacts = PAPER / "artifacts/experiment_revision"
    results = [
        ("01_calendar_comparison", *calendar_plate(artifacts)),
        ("02_forecast_intervals", *forecast_strip(opts.model_root)),
        ("03_tcrg_window_trace", *tcrg_trace(opts.model_root)),
        ("04_study_area_and_benchmark", *scope_and_performance(artifacts)),
    ]
    with PdfPages(OUT / "RMPF-Orion_Reference_Style_Review.pdf") as collection:
        for name, fig, axes in results:
            exemptions = []
            if name == "04_study_area_and_benchmark":
                exemptions.append({"checks": ["panel-width"], "panels": ["b"],
                                   "reason": "Reference uses a deliberately narrower regional inset."})
            require_matplotlib_panel_alignment(fig, axes=axes, strict=True, exemptions=exemptions,
                                               json_out=OUT / "qa" / f"{name}.alignment.json")
            fig.savefig(OUT / f"{name}.png", dpi=300)
            fig.savefig(OUT / f"{name}.pdf")
            fig.savefig(OUT / f"{name}.svg")
            collection.savefig(fig)
            plt.close(fig)


if __name__ == "__main__":
    main()

