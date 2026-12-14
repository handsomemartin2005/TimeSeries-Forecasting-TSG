# Authoritative Experiment Results Restore Design

## Objective

Restore the manuscript to the empirical results shown in `C:\Users\A\Downloads\maintext(1).pdf`, while making only one substantive addition: give every baseline model its own short introduction with its recorded parameter settings.

## Authoritative evidence

1. `C:\Users\A\Downloads\maintext(1).pdf` is the authoritative manuscript version for tables, figures, numerical claims, captions, and result interpretation.
2. `artifacts/experiment_revision/historical_baseline_snapshot.csv` is the local machine-readable backup of Table 4 and must match the PDF exactly.
3. Existing experiment outputs under `D:\PyCharmPojects\Agno_prediction` may be used only to verify parameter settings and provenance. They must not be used to replace or recompute the PDF's reported values.

## Scope

- Restore the SOTA comparison values and the associated result claims from the authoritative PDF.
- Preserve the original prediction, ablation, and extreme-scenario figures already present in that version.
- Do not create or include the proposed three-scenario MAE/MAPE grouped bar chart.
- Replace the grouped baseline-description table with one concise paragraph for each of the 13 baselines: Naive-last, Drift, Seasonal naive, Moving average, Exponential smoothing, Ridge, ElasticNet, Random Forest, ExtraTrees, HistGradientBoosting, NLinear, DLinear, and PatchTST.
- Each paragraph states the model family, prediction mechanism, and the parameter setting actually used by the preserved experiment.
- RMPF-Orion remains described by the method section and a short comparison-section transition; it is not counted as a baseline.

## Integrity constraints

- No reported MAE, RMSE, MAPE, sample count, improvement percentage, ablation value, or extreme-scenario result may be changed from the authoritative PDF.
- No baseline may be rerun and no metric may be regenerated for replacement in the manuscript.
- If a parameter cannot be verified from a preserved artifact or source, describe only the verified setting; do not invent a default.
- Numerical fidelity must be checked across the abstract, introduction, experiment section, conclusion, and appendix against the corresponding PDF location. Distinct tables in the PDF use distinct evaluation scopes; their values must remain distinct rather than being forcibly unified.

## Verification

1. Compare every Table 4 value against `historical_baseline_snapshot.csv` and the PDF.
2. Extract the compiled PDF text and verify the authoritative table values and SOTA claims.
3. Render the affected pages and visually inspect table overflow, paragraph spacing, figure placement, and the absence of the cancelled grouped bar chart.
4. Have independent agents perform numerical audit and compile/layout review after the restoration edit.
