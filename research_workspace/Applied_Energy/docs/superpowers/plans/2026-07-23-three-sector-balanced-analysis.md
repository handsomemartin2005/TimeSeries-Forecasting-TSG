# Three-Sector Balanced Analysis Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the proxy-industry-only detailed analysis with equally detailed agriculture, resident, and proxy-industry analysis supported by three publication-quality triptych figures, while preserving every authoritative result and the current SOTA ranking.

**Architecture:** Build one deterministic plotting module over the existing frozen correlation, one-step prediction, and future-forecast artifacts. Integrate its three triptychs into a dimension-oriented LaTeX narrative, then independently audit SOTA values, data lineage, font embedding, compilation, and rendered layout.

**Tech Stack:** Python 3.11, pandas, NumPy, Matplotlib, PyArrow, LaTeX/XeLaTeX, Poppler (`pdffonts`, `pdftoppm`), pypdf.

## Global Constraints

- `C:\Users\A\Downloads\maintext(1).pdf` remains the authoritative source for manuscript result values.
- Do not retrain a model or replace any reported result.
- Preserve the comparison table's 84 numeric cells exactly as recorded in `C:\Users\A\Desktop\Applied_Energy\artifacts\experiment_revision\historical_baseline_snapshot.csv`.
- Preserve RMPF-Orion's SOTA row exactly: agriculture `12.06/6.30`, resident `46.71/4.00`, proxy industry `37.11/4.11` (MAE/MAPE), with all six cells bold and strictly minimal within their columns.
- Do not restore or reference the cancelled three-scenario MAE/MAPE grouped bar chart.
- Detailed visualization scope is exactly: sector/weather characteristics, recent local fit, and seven-day forecast; each figure must include all three sectors.
- SHAP remains an agriculture-only interpretability case.
- Latin text, numbers, axes, ticks, and legends in the three new triptychs use Times New Roman; Chinese glyphs use an embedded Chinese fallback font.
- Use agriculture green `#59A14F`, resident blue `#4E79A7`, proxy-industry red `#E15759`, and observed-value gray `#3D3D3D` consistently.
- Export vector PDF and PNG at 360 DPI; use white backgrounds, light-gray grids, and low-saturation uncertainty bands.
- The project has no usable Git history; do not commit. Record changed files, checksums, commands, and results in task reports instead.

---

### Task 1: Deterministic three-sector publication figures

**Files:**
- Create: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER\plot_three_sector_analysis.py`
- Create: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER\test_three_sector_analysis.py`
- Create by script: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER\figs\three_sector_analysis\paper_fig_sector_weather_correlation.pdf`
- Create by script: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER\figs\three_sector_analysis\paper_fig_sector_weather_correlation.png`
- Create by script: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER\figs\three_sector_analysis\paper_fig_recent_fit_by_scenario.pdf`
- Create by script: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER\figs\three_sector_analysis\paper_fig_recent_fit_by_scenario.png`
- Create by script: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER\figs\three_sector_analysis\paper_fig_future_forecast_by_scenario.pdf`
- Create by script: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER\figs\three_sector_analysis\paper_fig_future_forecast_by_scenario.png`
- Create by script: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER\figs\three_sector_analysis\three_sector_analysis_manifest.csv`
- Generate/copy: `C:\Users\A\Desktop\Applied_Energy\figure\paper_fig_sector_weather_correlation.pdf`
- Generate/copy: `C:\Users\A\Desktop\Applied_Energy\figure\paper_fig_sector_weather_correlation.png`
- Generate/copy: `C:\Users\A\Desktop\Applied_Energy\figure\paper_fig_recent_fit_by_scenario.pdf`
- Generate/copy: `C:\Users\A\Desktop\Applied_Energy\figure\paper_fig_recent_fit_by_scenario.png`
- Generate/copy: `C:\Users\A\Desktop\Applied_Energy\figure\paper_fig_future_forecast_by_scenario.pdf`
- Generate/copy: `C:\Users\A\Desktop\Applied_Energy\figure\paper_fig_future_forecast_by_scenario.png`

**Interfaces:**
- Consumes correlation matrix `teamB\outputs\run_teamB_jiaozuo_20260228_184032\reports\corr_primary.csv`.
- Consumes frozen run folders and their `fit_1step.csv`, `forecast_future.csv`, and `metrics.json` files: agriculture `pred_20260311_190359`, resident `pred_20260307_123508`, proxy industry `pred_20260313_025516`.
- Produces `RUNS`, `load_correlation_rows()`, `load_recent_fit()`, `load_future_forecast()`, `plot_weather_correlation()`, `plot_recent_fit()`, `plot_future_forecast()`, and `write_manifest()` for deterministic generation and audit.

- [ ] **Step 1: Write the failing contract tests**

Create `test_three_sector_analysis.py` with these concrete checks:

```python
import importlib
import unittest


class ThreeSectorFigureContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = importlib.import_module("plot_three_sector_analysis")

    def test_sector_order_and_palette(self):
        self.assertEqual([r["key"] for r in self.mod.RUNS],
                         ["y_agri", "y_resident", "y_proxy_industry"])
        self.assertEqual([r["color"] for r in self.mod.RUNS],
                         ["#59A14F", "#4E79A7", "#E15759"])

    def test_correlation_rows_are_weather_only_and_equal_length(self):
        frames = self.mod.load_correlation_rows(top_k=8)
        self.assertEqual(set(frames), {"y_agri", "y_resident", "y_proxy_industry"})
        self.assertTrue(all(len(frame) == 8 for frame in frames.values()))
        self.assertTrue(all(not feature.startswith("y_")
                            for frame in frames.values() for feature in frame["feature"]))

    def test_recent_fit_uses_exactly_120_valid_rows(self):
        for run in self.mod.RUNS:
            frame = self.mod.load_recent_fit(run, n=120)
            self.assertEqual(len(frame), 120)
            self.assertTrue(frame[["date", "y_true", "y_fit_1step"]].notna().all().all())

    def test_future_forecast_has_seven_rows_per_sector(self):
        for run in self.mod.RUNS:
            _, future = self.mod.load_future_forecast(run)
            self.assertEqual(len(future), 7)
            self.assertTrue((future["pred_p10"] <= future["pred_point"]).all())
            self.assertTrue((future["pred_point"] <= future["pred_p90"]).all())

    def test_style_requires_times_new_roman(self):
        style = self.mod.style_contract()
        self.assertEqual(style["latin_font"], "Times New Roman")
        self.assertEqual(style["dpi"], 360)


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 2: Run the contract tests and confirm the module is missing**

Run:

```powershell
& 'C:\Users\A\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -m unittest test_three_sector_analysis.py -v
```

Working directory: `D:\PyCharmPojects\Agno_prediction\FOR_PAPER`.

Expected: FAIL with `ModuleNotFoundError: No module named 'plot_three_sector_analysis'`.

- [ ] **Step 3: Implement the plotting module**

Create `plot_three_sector_analysis.py` by reusing the frozen paths and data-cleaning behavior from `plot_forecasting_performance_paper_ready.py`. The implementation must:

- expose the interfaces named above;
- read the three target rows from `corr_primary.csv`, remove all `y_` columns, and take the top eight weather variables by absolute Pearson coefficient independently per target;
- return the final 120 rows satisfying finite date/true/prediction, `is_observed == 1`, and `robust_weight >= 0.6`;
- read seven forecast rows and enforce `p10 <= point <= p90`;
- set `font.family` to `['Times New Roman', 'Microsoft YaHei']`, `mathtext.fontset='stix'`, `pdf.fonttype=42`, `ps.fonttype=42`, and `axes.unicode_minus=False`;
- render each plot as a vertical 3-by-1 triptych of approximately `8.2 x 6.6` inches;
- show sector-colored bars with a zero line and numeric coefficient labels for correlations; coefficient sign is encoded by bar direction so the global agriculture/resident/proxy palette remains consistent;
- show observed gray and sector-colored prediction curves for recent fit without newly calculated metric annotations;
- show 21 historical days plus seven forecast days and P10--P90 bands for short-term forecasts;
- save PDF and 360-DPI PNG outputs;
- write a manifest with `figure`, `target`, `source_path`, `row_count`, `date_start`, `date_end`, and SHA-256 fields.

- [ ] **Step 4: Run the unit tests**

Run the Step 2 command again.

Expected: 5 tests PASS.

- [ ] **Step 5: Generate figures and manifest**

Run:

```powershell
& 'C:\Users\A\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' plot_three_sector_analysis.py
```

Expected: six image files and `three_sector_analysis_manifest.csv`; each figure contains three axes in agriculture/resident/proxy order.

- [ ] **Step 6: Publish the generated figures to the manuscript workspace**

