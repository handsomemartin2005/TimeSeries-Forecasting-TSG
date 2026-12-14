# Authoritative results restore: independent numerical audit

## Verdict

**PASS.** No numerical or provenance discrepancy was found in the restored manuscript. This was a read-only audit of the LaTeX sources: no result was recomputed, substituted, or edited.

## Evidence identity

| Evidence | Role | SHA-256 |
|---|---|---|
| Supplied `maintext(1).pdf` | Authoritative manuscript for tables, claims, captions, and evaluation-scope identity | `49b708766da84af948b171f136194627fdee32357518900bac1f89888b35b535` |
| `historical_baseline_snapshot.csv` | Machine-readable Table 4 snapshot | `a3cb46132ad9b537f8504048bc2e456d6c65f65020ff994e150b12ff490f778e` |
| `method_parameters.csv` | Preserved baseline-parameter evidence | `eb91bb6bd1a08860fd1ab54b901d88eab1c7c1e8518ad360ef6352ce9087ea15` |

The supplied PDF has 23 pages. PDF pages 15, 17, 18, 20, and 21 were checked through layout-preserving text extraction and direct rendered-page inspection.

## Audit summary

| Check | Items | Result |
|---|---:|---|
| Table 4: LaTeX versus frozen CSV | 84 numeric cells | 84/84 PASS |
| Table 4: frozen CSV/LaTeX versus authoritative PDF | 84 numeric cells | 84/84 PASS |
| PDF Tables 1, 5, 6, and 7 versus LaTeX | 81 numeric cells | 81/81 PASS |
| Abstract, conclusion, and appendix scoped values | 30 numeric values | 30/30 PASS |
| Rejected rewrite signatures | 6 signatures | 6/6 absent |
| Independent baseline paragraphs | 13 baselines | 13/13 PASS |
| Baseline paragraph parameters versus preserved rows | 13 composite comparisons | 13/13 PASS |

Total authoritative numerical comparisons: **195/195 PASS** (84 Table 4 cells + 81 cells in Tables 1/5/6/7 + 30 cross-section values).

## 1. Authoritative PDF Table 4: complete 84-cell audit

Current source: `section/experiments.tex` (`tab:baseline_compare`). The supplied PDF calls this Table 4; after its former grouped-description Table 3 was replaced by 13 prose paragraphs, the revised manuscript numbers this comparison table consecutively as Table 3. This numbering-only change does not affect the audited content.

- Parsed shape: 14 method rows x 3 scenarios x 2 metrics = **84 cells**.
- Scenario order: agriculture, resident, proxy industry.
- Metric order within each scenario: MAE, MAPE.
- All values were formatted to two decimals and compared by `(method, target, metric)` with the frozen snapshot.
- Result: **84/84 exactly equal**; no missing method, duplicate key, changed value, or order-dependent substitution.
- Each of the 14 six-value method rows was also found with the same values in authoritative PDF Table 4 on PDF page 17.

The restored RMPF-Orion row is `12.06/6.30`, `46.71/4.00`, and `37.11/4.11`, exactly as recorded in both authoritative sources.

## 2. Other authoritative tables

### Table 1: overall rolling one-step performance

Current source: `section/experiments.tex:63-78`; authoritative PDF page 15.

- Agriculture: `2813, 17.38, 32.97, 12.19`.
- Resident: `2806, 138.68, 211.39, 13.31`.
- Proxy industry: `831, 57.74, 77.76, 7.17`.
- Mean: `71.27, 107.37, 10.89`.
- Checked numeric cells: **15/15 PASS**.

### Table 5: output-error correction-head ablation

Current source: `section/experiments.tex:204-219`; authoritative PDF page 17.

- Three scenarios x six reported values = **18/18 PASS**.
- The agriculture, resident, and proxy-industry rows preserve the PDF's separate correction-head scope, including the corrected MAE/MAPE values `12.06/6.30`, `46.71/4.00`, and `37.11/4.11`.

### Table 6: TCRG ablation

Current source: `section/experiments.tex:223-241`; authoritative PDF page 18.

- Six setting rows x four numeric fields = **24/24 PASS**.
- Evaluation counts, MAE, RMSE, and MAPE all match the PDF, including the distinct `2813/2813/810` evaluation scopes and the before/after MAPE pairs `12.37 -> 12.34`, `9.64 -> 9.60`, and `7.13 -> 7.08`.

### Table 7: multimodal-input ablation

Current source: `section/experiments.tex:245-263`; authoritative PDF page 18.

- Four input rows x six numeric fields = **24/24 PASS**.
- All TS, TS+Text, TS+Cloud, and TS+Text+Cloud MAE/MAPE values match the PDF.
- The full-modality resident and proxy-industry MAPE values remain `9.57` and `7.11`.

## 3. Cross-section scope preservation

