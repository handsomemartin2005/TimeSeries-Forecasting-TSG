"""Additional diagnostics from the archived seven-day weighting experiment."""

import json
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator, ScalarFormatter, StrMethodFormatter
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import pymupdf


HERE = Path(__file__).resolve().parent
EXPERIMENT = HERE.parents[1] / "weight_ablation"
sys.path.insert(0, str(Path.home() / ".codex/skills/nature-figure/scripts"))
from audit_panel_alignment import require_matplotlib_panel_alignment

SECTORS = {"y_agri": "Agriculture", "y_resident": "Residential", "y_proxy_industry": "Proxy C&I"}
SEEDS = (5252, 5253, 5254)
ARMS = {"none": ("No weighting", "#bd624d", "s", "--"),
        "tail7": ("Last-seven-day weighting", "#306ca8", "o", "-")}
INK, GRID, BORDER = "#252b37", "#e1e3e9", "#777c85"
BLUE, CORAL = ARMS["tail7"][1], ARMS["none"][1]
mpl.rcParams.update({
    "font.family": ["Times New Roman", "Arial"], "font.size": 8.5,
    "axes.titlesize": 9.2, "axes.labelsize": 9, "axes.linewidth": .6,
    "axes.edgecolor": BORDER, "axes.axisbelow": True,
    "text.color": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK,
    "xtick.labelsize": 8, "ytick.labelsize": 8,
    "xtick.major.size": 2.2, "ytick.major.size": 2.2,
    "xtick.major.pad": 2.6, "ytick.major.pad": 2.4,
    "legend.frameon": False, "legend.fontsize": 8.4,
    "pdf.fonttype": 42, "svg.fonttype": "none",
})


def read_archives():
    root = EXPERIMENT / "results"
    protocol = json.loads((EXPERIMENT / "prepared/protocol.json").read_text(encoding="utf-8"))
    prediction_frames, history_frames = [], []
    common_calendar = None
    n_test, horizon = protocol["counts"]["test"], protocol["H"]
    for sector in SECTORS:
        for arm in ARMS:
            for seed in SEEDS:
                run = root / f"{sector}__{arm}__seed{seed}"
                p = pd.read_csv(run / "test_predictions.csv", parse_dates=["origin", "date"])
                p = p.sort_values(["origin", "horizon"]).reset_index(drop=True)
                expected = np.tile(np.arange(1, horizon + 1), n_test)
                np.testing.assert_array_equal(p.horizon, expected)
                np.testing.assert_array_equal((p.date - p.origin).dt.days, expected - 1)
                assert p.origin.nunique() == n_test and p.date.min() > pd.Timestamp(protocol["validation_end"])
                assert np.isfinite(p[["y_true", "y_pred"]].to_numpy()).all()
                calendar = p[["origin", "date", "horizon"]]
                if common_calendar is None:
                    common_calendar = calendar
                pd.testing.assert_frame_equal(calendar, common_calendar)
                h = pd.read_csv(run / "history.csv").sort_values("epoch")
                np.testing.assert_array_equal(h.epoch, np.arange(1, 31))
                assert np.isfinite(h.val_mae).all() and h.val_mae.gt(0).all()
                h["best_val_mae"] = h.val_mae.cummin()
                prediction_frames.append(p.assign(sector=sector, arm=arm, seed=seed))
                history_frames.append(h.assign(sector=sector, arm=arm, seed=seed))
    predictions = pd.concat(prediction_frames, ignore_index=True)
    assert predictions.groupby(["sector", "date"]).y_true.nunique().eq(1).all()
    return predictions, pd.concat(history_frames, ignore_index=True)


def panel(ax, letter, title=None):
    ax.text(0, 1.055, letter, transform=ax.transAxes, va="bottom", fontsize=12, weight="bold")
    if title:
        ax.set_title(title, fontsize=9.2, pad=5)


def arm_legend(fig):
    handles = [Line2D([], [], color=color, linestyle=linestyle, label=label, lw=1.15)
               for label, color, _, linestyle in ARMS.values()]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(.526, .985), ncol=2)


