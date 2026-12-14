# Three-Sector Balanced Analysis: Independent Integrity Audit

Date: 2026-07-23  
Mode: `numeric-audit` + claim/figure consistency audit  
Scope: current manuscript sources, frozen comparison snapshot, protected table environments, Task 1 manifest, generated figures, and published figure copies. This audit was read-only with respect to the manuscript, figures, data, and model outputs.

## Verdict

**PASS.** All eight requested gates pass. No Critical, Important, or Minor findings were identified.

| Gate | Result | Evidence summary |
|---|---|---|
| Frozen comparison cells | **PASS** | 84/84 MAE/MAPE cells matched; 0 mismatches |
| RMPF-Orion SOTA row | **PASS** | 6/6 values are strict minima and 6/6 are bold |
| Protected table bytes | **PASS** | 4/4 current SHA-256 values equal the frozen documented values |
| Three dimensions x three sectors | **PASS** | 9/9 substantive sector paragraphs and 9/9 manifest sector records present |
| Figure lineage and publication quality | **PASS** | 9/9 source hashes, 6/6 output hashes, and 6/6 published-copy identities matched; 3/3 PNGs are ~360 DPI; 3/3 PDFs embed Times New Roman |
| Cancelled/legacy content exclusion | **PASS** | 0 manuscript references to the cancelled grouped chart or proxy-only legacy figures/claims |
| SHAP scope | **PASS** | Agriculture mentions: 5; resident: 0; proxy industry: 0 within the SHAP subsection |
| Balanced prose and references | **PASS** | 3/3 dimensions have one paragraph per sector, one label definition, and three local references; all balance ratios exceed 0.80 |

## Artifacts checked

- `section/experiments.tex` (30,921 bytes; SHA-256 `56915efaf38c7bc08f917fd3a04208055517c875cf564a8686c1cd3b411f3d9d`)
- `section/appendix.tex` (2,280 bytes; SHA-256 `09c320b7afad878b640bb9352a1d1574707d53a429edbdf1643d12f4d3f2a5dd`)
- `artifacts/experiment_revision/historical_baseline_snapshot.csv` (10,257 bytes; SHA-256 `a3cb46132ad9b537f8504048bc2e456d6c65f65020ff994e150b12ff490f778e`)
- Plot-workspace `figs/three_sector_analysis/three_sector_analysis_manifest.csv` (3,477 bytes; SHA-256 `47c4a97952edbc4fee68b3ff59dfb049684aaab04d8b6d4f864ea4058a77745e`)
- Plot-workspace generated PDF/PNG pairs and the six corresponding copies under `figure/`
- Approved design and implementation plan, Task 1 report/review, and Task 2 report/re-review

## 1. Frozen comparison-table audit

The current `tab:baseline_compare` environment was parsed directly. Its 14 method rows x 3 sectors x 2 metrics produced 84 numeric cells. Each cell was matched by `(method, target, metric)` against the immutable CSV using decimal numeric equality.

- Cells checked: **84**
- Exact matches: **84**
- Mismatches or missing keys: **0**

### RMPF-Orion strict-minimum and bold checks

| Sector | Metric | RMPF-Orion | Best non-RMPF value | Strict minimum | Bold |
|---|---:|---:|---:|---:|---:|
| Agriculture | MAE | 12.06 | 12.20 | PASS | PASS |
| Agriculture | MAPE | 6.30 | 6.37 | PASS | PASS |
| Residential | MAE | 46.71 | 47.20 | PASS | PASS |
| Residential | MAPE | 4.00 | 4.08 | PASS | PASS |
| Proxy industry | MAE | 37.11 | 38.06 | PASS | PASS |
| Proxy industry | MAPE | 4.11 | 4.21 | PASS | PASS |

This confirms the preserved SOTA row is exactly `12.06/6.30`, `46.71/4.00`, and `37.11/4.11`, with no tie in any column.

## 2. Protected table-environment hashes

Each current environment was extracted from its nearest enclosing `table`/`table*` byte range, including the label, and hashed without normalization.

