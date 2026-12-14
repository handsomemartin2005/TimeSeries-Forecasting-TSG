# Final verification report

## Status

PASS. The current reproducibility gate is **45/45 tests**, **15/15 ordered checksum entries**, **126/126 active manuscript cells**, **84 historical reconciliation cells with 81 preserved discrepancies**, and **24/24 external source hashes**. The active manuscript remains the previously compiled 26-page `maintext.pdf`; this documentation refresh did not change any scientific CSV/JSON artifact, figure, manuscript number, code file, or D: source file.

## Test suite

Command:

`C:\Users\A\AppData\Local\Programs\Python\Python311\python.exe -m unittest discover -s tests -v`

Final result: exit code 0; **45 tests passed**, 0 failures, 0 errors. The suite includes the explicit artifact-contract tests, real current-table integration, immutable historical snapshot checks, 24-file source-manifest hashing, environment-root override, strict truth validation, API consistency, production epoch-call safeguard, and plotting checksum refresh.

## Scientific artifact audit

| Artifact | Rows/documents | Identity/key | Result |
|---|---:|---|---|
| `active_table_validation.csv` | 126 | target, model, metric | 126/126 pass |
| `baseline_comparison_plot_data.csv` | 1,800 | target, date, model | unique |
| `baseline_metrics.csv` | 39 | target, model | unique, N > 0 |
| `baseline_predictions.csv` | 18,270 | target, date, model | unique |
| `experiment_config.json` | 1 | configuration | parsed |
| `extreme_case_dates.csv` | 257 | target, date | unique |
| `extreme_case_metrics.csv` | 12 | target, model | unique, N > 0 |
| `extreme_multimodal_plot_data.csv` | 24 | target, evaluation, model | unique |
| `historical_baseline_snapshot.csv` | 42 wide rows / 84 cells | method, target | immutable |
| `method_parameters.csv` | 13 | method | unique |
| `metric_reconciliation.csv` | 84 | target, model, metric | 81 historical differences |
| `modality_metrics_all.csv` | 12 | target, model | unique, N > 0 |
| `modality_predictions.csv` | 5,220 | target, date, model | unique |
| `orion_tail_metrics.csv` | 3 | target, model | unique, N > 0 |
| `source_input_manifest.csv` | 24 | relative identity | unique, hashes valid |

Sample counts remain unchanged:

| Target | Baseline/Orion dates | Four-modality dates | Extreme dates |
|---|---:|---:|---:|
| `y_agri` | 569 | 569 | 111 |
| `y_resident` | 569 | 569 | 113 |
| `y_proxy_industry` | 167 | 167 | 33 |

## Historical versus active table evidence

The two evidence identities are intentionally separate.

- `historical_baseline_snapshot.csv` was frozen from the pre-revision reconciliation before the manuscript rewrite. It contains the old 14-method x 3-target MAE/MAPE values (84 cells) with original source identity/line and an explicit freeze note. SHA-256: `a3cb46132ad9b537f8504048bc2e456d6c65f65020ff994e150b12ff490f778e`.
- `metric_reconciliation.csv` reads only that immutable snapshot. It retains 84 comparisons and the same 81 differences greater than 0.01 after rounding. It does not parse or describe the active table as historical evidence.
- `active_table_validation.csv` independently parses the current nine-cell-per-row table at `section/experiments.tex:118-132` and validates MAE/RMSE/MAPE for 14 methods x 3 scenarios. **All 126 cells pass** against generated baseline/Orion metrics.

Thus, 84/81 describes frozen historical reconciliation; 126/126 describes the current active table. They are not competing counts.

## Source reproducibility

`source_input_manifest.csv` records relative identity, role, target/variant, exact chosen path, byte size, and SHA-256 for **24 external inputs**:

- 3 Orion prediction CSVs;
- 12 modality prediction CSVs;
- 3 prediction `run_info.json` records;
- 3 target configuration files;
- 3 selected `trainer_state.json` records.

Independent re-reading verified **24/24 byte sizes and hashes**. `AGNO_PREDICTION_ROOT` can override the source root; the default remains `D:\PyCharmPojects\Agno_prediction`. The source tree was read only.

`experiment_config.json` separately identifies the historical snapshot, current table and lines, source manifest, and pipeline execution environment. Recorded versions describe the rerun environment, not historical checkpoint training: Python 3.11.9, pandas 3.0.3, NumPy 2.4.4, scikit-learn 1.9.0, PyTorch 2.11.0+cu128, and Windows `Windows-10-10.0.26200-SP0`.

## Ordered checksum contract

`checksums.sha256` has exactly **15 ordered entries**. The shared explicit allowlist covers the 13 required numeric/config/provenance files plus the two present Task 5 plot-data files:

1. `baseline_predictions.csv`
2. `baseline_metrics.csv`
3. `orion_tail_metrics.csv`
4. `modality_predictions.csv`
5. `modality_metrics_all.csv`
6. `extreme_case_dates.csv`
7. `extreme_case_metrics.csv`
8. `historical_baseline_snapshot.csv`
9. `metric_reconciliation.csv`
10. `active_table_validation.csv`
11. `method_parameters.csv`
12. `source_input_manifest.csv`
13. `experiment_config.json`
14. `baseline_comparison_plot_data.csv`
15. `extreme_multimodal_plot_data.csv`

The checksum manifest excludes itself. Unknown CSV/JSON files fail the contract. `plotting.build_all_figures()` refreshes the same manifest after writing both plot-data files. Independent recomputation verified **15/15 hashes**.

## Figures and compiled manuscript

| File | Bytes |
|---|---:|
| `figure/baseline_comparison_by_scenario.pdf` | 37,498 |
| `figure/baseline_comparison_by_scenario.png` | 619,782 |
| `figure/extreme_multimodal_comparison.pdf` | 28,527 |
| `figure/extreme_multimodal_comparison.png` | 141,994 |
| `maintext.pdf` | 11,940,641 |

The prior Task 7 build remains valid: 26 A4 pages, no LaTeX errors, unresolved references/citations, Overfull hboxes, clipped floats, table overflow, overlapping objects, or unreadable experiment type. Previously documented non-blocking warnings remain 31 Underfull hboxes, 4 Underfull vboxes, and three BibTeX missing-pages warnings.

## Remaining concerns

- The 81/84 differences are preserved historical evidence, not failures of the active 126-cell table.
- Orion checkpoint training cutoffs remain unrecoverable and may overlap diagnostic dates; same-source chronological retraining is still required for fair holdout or causal component claims.
- Pipeline environment versions do not establish the historical Orion training environment.

## Documentation-only refresh statement

This report update synchronized delivery documentation only. It did not alter code, paper numbers, generated CSV/JSON artifacts, checksums, figures, the compiled PDF, or any file under the external D: source root.