def agreement(predictions):
    sample = predictions.query("arm == 'tail7' and seed == 5252")
    matching = sample[sample.horizon.eq(1)].merge(
        sample[sample.horizon.eq(7)], on=["sector", "date"], suffixes=("_day1", "_day7"),
        validate="one_to_one",
    )
    assert matching.groupby("sector").size().eq(114).all()
    np.testing.assert_array_equal(matching.y_true_day1, matching.y_true_day7)
    fig, axes = plt.subplots(1, 3, figsize=(7.1, 3.0))
    fig.subplots_adjust(left=.113, right=.973, top=.778, bottom=.214, wspace=.30)
    bounds = [(0, 650, 200), (500, 3000, 750), (550, 1400, 250)]
    for letter, (sector, name), ax, (low, high, step) in zip("abc", SECTORS.items(), axes, bounds):
        rows = matching.loc[matching.sector.eq(sector)]
        assert rows[["y_true_day1", "y_pred_day1", "y_pred_day7"]].apply(
            lambda col: col.between(low, high).all()
        ).all()
        ax.plot([low, high], [low, high], color="#888f99", ls=(0, (2, 2)), lw=.86, zorder=2)
        ax.scatter(rows.y_true_day7, rows.y_pred_day7, marker="^", s=13,
                   color=CORAL, alpha=.51, linewidths=0, zorder=3)
        ax.scatter(rows.y_true_day1, rows.y_pred_day1, marker="o", s=11,
                   color=BLUE, alpha=.63, linewidths=0, zorder=4)
        ax.set(xlim=(low, high), ylim=(low, high), aspect="equal")
        ticks = np.arange(low, high + 1, step)
        ax.set_xticks(ticks)
        ax.set_yticks(ticks)
        ax.grid(color=GRID, lw=.45, ls=(0, (2, 2)))
        panel(ax, letter, name)
    axes[0].set_ylabel("Predicted daily load")
    axes[1].set_xlabel("Observed daily load")
    handles = [Line2D([], [], marker="o", linestyle="none", markersize=4, color=BLUE, label="Day 1"),
               Line2D([], [], marker="^", linestyle="none", markersize=4, color=CORAL, label="Day 7"),
               Line2D([], [], linestyle=":", lw=.9, color="#888f99", label="1:1 line")]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(.53, .985), ncol=3)
    return fig


def by_horizon(predictions):
    values = predictions.assign(ae=predictions.y_pred.sub(predictions.y_true).abs())
    seeds = values.groupby(["sector", "arm", "seed", "horizon"]).ae.agg(["size", "mean"])
    assert seeds["size"].eq(120).all()
    spread = seeds["mean"].groupby(["sector", "arm", "horizon"]).agg(["mean", "min", "max"])
    fig, axes = plt.subplots(1, 3, figsize=(7.1, 2.49))
    fig.subplots_adjust(left=.112, right=.974, top=.74, bottom=.258, wspace=.29)
    for letter, (sector, name), ax in zip("abc", SECTORS.items(), axes):
        for arm, (_, color, marker, linestyle) in ARMS.items():
            series = spread.loc[(sector, arm)]
            x = series.index.to_numpy()
            ax.fill_between(x, series["min"], series["max"], color=color, alpha=.13, lw=0)
            ax.plot(x, series["mean"], color=color, marker=marker, markersize=3.05,
                    lw=1.15, linestyle=linestyle, markerfacecolor="white", markeredgewidth=.85)
        ax.set_xlim(.74, 7.26)
        ax.set_xticks(np.arange(1, 8))
        ax.yaxis.set_major_locator(MaxNLocator(4))
        ax.grid(axis="y", color=GRID, lw=.46, ls=(0, (2, 2)))
        panel(ax, letter, name)
    axes[0].set_ylabel("Test MAE")
    axes[1].set_xlabel("Forecast lead (days)")
    arm_legend(fig)
    return fig