Copy the six generated PDF/PNG files from `FOR_PAPER\figs\three_sector_analysis` to `C:\Users\A\Desktop\Applied_Energy\figure`, preserving file names. Do not modify or remove unrelated figure files.

- [ ] **Step 7: Verify file format, font embedding, and raster resolution**

Run `pdffonts.exe` on all three PDFs and require `emb=yes` for every listed font. Require a Times New Roman font name (`TimesNewRomanPSMT` or its embedded subset name) and an embedded Chinese fallback. Use Pillow to require both PNG dimensions to imply at least 300 DPI at the configured figure size.

- [ ] **Step 8: Visually inspect all three PNGs**

Inspect at original resolution. Reject clipped labels, overlapping annotations, inconsistent palettes, unreadable legends, excessive whitespace, or a subplot without data.

### Task 2: Symmetric manuscript analysis and figure integration

**Files:**
- Modify: `C:\Users\A\Desktop\Applied_Energy\section\experiments.tex`
- Modify: `C:\Users\A\Desktop\Applied_Energy\section\appendix.tex`

**Interfaces:**
- Consumes the three Task 1 figure stems and their manifest.
- Produces LaTeX labels `fig:sector_weather_correlation`, `fig:recent_fit_by_scenario`, and `fig:future_forecast_by_scenario`, plus a three-sector summary table `tab:sector_characteristics`.

- [ ] **Step 1: Record immutable comparison and ablation blocks**

Compute SHA-256 over the exact LaTeX blocks labeled `tab:baseline_compare`, `tab:error_correction_ablation`, `tab:tcrg_ablation`, and `tab:ablation_modality_unified`. Save the hashes in the Task 2 report before editing.

- [ ] **Step 2: Replace the proxy-focused transition and heading**

Remove the sentence selecting proxy industry as the focus, the heading `重点场景分析：代理工商业负荷预测`, and the statement that agriculture/resident analysis is relegated to the appendix. Introduce a balanced transition stating that all three sectors are analyzed under the same three dimensions.

- [ ] **Step 3: Expand the sector-characteristics table**

Replace `tab:proxy_metrics` with `tab:sector_characteristics`. Use three rows in agriculture/resident/proxy order and three content columns: main seasonal/business pattern, strongest positive weather correlations, strongest negative weather correlations. Populate coefficients directly from the Task 1 correlation frames; do not infer coefficients from plotted bar lengths.

- [ ] **Step 4: Write the three-sector characteristics analysis**

Create a `\subsubsection{三行业特征与气象响应}` containing one agriculture paragraph, one resident paragraph, and one proxy-industry paragraph. Each paragraph must identify the plotted positive/negative relationships and explicitly avoid causal language. Insert `paper_fig_sector_weather_correlation.pdf` with label `fig:sector_weather_correlation`.

- [ ] **Step 5: Write the three-sector local-fit analysis**

Create a `\subsubsection{三行业局部误差诊断}` with three corresponding paragraphs. Discuss agriculture peaks/turning points, resident peak decline/absolute scale, and proxy operational disturbance/local lag. Insert `paper_fig_recent_fit_by_scenario.pdf` with label `fig:recent_fit_by_scenario`. Do not add new MAE/RMSE/MAPE values.

- [ ] **Step 6: Write the three-sector short-term forecast analysis**

Create a `\subsubsection{三行业短期预测应用}` with one paragraph per sector. Discuss point forecasts and interval width without claiming accuracy or coverage in the absence of future truth. Insert `paper_fig_future_forecast_by_scenario.pdf` with label `fig:future_forecast_by_scenario`. Remove the proxy-only backtest figure and its `3.47%`, `1.64%`, and `80%` case claims.

- [ ] **Step 7: Reconcile the appendix**

Retain verified agriculture/resident appendix tables only as compact supplementary summaries. Remove wording that presents the appendix as compensation for missing main-text analysis. Preserve all appendix numbers from the authoritative PDF.

- [ ] **Step 8: Run static scope checks**

Run:

```powershell
rg -n "重点场景|置于附录|proxy_corr|proxy_recent_fit|proxy_future_forecast|3\.47|1\.64|80\\%" section\experiments.tex section\appendix.tex
```

Expected: zero matches.

Run checks that each new subsection contains all three strings `农业`, `居民`, and `代理工商业`, and that all three new figure labels occur exactly once as definitions and at least once as references.

