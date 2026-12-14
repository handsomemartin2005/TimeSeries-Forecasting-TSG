# Authoritative Experiment Results Restore Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restore the manuscript's `maintext(1).pdf` SOTA results without changing any data and expand the comparison section into one short paragraph per baseline.

**Architecture:** Treat the supplied PDF and immutable historical CSV as read-only truth. Restore manuscript text and tables from those sources, use preserved implementation artifacts only for baseline parameter descriptions, then compile and audit both numerical content and rendered layout.

**Tech Stack:** LaTeX, XeLaTeX/latexmk, Python PDF extraction, Poppler rendering, CSV validation.

## Global Constraints

- `C:\Users\A\Downloads\maintext(1).pdf` is the authoritative result version.
- Do not change or recompute any reported data.
- Do not include the three-scenario MAE/MAPE grouped bar chart.
- Preserve the original figures from the authoritative version.
- Give each of the 13 baseline models one concise paragraph with verified parameter settings.
- Do not invent unverified hyperparameters.
- Preserve each PDF table's own evaluation scope and values; do not force the Table 4 comparison values into Table 1, the appendix, or other result scopes.

---

### Task 1: Restore authoritative manuscript results and baseline descriptions

**Files:**
- Modify: `section/experiments.tex`
- Modify only if needed for numerical consistency: `section/abstract.tex`, `section/introduction.tex`, `section/conclusion.tex`, `section/appendix.tex`, `maintext.tex`
- Reference: `artifacts/experiment_revision/historical_baseline_snapshot.csv`
- Reference: `artifacts/experiment_revision/method_parameters.csv`

**Interfaces:**
- Consumes: authoritative PDF text/tables and preserved machine-readable snapshots.
- Produces: compilable LaTeX whose result values match the PDF and whose comparison section contains 13 individual baseline paragraphs.

- [ ] **Step 1: Record current numerical and figure references**

Run:

```powershell
rg -n "baseline_compare|baseline_comparison_by_scenario|MAE|MAPE|RMSE" section maintext.tex
```

Expected: identifies all manuscript locations that may contain rewritten diagnostic values or the cancelled bar chart.

- [ ] **Step 2: Verify the preserved baseline parameters**

Run:

```powershell
Get-Content artifacts/experiment_revision/method_parameters.csv
Get-Content artifacts/experiment_revision/experiment_config.json
```

Expected: parameter evidence for each baseline; any missing value is omitted rather than inferred.

- [ ] **Step 3: Restore the authoritative content**

Edit the listed LaTeX files so all numerical claims match `maintext(1).pdf`; remove the cancelled grouped-bar figure block and its textual references; retain the original version's figures. Replace the grouped model-description table with 13 short paragraphs, one per baseline.

- [ ] **Step 4: Run static scope checks**

Run:

```powershell
rg -n "baseline_comparison_by_scenario|旧输出诊断|训练.?评价重叠|39\.75|140\.43|57\.72" section maintext.tex
```

Expected: no matches for content introduced by the rejected rewrite.

Run:

```powershell
rg -n "Naive-last|Drift|Seasonal naive|Moving average|Exponential smoothing|Ridge|ElasticNet|Random Forest|ExtraTrees|HistGradientBoosting|NLinear|DLinear|PatchTST" section/experiments.tex
```

Expected: all 13 baselines occur in individual prose descriptions and in the preserved results table.

### Task 2: Independently audit numerical fidelity

**Files:**
- Inspect: `section/experiments.tex`
- Inspect: `section/abstract.tex`, `section/introduction.tex`, `section/conclusion.tex`, `section/appendix.tex`, `maintext.tex`
- Reference: `C:\Users\A\Downloads\maintext(1).pdf`
- Reference: `artifacts/experiment_revision/historical_baseline_snapshot.csv`
- Create: `artifacts/experiment_revision/authoritative_restore_audit.md`

**Interfaces:**
- Consumes: restored LaTeX from Task 1.
- Produces: an audit ledger listing every checked table/result and either `PASS` or an exact discrepancy.

- [ ] **Step 1: Check Table 4 programmatically**

Parse the LaTeX comparison table and compare all 84 cells (14 methods × 3 scenarios × 2 metrics) with the historical snapshot after two-decimal formatting.

- [ ] **Step 2: Check remaining authoritative tables and cross-section claims**

Compare overall results, correction-head ablation, TCRG ablation, multimodal ablation, and extreme-scenario values with the supplied PDF. Check the abstract and conclusion for contradictory replacement values.

- [ ] **Step 3: Write the audit ledger**

Record source, item count, and PASS/FAIL status in `authoritative_restore_audit.md`. A FAIL must include the file, line, observed value, and expected value.

### Task 3: Compile and visually verify the restored paper

**Files:**
- Compile: `maintext.tex`
- Inspect: generated `maintext.pdf`
- Create: `artifacts/experiment_revision/authoritative_restore_compile_review.md`

**Interfaces:**
- Consumes: numerically approved manuscript from Task 2.
- Produces: compiled PDF and a layout review ledger.

- [ ] **Step 1: Compile from a clean auxiliary state**

Run the repository's established XeLaTeX/latexmk command and require a zero exit code.

- [ ] **Step 2: Check the compilation log**

Search for undefined references, missing files, fatal errors, and material overfull boxes in the affected pages.

- [ ] **Step 3: Extract and verify compiled text**

Confirm that the compiled comparison table contains the authoritative SOTA values and that the cancelled grouped-bar caption/file name is absent.

- [ ] **Step 4: Render and inspect affected pages**

Render the comparison and ablation pages. Verify paragraph readability, table fit, preserved figure placement, and no clipping or overlap. Record PASS/FAIL and page numbers in `authoritative_restore_compile_review.md`.
