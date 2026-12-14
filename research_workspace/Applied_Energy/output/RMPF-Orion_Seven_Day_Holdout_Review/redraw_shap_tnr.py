"""Re-export the manuscript SHAP plots with their archived data and Times New Roman."""

import argparse
from pathlib import Path
import sys
from unittest.mock import patch

import matplotlib as mpl
import numpy as np
import pandas as pd


HERE = Path(__file__).resolve().parent
FIGURES = HERE / "figure/tsg_word"


def times_new_roman(style):
    style()
    mpl.rcParams.update({
        "font.family": "Times New Roman",
        "mathtext.fontset": "custom",
        "mathtext.rm": "Times New Roman",
        "mathtext.it": "Times New Roman:italic",
        "mathtext.bf": "Times New Roman:bold",
        "pdf.fonttype": 42,
    })


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--paper-source", type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(args.paper_source.resolve()))
    import plot_multimodal_shap_group_figure as summary
    import shap_plot_utils as plots

    archive = summary.SRC_DIR
    importance = pd.read_csv(archive / "multimodal_shap_feature_importance.csv")
    feature_order = pd.read_csv(archive / "multimodal_shap_feature_name_map.csv")["feature"].tolist()
    values = np.load(archive / "multimodal_shap_values.npy")
    features = summary.load_feature_matrix(values.shape[0], feature_order)
    assert values.shape == features.shape
    # Verify the order against the SHAP statistics keyed by the original feature names.
    archived_means = importance.set_index("feature").loc[feature_order, "mean_abs_shap"]
    np.testing.assert_allclose(np.abs(values).mean(axis=0), archived_means, rtol=1e-6)

    summary_style = summary.set_style
    dependence_style = plots.set_publication_style
    draw_importance = summary.plot_feature_importance
    draw_modality = summary.plot_modality
    draw_beeswarm = summary.plot_beeswarm

    def plot_importance(ax, data):
        draw_importance(ax, data)
        ax.grid(False, axis="x")

    def plot_modality(ax, data):
        draw_modality(ax, data)
        ax.grid(False, axis="x")
        for label in ax.texts:
            label.set_linespacing(1.35)

    def plot_beeswarm(ax, data, shap_values, ranking):
        draw_beeswarm(ax, data, shap_values, ranking)
        ax.figure.axes[-1].yaxis.labelpad = -2

    qa = HERE / "qa"
    with (
        patch.object(summary, "set_style", lambda: times_new_roman(summary_style)),
        patch.object(summary, "load_feature_matrix", return_value=features),
        patch.object(summary, "plot_feature_importance", plot_importance),
        patch.object(summary, "plot_modality", plot_modality),
        patch.object(summary, "plot_beeswarm", plot_beeswarm),
        patch.object(summary, "OUT_DIR", qa),
    ):
        summary.main()
    (qa / "multimodal_shap_group_figure.pdf").replace(FIGURES / "shap_summary_tnr.pdf")

    with patch.object(plots, "set_publication_style", lambda: times_new_roman(dependence_style)):
        plots.plot_dependence_grid(
            features=importance["feature"].head(4).tolist(),
            shap_values=values,
            X_df=features,
            feature_names=feature_order,
            out_path=qa / "shap_dependence_tnr",
            title="Top embedding-feature SHAP dependence",
        )
    (qa / "shap_dependence_tnr.pdf").replace(FIGURES / "shap_dependence_tnr.pdf")


if __name__ == "__main__":
    main()