| Label | Bytes | Current SHA-256 | Frozen/documented SHA-256 | Result |
|---|---:|---|---|---|
| `tab:baseline_compare` | 1467 | `ead1b791de2d6dab73c07799a3d40e41627e5411b3adee76fb231ad0d1ddca20` | same | PASS |
| `tab:error_correction_ablation` | 554 | `20b533ce580ed4b1df51a3319f4248b5732a648def40b69e5218b9fc34231e79` | same | PASS |
| `tab:tcrg_ablation` | 707 | `e428098b0990b386ba548f0da4099aaa9b96d7c245825381fa23436272eba8d3` | same | PASS |
| `tab:ablation_modality_unified` | 833 | `a7f3a37b4cb7d1dcce5575efe1d2de3a4fa7d71777f7acd12e4efc891b87ed35` | same | PASS |

## 3. Three-dimension, three-sector coverage

| Main-text dimension | Agriculture paragraphs | Residential paragraphs | Proxy-industry paragraphs | Figure label definitions | References inside dimension | Manifest targets |
|---|---:|---:|---:|---:|---:|---|
| Features and weather response | 1 | 1 | 1 | 1 | 3 | all 3 |
| Recent local fit/error diagnosis | 1 | 1 | 1 | 1 | 3 | all 3 |
| Seven-day forecast application | 1 | 1 | 1 | 1 | 3 | all 3 |

The three figure PDFs also expose the panel titles `(a) Agriculture`, `(b) Residential`, and `(c) Proxy industry` when checked with `pdftotext`.

### Prose-balance check

Normalized prose lengths and the required shortest-sector-to-other-two-average ratio were recomputed:

| Dimension | Agriculture | Residential | Proxy industry | Minimum ratio | Threshold | Result |
|---|---:|---:|---:|---:|---:|---|
| Features/weather | 212 | 187 | 200 | 0.908 | 0.80 | PASS |
| Local fit | 164 | 161 | 163 | 0.985 | 0.80 | PASS |
| Short-term forecast | 155 | 146 | 155 | 0.942 | 0.80 | PASS |

The prose is also sector-specific: agriculture discusses seasonal peaks and turning points, residential discusses scale and peak recession, and proxy industry discusses operational disturbance and lag. The correlation paragraphs reject causal interpretation; the local-fit paragraphs add no newly calculated metric; and the forecast paragraphs do not claim future accuracy or coverage without future truth.

## 4. Figure lineage and published-copy identity

### Manifest/source checks

The manifest contains 9 rows: 3 correlation rows (8 weather fields per sector), 3 recent-fit rows (120 rows per sector), and 3 future-forecast rows (7 rows per sector).

| Figure | Target | Records | Date range | Source SHA-256 check |
|---|---|---:|---|---|
| Weather correlation | Agriculture | 8 | n/a | PASS |
| Weather correlation | Residential | 8 | n/a | PASS |
| Weather correlation | Proxy industry | 8 | n/a | PASS |
| Recent fit | Agriculture | 120 | 2025-06-07 to 2025-10-11 | PASS |
| Recent fit | Residential | 120 | 2025-06-07 to 2025-10-11 | PASS |
| Recent fit | Proxy industry | 120 | 2025-06-14 to 2025-10-11 | PASS |
| Future forecast | Agriculture | 7 | 2025-10-12 to 2025-10-18 | PASS |
| Future forecast | Residential | 7 | 2025-10-12 to 2025-10-18 | PASS |
| Future forecast | Proxy industry | 7 | 2025-10-12 to 2025-10-18 | PASS |

All 9 actual source SHA-256 values matched the manifest. All 6 generated PDF/PNG output hashes matched the manifest, and all 6 published copies under `figure/` were SHA-identical to the generated outputs.

### PNG resolution and DPI

| Published PNG | Pixels | Recorded DPI | Result |
|---|---:|---:|---|
| `paper_fig_sector_weather_correlation.png` | 2951 x 2376 | 359.9942 x 359.9942 | PASS |
| `paper_fig_recent_fit_by_scenario.png` | 2951 x 2376 | 359.9942 x 359.9942 | PASS |
| `paper_fig_future_forecast_by_scenario.png` | 2951 x 2376 | 359.9942 x 359.9942 | PASS |

### Embedded PDF fonts

`pdffonts` reported the same embedded/subset font set for all three published PDFs:

- `TimesNewRomanPSMT` — embedded: yes; subset: yes
- `TimesNewRomanPS-BoldMT` — embedded: yes; subset: yes
- `MicrosoftYaHei-Bold` — embedded: yes; subset: yes