- [ ] **Step 9: Verify immutable blocks remain byte-identical**

Recompute the four Step 1 hashes.

Expected: all four hashes unchanged.

### Task 3: Independent SOTA, data-lineage, and scope audit

**Files:**
- Inspect: `C:\Users\A\Desktop\Applied_Energy\section\experiments.tex`
- Inspect: `C:\Users\A\Desktop\Applied_Energy\section\appendix.tex`
- Inspect: Task 1 script, manifest, and six workspace figure files
- Create: `C:\Users\A\Desktop\Applied_Energy\artifacts\experiment_revision\three_sector_balanced_analysis_audit.md`

**Interfaces:**
- Consumes the Task 1 manifest, Task 2 manuscript, authoritative PDF, and frozen baseline snapshot.
- Produces a PASS/FAIL ledger with exact item counts and discrepancies.

- [ ] **Step 1: Audit all 84 comparison cells**

Parse the `tab:baseline_compare` rows and compare all 14 methods x 3 sectors x 2 metrics against `historical_baseline_snapshot.csv` after two-decimal normalization.

Expected: 84/84 exact matches.

- [ ] **Step 2: Audit SOTA status**

For each of the six columns, compute the minimum among all 14 table rows and require the RMPF-Orion value to equal that minimum. Check that all six RMPF-Orion cells are wrapped in `\textbf{}`.

Expected: 6/6 minima and 6/6 bold cells.

- [ ] **Step 3: Audit figure lineage and sector coverage**

Verify three manifest rows per figure, source existence, row counts (correlation 8 per sector, recent fit 120 per sector, future forecast 7 per sector), date order, and recorded SHA-256 values. Verify each manuscript PDF/PNG hash equals its published source hash.

- [ ] **Step 4: Audit font and visual contracts**

Run Poppler font inspection on the three PDFs and verify embedded Times New Roman plus embedded Chinese fallback. Verify 360-DPI PNG output, consistent palette hex values in the plotting script, three visible panels per figure, and legible labels at manuscript width.

- [ ] **Step 5: Audit narrative symmetry and exclusions**

Count substantive paragraphs per sector across the three analysis subsections and verify one paragraph per sector per dimension. Check the 80% minimum-length rule, the agriculture-only SHAP scope, zero proxy-focus wording, zero cancelled-bar reference, and zero new local/short-term performance claims.

- [ ] **Step 6: Write the audit report**

Record every check above with source paths, counts, PASS/FAIL, and exact discrepancies. Do not modify manuscript or figures during the audit.

### Task 4: Fresh compile and rendered-page review

**Files:**
- Compile: `C:\Users\A\Desktop\Applied_Energy\maintext.tex`
- Inspect: `C:\Users\A\Desktop\Applied_Energy\maintext.pdf`
- Create: `C:\Users\A\Desktop\Applied_Energy\artifacts\experiment_revision\three_sector_balanced_compile_review.md`

**Interfaces:**
- Consumes the audited manuscript and three triptychs.
- Produces the final PDF plus a page-level layout report.

- [ ] **Step 1: Perform a fresh XeLaTeX build**

Run:

```powershell
& 'D:\texlive\2026\bin\windows\latexmk.exe' -C
& 'D:\texlive\2026\bin\windows\latexmk.exe' -xelatex -interaction=nonstopmode -halt-on-error maintext.tex
```

Expected: exit code 0.

- [ ] **Step 2: Inspect the log**

Require zero LaTeX errors, undefined citations/references, missing files, fatal errors, and material Overfull boxes. Report Underfull counts separately.

- [ ] **Step 3: Inspect compiled text and numbering**

Use pypdf to confirm the six RMPF-Orion SOTA values, all three new captions, and agriculture/resident/proxy discussion in each dimension. Confirm the proxy-only labels, rejected diagnostic values, and cancelled grouped-bar caption are absent. Confirm table and figure numbering is consecutive and every reference resolves.

- [ ] **Step 4: Render affected pages at 160 DPI**

Render every page containing the three new triptychs, the SOTA comparison table, SHAP scope statement, and appendix transition. Visually reject clipping, overlap, unreadable text, inconsistent font appearance, float separation from its discussion, or a figure wider than the text block.

- [ ] **Step 5: Write the compile review**

Record build command, exit code, PDF pages/bytes, log counts, inspected page numbers, font status, figure status, and PASS/FAIL. A FAIL must identify the precise file/page and required correction.