Distinct PDF result scopes remain distinct; the audit did not require Table 1, Table 4, Table 6, or appendix values to agree with one another.

### Abstract

Current source: `section/abstract.tex:2`; authoritative PDF page 1.

- Mean MAE/RMSE/MAPE: 3 values.
- TCRG before/after MAPE values: 6 values.
- Full-modality resident/proxy MAPE values: 2 values.
- Result: **11/11 PASS**.

### Conclusion

Current source: `section/conclusion.tex:9`; authoritative PDF pages 19-20.

- Mean MAE/RMSE/MAPE: 3 values.
- Agriculture/resident/proxy MAPE values: 3 values.
- Result: **6/6 PASS**.

These are Table 1 overall-output values (`71.27/107.37/10.89` and `12.19/13.31/7.17`), not the Table 4 comparison values.

### Appendix

Current sources: `section/appendix.tex:3-18` and `section/appendix.tex:21-36`; authoritative PDF pages 20-21.

- Agriculture MAE/RMSE/MAPE: 3 values.
- Agriculture correlation coefficients: 4 values.
- Resident MAE/RMSE/MAPE: 3 values.
- Resident correlation coefficients: 3 values.
- Result: **13/13 PASS**.

The agriculture appendix retains `17.35/32.71/12.37`, which is its own PDF scope and is not forcibly replaced by Table 1's `17.38/32.97/12.19` or Table 4's `12.06/6.30`. The resident appendix retains `138.68/211.39/13.31` as shown in the PDF. Seasonal descriptions and all displayed correlation signs also match the source pages.

The introduction contains no restored experiment-result table that requires cross-protocol substitution; it was included in the rejected-content scan below.

## 4. Rejected rewrite content

Scope scanned: `maintext.tex`, `section/abstract.tex`, `section/introduction.tex`, `section/experiments.tex`, `section/conclusion.tex`, and `section/appendix.tex`.

| Rejected signature | Matches |
|---|---:|
| `39.75` | 0 |
| `140.43` | 0 |
| `57.72` | 0 |
| `旧输出诊断` | 0 |
| training-evaluation-overlap wording (`训练...评价重叠`) | 0 |
| `baseline_comparison_by_scenario` | 0 |

Result: **6/6 rejected signatures absent**. The cancelled grouped baseline-comparison figure is neither referenced nor included by the active manuscript sources.

## 5. Baseline paragraph and parameter audit

Current source: `section/experiments.tex:135-163`.

Exactly 13 independent `\paragraph{...}` descriptions occur, in the approved order, and RMPF-Orion is not counted as a baseline. `method_parameters.csv` has exactly 13 unique matching method rows and 70 recorded key-hyperparameter fields. Every parameter stated in the concise paragraphs agrees with the corresponding preserved row; no conflicting or invented value was found.

| Baseline | Preserved settings checked against paragraph | Result |
|---|---|---|
| Naive-last | lag 1; rolling one-step | PASS |
| Drift | lookback 7; rolling one-step | PASS |
| Seasonal naive | season 7; rolling one-step | PASS |
| Moving average | window 7; rolling one-step | PASS |
| Exponential smoothing | alpha 0.3; rolling one-step | PASS |
| Ridge | alpha 1.0; lags 1-7; rolling 7/14 statistics; calendar/time features; training-only scaling | PASS |
| ElasticNet | alpha 0.001; L1 ratio 0.5; max iterations 10000; seed 42; shared feature schema; training-only scaling | PASS |
| Random Forest | 300 trees; depth 12; minimum leaf 2; seed 42; all jobs; no scaling | PASS |
| ExtraTrees | 300 trees; depth 12; minimum leaf 2; seed 42; all jobs; no scaling | PASS |
| HistGradientBoosting | 300 iterations; learning rate 0.05; 31 leaves; L2 0.1; seed 42; no scaling | PASS |
| NLinear | 7-day input/horizon 1; subtract/restore final value; Adam/MSE; lr 0.001; batch 32; max 200; validation 15%; patience 20; seed 42 | PASS |
| DLinear | 7-day input/horizon 1; kernel 3 trend/remainder split; Adam/MSE; lr 0.001; batch 32; max 200; validation 15%; patience 20; seed 42 | PASS |
| PatchTST | 7-day input/horizon 1; patch 3/stride 1; d-model 32; 4 heads; 2 layers; FFN 64; dropout 0.1; flattened head; Adam/MSE; lr 0.001; batch 32; max 200; validation 15%; patience 20; seed 42 | PASS |

## Exact discrepancies

**None.** No file/line/value discrepancy is available to report because every requested check passed.

## No-recomputation statement

This audit used only the supplied authoritative PDF, the frozen Table 4 snapshot, the preserved parameter ledger, and the current manuscript text. It did not run a model, regenerate a metric, replace a reported value, or modify any LaTeX source.