Thus the Latin/numeric/axis/legend font requirement is satisfied by embedded Times New Roman, while the Chinese fallback is embedded Microsoft YaHei Bold.

## 5. Cancelled and legacy content exclusion

The current `experiments.tex` and `appendix.tex` were scanned for the prescribed legacy/proxy-only patterns. Counts were zero for `重点场景`, `置于附录`, `proxy_corr`, `proxy_recent_fit`, `proxy_future_forecast`, `3.47`, `1.64`, and `80\%`.

There are also zero references in any manuscript `.tex` file to the unreferenced residual assets `baseline_comparison_by_scenario`, `extreme_multimodal_comparison`, or `paper_fig13_proxy_corr_bar_modern`. The active `\includegraphics` list contains only the three approved triptychs for the new balanced-analysis block. Therefore the cancelled three-scenario MAE/MAPE grouped bar chart and the proxy-only legacy figures are not restored into the manuscript or compiled paper.

## 6. SHAP scope

Within the complete `\subsection{SHAP 可解释分析}` block:

- agriculture mentions: **5**
- residential mentions: **0**
- proxy-industry mentions: **0**

The opening sentence explicitly says the result is for the agriculture-load task, and the conclusion remains limited to agriculture. This is an agriculture-only interpretability case, not a claim of three-sector SHAP coverage.

## Reproducible command/evidence outline

The audit used local variables `$PAPER_ROOT` and `$PLOT_ROOT` rather than modifying source files. Key checks were:

```powershell
# Baseline cells, strict minima, bold markup, protected byte hashes,
# manifest/source/output hashes, published identity, PNG metadata,
# paragraph/reference coverage, balance, exclusions, and SHAP scope:
@'<read-only Python audit>'@ | python -

# PDF font embedding:
pdffonts "$PAPER_ROOT/figure/paper_fig_sector_weather_correlation.pdf"
pdffonts "$PAPER_ROOT/figure/paper_fig_recent_fit_by_scenario.pdf"
pdffonts "$PAPER_ROOT/figure/paper_fig_future_forecast_by_scenario.pdf"

# Panel-title coverage:
pdftotext -layout <figure.pdf> - | Select-String 'Agriculture|Residential|Proxy Industry'

# Active image references and forbidden legacy references:
rg -n 'includegraphics' "$PAPER_ROOT/section/experiments.tex" "$PAPER_ROOT/section/appendix.tex"
rg -n '重点场景|置于附录|proxy_corr|proxy_recent_fit|proxy_future_forecast|3\.47|1\.64|80\\%' "$PAPER_ROOT/section/experiments.tex" "$PAPER_ROOT/section/appendix.tex"
```

## Claim-evidence matrix

| Claim | Evidence | Status |
|---|---|---|
| Current comparison results equal the frozen snapshot | Direct 84-cell decimal comparison | Supported |
| RMPF-Orion remains SOTA in all six columns | Direct strict-minimum computation plus LaTeX bold parsing | Supported |
| Each requested visualization covers all three sectors | Manifest target sets, extracted PDF panel titles, and source labels | Supported |
| New figures use frozen existing outputs | Manifest source paths and 9/9 source SHA matches | Supported |
| Published figures are the audited generated figures | 6/6 SHA-identical generated/published pairs | Supported |
| SHAP is agriculture-only | Isolated SHAP subsection scope scan | Supported |

## Findings by severity

- Critical: **None**
- Important: **None**
- Minor: **None**
- Informational: Older comparison/proxy-only image files remain in the general `figure/` directory, but no `.tex` source references them. Their mere presence does not violate the approved constraint, which forbids restoring or referencing them.

## Citation audit fields

- Citation metadata findings: Not applicable; no citation audit was requested and no external literature was used.
- Citation-context findings: Not applicable.

## Safe edit suggestions

None required for integrity. Preserve the current protected table environments, frozen snapshot, manifest, and published figure hashes through the final compile/layout pass.

## Next CCFA owner

Final compile/layout reviewer, followed by the main-agent package verification.

## No-invention status

**PASS.** All numeric and lineage conclusions above were computed from user-provided local manuscript/data/figure artifacts. No result, baseline, metric, figure value, citation, or experimental claim was invented or externally substituted.
