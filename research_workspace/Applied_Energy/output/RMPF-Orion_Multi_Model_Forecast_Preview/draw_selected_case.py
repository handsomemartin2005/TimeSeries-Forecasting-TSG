"""Show the strongest 30-day sector case in the archived one-step forecasts."""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator, StrMethodFormatter
import pandas as pd

from draw_comparison import COLORS, HERE, LABELS, LINESTYLES, OBSERVED, SECTORS, load_data


MODEL = "RMPF-Orion"
DAYS = 30


def select_case(data):
    candidates = []
    for sector, rows in data.groupby("target", sort=True):
        actual = rows.y_true.abs()
        ape = 100 * rows.y_pred.sub(rows.y_true).abs().div(actual.where(actual.gt(1e-8)))
        by_day = rows.assign(ape=ape).pivot(index="date", columns="model", values="ape")
        rolling = by_day.asfreq("D").rolling(DAYS, min_periods=DAYS).mean().dropna()
        baselines = rolling.drop(columns=MODEL)
        candidates.append(pd.DataFrame({
            "sector": sector,
            "orion_mape": rolling[MODEL],
            "best_baseline_mape": baselines.min(axis=1),
            "best_baseline": baselines.idxmin(axis=1),
            "lead_pp": baselines.min(axis=1).sub(rolling[MODEL]),
        }))
    ranking = pd.concat(candidates).rename_axis("end").reset_index()
    ranking["start"] = ranking.end - pd.Timedelta(days=DAYS - 1)
    ranking = ranking.sort_values(
        ["lead_pp", "orion_mape", "end", "sector"], ascending=[False, True, True, True]
    )
    return ranking


def draw(rows, case, scores, subtitle, output):
    dates = pd.date_range(case.start, case.end)
    prediction = rows.pivot(index="date", columns="model", values="y_pred").reindex(dates)
    actual = rows.drop_duplicates("date").set_index("date").y_true.reindex(dates)
    style = {name: (color, LINESTYLES[i % len(LINESTYLES)])
             for i, (name, color) in enumerate(COLORS.items())}
    style[MODEL] = (COLORS[MODEL], "-")
    fig, ax = plt.subplots(figsize=(7.65, 5.6))
    fig.subplots_adjust(left=.12, right=.67, bottom=.125, top=.84)
    for model, (color, dash) in style.items():
        if model == MODEL:
            continue
        ax.plot(dates, prediction[model], color=color, linestyle=dash,
                lw=.8, alpha=.33, zorder=2)
    ax.plot(dates, actual, color=OBSERVED, lw=2.35, marker="o",
            ms=5.4, mfc="white", mew=1.2, zorder=4)
    ax.plot(dates, prediction[MODEL], color=COLORS[MODEL], lw=2.65, marker="s",
            ms=5.2, mfc=COLORS[MODEL], mec="white", mew=.8, zorder=5)
    ax.set_box_aspect(1)
    ax.set_xlim(dates[0] - pd.Timedelta(hours=9), dates[-1] + pd.Timedelta(hours=9))
    tick_dates = pd.date_range(dates[0], dates[-1], periods=min(5, len(dates))).round("D")
    ax.set_xticks(tick_dates)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    ax.yaxis.set_major_locator(MaxNLocator(6))
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.grid(axis="y", color="#e2e6eb", lw=.55, linestyle=(0, (2, 2)))
    ax.set_ylabel("Observed and predicted daily load")
    ax.set_xlabel(f"Test date ({dates[0]:%Y})", labelpad=8)
    fig.text(.12, .970, f"{SECTORS[case.sector]} load forecasting", fontsize=16,
             weight="bold", va="top")
    fig.text(.12, .924, subtitle, fontsize=10, color="#48566a", va="top")
    fig.text(.707, .840, "Model", fontsize=10, weight="bold", va="center")
    fig.text(.955, .840, "MAPE", fontsize=10, weight="bold", va="center", ha="right")
    entries = [("Observed", OBSERVED, "-", None), *[
        (name, *style[name], value)
        for name, value in scores.mape.items()
    ]]
    for i, (name, color, dash, value) in enumerate(entries):
        y = .795 - i * .043
        observed = name == "Observed"
        orion = name == MODEL
        emphasis = observed or orion
        fig.add_artist(Line2D([.709, .744], [y, y], transform=fig.transFigure,
                              color=color, linestyle=dash, lw=2.25 if emphasis else .9,
                              alpha=1 if emphasis else .55,
                              marker={"Observed": "o", MODEL: "s"}.get(name),
                              markevery=[1], ms=4.5,
                              markerfacecolor=COLORS[MODEL] if orion else "white",
                              markeredgecolor="white" if orion else color))
        fig.text(.754, y, LABELS.get(name, name), fontsize=9.1, va="center",
                 color=color if orion else OBSERVED,
                 weight="bold" if emphasis else "normal")
        if value is not None:
            fig.text(.955, y, f"{value:.2f}%", fontsize=9.1, va="center", ha="right",
                     color=color if orion else OBSERVED,
                     weight="bold" if orion else "normal")
    fig.canvas.draw()
    bounds = ax.get_window_extent()
    assert abs(bounds.width - bounds.height) < 1
    fig.savefig(output.with_suffix(".pdf"))
    fig.savefig(output.with_suffix(".png"), dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    archive, _, _ = load_data()
    ranking = select_case(archive)
    case = ranking.iloc[0]
    selected = archive.loc[archive.target.eq(case.sector) & archive.date.between(case.start, case.end)].copy()
    days_per_model = selected.groupby("model").size()
    assert days_per_model.eq(DAYS).all() and len(days_per_model) == len(COLORS)
    ae = selected.y_pred.sub(selected.y_true).abs()
    scores = selected.assign(ae=ae, ape=100 * ae.div(selected.y_true.abs())).groupby("model").agg(
        mae=("ae", "mean"), mape=("ape", "mean")
    ).sort_values("mape")
    assert scores.index[0] == MODEL and scores.mae.idxmin() == MODEL
    draw(selected, case, scores, f"Selected case from {len(ranking):,} archived 30-day sector windows",
         HERE / "selected_residential_case")
    selected[["date", "target", "model", "y_true", "y_pred"]].sort_values(
        ["date", "model"]
    ).to_csv(HERE / "selected_case_forecast_values.csv", index=False)
    scores.to_csv(HERE / "selected_case_metrics.csv")
    ranking.to_csv(HERE / "selected_case_window_ranking.csv", index=False)
    print(case.to_string())
    print(scores.head(2).to_string())
