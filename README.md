# RMPF-Orion: Agency Electricity Purchase Forecasting

This repository brings together the current TSG manuscript source, the RMPF-Orion implementation and experiment code, and the editable research figures.

## Repository layout

- `maintext.tex`, `tsg_sections/`, `tsg_references.bib`, `templates/`, and `build_tsg.ps1`: the current Overleaf source snapshot downloaded on 2026-12-14.
- `figure/tsg_methods/`: figures used by the manuscript. Figures 1–4 include the updated black process connectors; data and feature traces retain their modality colors. Figure 3 labels the per-sector training setup explicitly.
- `figure/tsg_methods/RMPF-Orion_Method_Figures_Black.drawio` and PDF: the consolidated, editable four-page figure set.
- `figures/overall-framework/` and `figures/methods/`: standalone, editable sources and high-resolution exports for quick access.
- `research_workspace/Applied_Energy/`: project code, experiment scripts, reports, plots, and supporting materials from the local workspace.
- `research_workspace/rmpf_sources/`: editable figure sources and related RMPF-Orion authoring materials.
- `scripts/figure_pipeline/`: scripts used to prepare the updated figure assets.

## Build the manuscript

Use XeLaTeX with the included build script from the repository root:

```powershell
.\build_tsg.ps1
```

See `README_TSG.md` for the manuscript build notes and `research_workspace/Applied_Energy/output/RMPF-Orion_Source/README.md` for the forecasting code and experiment workflow.

## Data and artifacts not included

Large raw/processed datasets, model checkpoints and array-based training artifacts are intentionally omitted. Approximately 5.9 GB of such local binary artifacts were excluded. Temporary build products, caches, browser/session artifacts, unrelated internship documents, and the local API test log are also not part of this repository. Small experiment summaries and plots are retained where available. Put required datasets and checkpoints in the locations documented by the code before running experiments.