def convergence(history):
    spread = history.groupby(["sector", "arm", "epoch"]).best_val_mae.agg(["median", "min", "max"])
    assert spread["min"].min() > 0
    fig, axes = plt.subplots(2, 3, figsize=(7.1, 4.0))
    fig.subplots_adjust(left=.12, right=.974, top=.842, bottom=.125, wspace=.29, hspace=.52)
    for i, (sector, name) in enumerate(SECTORS.items()):
        overview, detail = axes[:, i]
        for arm, (_, color, _, linestyle) in ARMS.items():
            series = spread.loc[(sector, arm)]
            overview.fill_between(series.index, series["min"], series["max"], color=color,
                                  alpha=.13, lw=0, step="post")
            overview.step(series.index, series["median"], where="post", color=color,
                          lw=1.12, linestyle=linestyle)
            zoom = series.loc[8:30, "median"]
            detail.step(zoom.index, zoom, where="post", color=color, lw=1.12, linestyle=linestyle)
        for ax in (overview, detail):
            ax.grid(axis="y", color=GRID, lw=.46, ls=(0, (2, 2)))
        overview.set_yscale("log")
        overview.set_yticks([100, 1000, 5000])
        overview.yaxis.set_major_formatter(ScalarFormatter())
        overview.set_ylim(55, 8800)
        overview.set_xlim(.65, 30.35)
        overview.set_xticks([1, 10, 20, 30])
        overview.tick_params(axis="y", which="minor", length=0)
        detail.set_xlim(7.7, 30.3)
        detail.set_xticks([8, 15, 20, 25, 30])
        detail.yaxis.set_major_locator(MaxNLocator(3))
        detail.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
        panel(overview, "abc"[i], name)
        panel(detail, "def"[i])
    axes[0, 0].set_ylabel("Best validation MAE (log)")
    axes[1, 0].set_ylabel("Best validation MAE (detail)")
    axes[1, 1].set_xlabel("Training epoch")
    arm_legend(fig)
    return fig


def make_review(entries):
    fonts = Path("C:/Windows/Fonts")
    heading = ImageFont.truetype(str(fonts / "timesbd.ttf"), 29)
    note_font = ImageFont.truetype(str(fonts / "times.ttf"), 22)
    width = 1230
    sections = []
    review = pymupdf.open()
    for filename, title, note in entries:
        with pymupdf.open(HERE / f"{filename}.pdf") as figure:
            rect = figure[0].rect
            page = review.new_page(width=rect.width + 34, height=rect.height + 63)
            for label, font in [("TNR", "times.ttf"), ("TNRB", "timesbd.ttf")]:
                page.insert_font(fontname=label, fontfile=str(fonts / font))
            page.insert_text((17, 22), title, fontname="TNRB", fontsize=16, color=(.12, .19, .29))
            page.insert_text((17, 39), note, fontname="TNR", fontsize=9.4, color=(.25, .31, .39))
            page.draw_line((17, 47), (rect.width + 17, 47), color=(.83, .86, .89), width=.7)
            page.show_pdf_page(pymupdf.Rect(17, 52, rect.width + 17, rect.height + 52), figure, 0)
            scale = (width - 72) / rect.width
            pix = figure[0].get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False)
            thumb = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        section = Image.new("RGB", (width, thumb.height + 106), "white")
        text = ImageDraw.Draw(section)
        text.text((35, 19), title, fill=INK, font=heading)
        text.text((35, 60), note, fill="#495767", font=note_font)
        text.line((35, 91, width - 35, 91), fill="#d3dce5", width=2)
        section.paste(thumb, ((width - thumb.width) // 2, 101))
        sections.append(section)
    review.save(HERE / "additional_figures.pdf", deflate=True)
    review.close()
    total_height = sum(section.height for section in sections) + 24 * (len(sections) - 1)
    overview = Image.new("RGB", (width, total_height), "#e9edf2")
    start = 0
    for section in sections:
        overview.paste(section, (0, start))
        start += section.height + 24
    overview.save(HERE / "preview.png")


def main():
    data, history = read_archives()
    qa = HERE / "qa"
    qa.mkdir(exist_ok=True)
    charts = [
        ("forecast_agreement", agreement(data), "A. Forecast agreement at days 1 and 7",
         "114 shared test dates per sector. Last-seven-day weighting, seed 5252."),
        ("horizon_error", by_horizon(data), "B. Test error by forecast lead",
         "120 test windows per lead. Lines show the mean across three seeds and bands show their min–max range."),
        ("validation_convergence", convergence(history), "C. Best validation error during training",
         "Top row shows the three-seed median and range. Bottom row enlarges the median curves for epochs 8–30."),
    ]
    for filename, fig, _, _ in charts:
        require_matplotlib_panel_alignment(fig, strict=True, json_out=qa / f"{filename}.alignment.json")
        fig.savefig(HERE / f"{filename}.pdf")
        fig.savefig(HERE / f"{filename}.png", dpi=600)
        fig.savefig(HERE / f"{filename}.svg")
        plt.close(fig)
    make_review([(filename, title, note) for filename, _, title, note in charts])


if __name__ == "__main__":
    main()
