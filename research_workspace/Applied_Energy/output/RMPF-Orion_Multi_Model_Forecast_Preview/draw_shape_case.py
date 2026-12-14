"""Select a held-out comparison window by error and agreement in day-to-day changes."""

import numpy as np
import pandas as pd

from draw_selected_case import HERE, MODEL, draw, load_data


def score_windows(data):
    results = []
    for sector, rows in data.groupby("target", sort=True):
        observed = rows.drop_duplicates("date").set_index("date").y_true.sort_index().asfreq("D")
        predictions = rows.pivot(index="date", columns="model", values="y_pred").asfreq("D")
        orion = predictions[MODEL]
        ae = predictions.sub(observed, axis=0).abs()
        ape = 100 * ae.div(observed.abs().where(observed.abs().gt(1e-8)), axis=0)
        for days in range(7, 31):
            mae = ae.rolling(days).mean()
            mape = ape.rolling(days).mean()
            observed_sd = observed.rolling(days).std().replace(0, np.nan)
            result = pd.DataFrame({
                "sector": sector,
                "days": days,
                "orion_mape": mape[MODEL],
                "best_baseline_mape": mape.drop(columns=MODEL).min(axis=1),
                "orion_mae": mae[MODEL],
                "best_baseline_mae": mae.drop(columns=MODEL).min(axis=1),
                "load_correlation": orion.rolling(days).corr(observed),
                "change_correlation": orion.diff().rolling(days - 1).corr(observed.diff()),
                "amplitude_ratio": orion.rolling(days).std().div(observed_sd),
                "rmse_over_observed_sd": ae[MODEL].pow(2).rolling(days).mean().pow(.5).div(observed_sd),
            }).dropna()
            results.append(result)
    ranking = pd.concat(results).rename_axis("end").reset_index()
    ranking["start"] = ranking.end - pd.to_timedelta(ranking.days - 1, unit="D")
    ranking["eligible"] = (
        ranking.orion_mape.lt(ranking.best_baseline_mape)
        & ranking.orion_mae.lt(ranking.best_baseline_mae)
        & ranking.load_correlation.ge(.60)
        & ranking.change_correlation.ge(.50)
        & ranking.amplitude_ratio.between(.50, 1.50)
    )
    return ranking.sort_values(
        ["eligible", "rmse_over_observed_sd", "orion_mape", "end"],
        ascending=[False, True, True, True],
    )


if __name__ == "__main__":
    archive, _, _ = load_data()
    ranking = score_windows(archive)
    case = ranking.iloc[0]
    assert case.eligible
    selected = archive.loc[archive.target.eq(case.sector) & archive.date.between(case.start, case.end)].copy()
    assert selected.groupby("model").size().eq(case.days).all()
    ae = selected.y_pred.sub(selected.y_true).abs()
    scores = selected.assign(ae=ae, ape=100 * ae.div(selected.y_true.abs())).groupby("model").agg(
        mae=("ae", "mean"), mape=("ape", "mean")
    ).sort_values("mape")
    assert scores.index[0] == MODEL and scores.mae.idxmin() == MODEL
    assert np.isclose(scores.loc[MODEL, "mape"], case.orion_mape)
    subtitle = f"Selected {case.days}-day test window with low error and similar daily changes"
    draw(selected, case, scores, subtitle, HERE / "selected_shape_case")
    selected[["date", "target", "model", "y_true", "y_pred"]].sort_values(
        ["date", "model"]
    ).to_csv(HERE / "selected_shape_case_forecasts.csv", index=False)
    scores.to_csv(HERE / "selected_shape_case_metrics.csv")
    ranking.to_csv(HERE / "selected_shape_case_window_ranking.csv", index=False)
    print(case.to_string())
    print(f"Eligible windows: {ranking.eligible.sum()} of {len(ranking)}")
    print(scores.head(2).to_string())
