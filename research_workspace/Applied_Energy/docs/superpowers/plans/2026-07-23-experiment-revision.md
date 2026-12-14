# RMPF-Orion Experiment Revision Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rebuild reproducible baseline and extreme-case evidence, generate three-scenario comparison figures, and restructure the LaTeX experiment chapter around one consistent evaluation protocol.

**Architecture:** A small Python package in `experiment_revision/` reads immutable source artifacts from `D:\PyCharmPojects\Agno_prediction`, normalizes all predictions to a common long format, computes fixed-protocol baselines and extreme subsets, and writes traceable CSV/JSON/figure artifacts under `artifacts/experiment_revision/`. The LaTeX chapter consumes only those generated artifacts and is compiled and visually checked after numerical consistency tests pass.

**Tech Stack:** Python 3.11, pandas 3.0.3, NumPy 2.4.4, scikit-learn 1.9.0, PyTorch, Matplotlib 3.10.9, Python `unittest`, XeLaTeX/latexmk.

## Global Constraints

- Do not modify `D:\PyCharmPojects\Agno_prediction`; treat it as a read-only evidence source.
- Do not fabricate missing metrics, event labels, baseline outputs, significance, or improvements.
- Use the last 20% of valid observations per target as the test set, with at least 120 points.
- Use the existing MAPE convention `mean(abs(pred-true)/(abs(true)+1e-8))*100`.
- Use seed 42 for NumPy, scikit-learn, and PyTorch.
- Select plotted baselines before inspecting the plotted test window: Naive-last, Ridge, and NLinear.
- Define extreme cases from observed load only: test-set absolute day-over-day change at or above the scenario 90th percentile, or load at/below the 5th percentile, or at/above the 95th percentile.
- Store every reported value in a machine-readable artifact before inserting it into LaTeX.
- The workspace is not a Git repository. Do not initialize Git; use `artifacts/experiment_revision/checksums.sha256` as the reproducibility checkpoint.

---

### Task 1: Build and test the evidence-normalization layer

**Files:**
- Create: `experiment_revision/__init__.py`
- Create: `experiment_revision/config.py`
- Create: `experiment_revision/evidence.py`
- Create: `experiment_revision/metrics.py`
- Create: `tests/test_evidence.py`
- Create: `tests/test_metrics.py`

**Interfaces:**
- Produces: `load_target_frame(target: str) -> pandas.DataFrame`
- Produces: `load_orion_predictions(target: str) -> pandas.DataFrame`
- Produces: `load_modality_predictions(target: str, modality: str) -> pandas.DataFrame`
- Produces: `tail_split_mask(frame: pandas.DataFrame, fraction: float = 0.20, min_points: int = 120) -> pandas.Series`
- Produces: `regression_metrics(y_true, y_pred) -> dict[str, float | int]`
- Canonical columns: `date`, `target`, `scenario`, `y_true`, `y_pred`, `is_observed`, `robust_weight`, `model`.

- [ ] **Step 1: Write failing evidence and metric tests**

```python
# tests/test_metrics.py
import unittest
import numpy as np
from experiment_revision.metrics import regression_metrics, tail_split_mask

class MetricsTest(unittest.TestCase):
    def test_metric_formula_matches_existing_predictor(self):
        got = regression_metrics(np.array([10.0, 20.0]), np.array([12.0, 18.0]))
        self.assertEqual(got["N"], 2)
        self.assertAlmostEqual(got["MAE"], 2.0)
        self.assertAlmostEqual(got["RMSE"], 2.0)
        self.assertAlmostEqual(got["MAPE(%)"], 15.0)

    def test_tail_split_uses_last_valid_points(self):
        import pandas as pd
        frame = pd.DataFrame({"valid": [True] * 10})
        mask = tail_split_mask(frame, fraction=0.2, min_points=1)
        self.assertEqual(mask.tolist(), [False] * 8 + [True, True])
```

```python
# tests/test_evidence.py
import unittest
from experiment_revision.evidence import load_orion_predictions

class EvidenceTest(unittest.TestCase):
    def test_orion_schema_and_unique_dates(self):
        frame = load_orion_predictions("y_agri")
        self.assertTrue({"date", "target", "y_true", "y_pred", "model"}.issubset(frame.columns))
        self.assertFalse(frame["date"].duplicated().any())
        self.assertEqual(frame["model"].unique().tolist(), ["RMPF-Orion"])
```

- [ ] **Step 2: Run tests and verify missing-module failures**

Run:

```powershell
C:\Users\A\AppData\Local\Programs\Python\Python311\python.exe -m unittest tests.test_metrics tests.test_evidence -v
```

Expected: `ModuleNotFoundError: No module named 'experiment_revision'`.

- [ ] **Step 3: Implement source configuration and canonical loaders**

Use these immutable Orion sources in `experiment_revision/config.py`:

```python
from pathlib import Path

SOURCE_ROOT = Path(r"D:\PyCharmPojects\Agno_prediction")
ORION_RUNS = {
    "y_agri": SOURCE_ROOT / "teamC_aurora/outputs/prediction/y_agri/pred_20260311_190359/fit_1step.csv",
    "y_resident": SOURCE_ROOT / "teamC_aurora/outputs/prediction/y_resident/pred_20260307_123508/fit_1step.csv",
    "y_proxy_industry": SOURCE_ROOT / "teamC_aurora/outputs/prediction/y_proxy_industry/pred_20260313_025516/fit_1step.csv",
}
MODALITY_ROOT = SOURCE_ROOT / "ABLATION/outputs/aurora_unified_ablation/modality"
TARGET_META = {
    "y_agri": {"scenario": "农业", "suffix": "agri"},
    "y_resident": {"scenario": "居民", "suffix": "resident"},
    "y_proxy_industry": {"scenario": "代理工商业", "suffix": "proxy_industry"},
}
MODALITY_RUNS = {
    "TS": "robust_aurora_ts_{suffix}",
    "TS+Text": "robust_aurora_ts_text_{suffix}",
    "TS+Cloud": "robust_aurora_ts_cloud_{suffix}",
    "TS+Text+Cloud": "robust_aurora_ts_text_cloud_{suffix}",
}
```

Normalize `y_fit_1step` to `y_pred`, parse `date`, coerce numeric columns, preserve `is_observed` and `robust_weight`, and reject duplicate dates or mismatched target truth values.

- [ ] **Step 4: Implement the shared split and metric functions**

```python
def regression_metrics(y_true, y_pred):
    yt = np.asarray(y_true, dtype=float)
    yp = np.asarray(y_pred, dtype=float)
    valid = np.isfinite(yt) & np.isfinite(yp)
    err = yp[valid] - yt[valid]
    return {
        "N": int(valid.sum()),
        "MAE": float(np.mean(np.abs(err))),
        "RMSE": float(np.sqrt(np.mean(err ** 2))),
        "MAPE(%)": float(np.mean(np.abs(err) / (np.abs(yt[valid]) + 1e-8)) * 100.0),
    }
```

`tail_split_mask` must use valid rows in chronological order and choose `max(ceil(N*0.20), 120)` without exceeding `N`.

- [ ] **Step 5: Run Task 1 tests**

Expected: all Task 1 tests pass.

---

### Task 2: Rebuild the fixed-protocol baseline suite

**Files:**
- Create: `experiment_revision/features.py`
- Create: `experiment_revision/baselines.py`
- Create: `tests/test_baselines.py`

**Interfaces:**
- Consumes: canonical observed target frames and the shared tail mask.
- Produces: `run_baselines(target_frame: pandas.DataFrame, target: str) -> pandas.DataFrame`
- Output columns: `date`, `target`, `scenario`, `model`, `y_true`, `y_pred`, `split`.

- [ ] **Step 1: Write failing leakage and schema tests**

```python
import unittest
import numpy as np
import pandas as pd
from experiment_revision.baselines import run_baselines

class BaselineTest(unittest.TestCase):
    def test_expected_methods_and_finite_tail_predictions(self):
        dates = pd.date_range("2020-01-01", periods=800, freq="D")
        frame = pd.DataFrame({"date": dates, "y_true": 100 + np.sin(np.arange(800) / 7), "is_observed": 1})
        out = run_baselines(frame, "y_agri")
        expected = {"Naive-last", "Drift", "Seasonal naive", "Moving average",
                    "Exponential smoothing", "Ridge", "ElasticNet", "Random Forest",
                    "ExtraTrees", "HistGradientBoosting", "NLinear", "DLinear", "PatchTST"}
        self.assertEqual(set(out["model"]), expected)
        self.assertFalse(out.loc[out["split"].eq("test"), "y_pred"].isna().any())
```

- [ ] **Step 2: Run the test and verify the missing implementation failure**

Expected: import failure for `experiment_revision.baselines`.

- [ ] **Step 3: Implement lag/calendar features without look-ahead**

Use lags 1--7, rolling mean/std over the prior 7 and 14 observations, day-of-week sine/cosine, month sine/cosine, and a linear time index. Every rolling feature must call `.shift(1)` before rolling. Fit scalers and estimators on training rows only.

- [ ] **Step 4: Implement statistical and scikit-learn methods with fixed parameters**

Use:

```python
BASELINE_PARAMS = {
    "Naive-last": {"lag": 1},
    "Drift": {"lookback": 7},
    "Seasonal naive": {"season": 7},
    "Moving average": {"window": 7},
    "Exponential smoothing": {"alpha": 0.3},
    "Ridge": {"alpha": 1.0},
    "ElasticNet": {"alpha": 0.001, "l1_ratio": 0.5, "max_iter": 10000, "random_state": 42},
    "Random Forest": {"n_estimators": 300, "max_depth": 12, "min_samples_leaf": 2, "random_state": 42, "n_jobs": -1},
    "ExtraTrees": {"n_estimators": 300, "max_depth": 12, "min_samples_leaf": 2, "random_state": 42, "n_jobs": -1},
    "HistGradientBoosting": {"max_iter": 300, "learning_rate": 0.05, "max_leaf_nodes": 31, "l2_regularization": 0.1, "random_state": 42},
}
```

Wrap Ridge and ElasticNet in a training-only `StandardScaler`. Generate rolling one-step test predictions using only target values available before each prediction date.

- [ ] **Step 5: Implement compact deep references**

Use a shared 7-day input window, horizon 1, batch size 32, Adam learning rate `1e-3`, MSE loss, maximum 200 epochs, early-stopping patience 20, and seed 42. Use a chronological 15% validation tail inside the training period.

Architectures:

- NLinear: subtract the final input value, apply `Linear(7, 1)`, then add the final value.
- DLinear: 3-point moving-average decomposition with separate `Linear(7, 1)` layers for trend and remainder.
- PatchTST compact reference: patch length 3, stride 1, `d_model=32`, 4 heads, 2 encoder layers, feed-forward size 64, dropout 0.1, flattened linear head.

Store the precise architecture label `PatchTST-style compact reference` in the generated method table while retaining `PatchTST` as the table row name.

- [ ] **Step 6: Run Task 2 tests**

Expected: all baseline tests pass on synthetic data; execution may use a reduced 2-epoch test-only override while production uses the fixed parameters above.

---

### Task 3: Implement extreme-case grouping and numerical consistency checks

**Files:**
- Create: `experiment_revision/extreme.py`
- Create: `experiment_revision/validation.py`
- Create: `tests/test_extreme.py`
- Create: `tests/test_validation.py`

**Interfaces:**
- Produces: `label_extremes(frame: pandas.DataFrame) -> pandas.DataFrame`
- Produces: `compare_on_common_dates(frames: list[pandas.DataFrame]) -> pandas.DataFrame`
- Produces: `assert_truth_consistency(frame: pandas.DataFrame) -> None`

- [ ] **Step 1: Write failing tests for scenario-specific thresholds and no error-based selection**

```python
import unittest
import numpy as np
import pandas as pd
from experiment_revision.extreme import label_extremes

class ExtremeTest(unittest.TestCase):
    def test_extreme_flags_depend_only_on_truth(self):
        frame = pd.DataFrame({
            "date": pd.date_range("2024-01-01", periods=100),
            "y_true": np.r_[np.arange(99, dtype=float), 1000.0],
            "y_pred": np.zeros(100),
        })
        a = label_extremes(frame)
        frame["y_pred"] = 999999.0
        b = label_extremes(frame)
        self.assertEqual(a["is_extreme"].tolist(), b["is_extreme"].tolist())
        self.assertTrue(a.loc[a["y_true"].idxmax(), "is_extreme"])
```

- [ ] **Step 2: Implement extreme flags and reason columns**

For each target test set, compute `q05`, `q95`, and the 90th percentile of `abs(y_true.diff()/max(abs(previous_y), 1e-8))`. Emit Boolean columns `extreme_level`, `extreme_change`, `is_extreme` and a semicolon-separated `extreme_reason`. Do not reference `y_pred` when setting flags.

- [ ] **Step 3: Implement common-date and truth-consistency validation**

Require all compared models for a target to have the same `y_true` on common dates within `atol=1e-6`. Raise a descriptive exception for empty intersections, duplicate `(date, model)` keys, or truth mismatches.

- [ ] **Step 4: Run Task 3 tests**

Expected: all tests pass.

---

### Task 4: Run the evidence pipeline and generate traceable artifacts

**Files:**
- Create: `experiment_revision/run_pipeline.py`
- Create: `artifacts/experiment_revision/experiment_config.json`
- Generate: `artifacts/experiment_revision/baseline_predictions.csv`
- Generate: `artifacts/experiment_revision/baseline_metrics.csv`
- Generate: `artifacts/experiment_revision/orion_tail_metrics.csv`
- Generate: `artifacts/experiment_revision/modality_predictions.csv`
- Generate: `artifacts/experiment_revision/modality_metrics_all.csv`
- Generate: `artifacts/experiment_revision/extreme_case_dates.csv`
- Generate: `artifacts/experiment_revision/extreme_case_metrics.csv`
- Generate: `artifacts/experiment_revision/metric_reconciliation.csv`
- Generate: `artifacts/experiment_revision/method_parameters.csv`
- Generate: `artifacts/experiment_revision/checksums.sha256`

**Interfaces:**
- Consumes Tasks 1--3.
- Produces the only numeric sources permitted for the revised LaTeX tables and claims.

- [ ] **Step 1: Implement a deterministic pipeline entry point**

The entry point must set seeds, load all three targets, create one tail mask per target, run all baselines, align Orion and modality predictions on common dates, compute full-test and extreme-subset metrics, and write sorted UTF-8 CSVs plus JSON configuration.

- [ ] **Step 2: Run the complete test suite**

Run:

```powershell
C:\Users\A\AppData\Local\Programs\Python\Python311\python.exe -m unittest discover -s tests -v
```

Expected: all tests pass.

- [ ] **Step 3: Run the production pipeline**

Run:

```powershell
C:\Users\A\AppData\Local\Programs\Python\Python311\python.exe -m experiment_revision.run_pipeline
```

Expected: the ten listed artifact files are created, with no duplicate keys and nonzero sample counts for every target/method comparison.

- [ ] **Step 4: Reconcile regenerated and manuscript metrics**

Parse the current baseline values from `section/experiments.tex` into `metric_reconciliation.csv`. Differences greater than `0.01` after rounding must be explained by protocol or implementation; the revised manuscript must use regenerated values rather than silently retaining inconsistent values.

- [ ] **Step 5: Write reproducibility checksums**

Run:

```powershell
Get-FileHash .\artifacts\experiment_revision\*.csv, .\artifacts\experiment_revision\*.json -Algorithm SHA256 | Sort-Object Path | ForEach-Object { "{0}  {1}" -f $_.Hash.ToLower(), $_.Path } | Set-Content -Encoding UTF8 .\artifacts\experiment_revision\checksums.sha256
```

Expected: one checksum line per CSV/JSON artifact.

---

### Task 5: Generate publication figures and parameter tables

**Files:**
- Create: `experiment_revision/plotting.py`
- Create: `tests/test_plotting.py`
- Generate: `figure/baseline_comparison_by_scenario.png`
- Generate: `figure/baseline_comparison_by_scenario.pdf`
- Generate: `figure/extreme_multimodal_comparison.png`
- Generate: `figure/extreme_multimodal_comparison.pdf`
- Generate: `artifacts/experiment_revision/baseline_comparison_plot_data.csv`
- Generate: `artifacts/experiment_revision/extreme_multimodal_plot_data.csv`

**Interfaces:**
- Consumes Task 4 CSV artifacts only.
- Produces two paper figures and their exact plotting data.

- [ ] **Step 1: Write a failing figure-artifact test**

```python
import unittest
from pathlib import Path
from experiment_revision.plotting import build_all_figures

class PlottingTest(unittest.TestCase):
    def test_expected_figure_files_are_created(self):
        outputs = build_all_figures()
        for path in outputs:
            self.assertTrue(Path(path).exists())
            self.assertGreater(Path(path).stat().st_size, 10_000)
```

- [ ] **Step 2: Implement the three-panel baseline figure**

Use the final 120 common test dates per target. Plot `Observed`, `RMPF-Orion`, `Naive-last`, `Ridge`, and `NLinear` with fixed colors and line styles shared across panels. Use Chinese scenario titles, English legend labels if necessary for font robustness, independent y-axes, panel labels `(a)--(c)`, 360 DPI PNG, and vector PDF.

- [ ] **Step 3: Implement the extreme-case multimodal figure**

Create a grouped chart with three scenario panels and two metric groups per scenario: full test and extreme subset. Plot TS and TS+Text+Cloud as the primary bars; add TS+Text and TS+Cloud as lighter companion markers or bars without crowding. Annotate sample counts and report MAPE in the main panel; keep MAE/RMSE in the accompanying table.

- [ ] **Step 4: Run plotting tests and visually inspect both PNGs**

Expected: both figures exist, labels do not overlap, legends are readable at two-column width, and plotted point counts match the plot-data CSV files.

---

### Task 6: Restructure and rewrite the experiment chapter

**Files:**
- Modify: `section/experiments.tex`
- Modify: `section/methodology_new.tex:439-451`
- Modify if required for cross-reference consistency: `section/conclusion.tex`

**Interfaces:**
- Consumes generated metrics, method parameters, figures, and extreme definitions.
- Produces a single coherent experiment narrative with no unsupported superiority claims.

- [ ] **Step 1: Move evaluation indicators out of the methodology flow**

Remove `\subsubsection{Evaluatiing indicators}` from `section/methodology_new.tex` and place corrected `\subsubsection{评价指标}` content under the main-model experimental settings. Preserve the existing equations and MAPE epsilon convention.

- [ ] **Step 2: Reorder `section/experiments.tex`**

Use this exact top-level order:

```latex
\section{Experiments}
\subsection{数据分析}
\subsection{数据预处理}
\subsection{主模型与实验设置}
\subsection{基线模型与对比结果}
\subsection{消融实验}
\subsection{极端场景下的多模态性能分析}
\subsection{可解释性分析}
```

Retain useful existing descriptive figures, but remove duplicated proxy-industry discussion that interrupts the requested experimental logic.

- [ ] **Step 3: Add the detailed model-parameter table**

The table must include method, input/history, key hyperparameters, training strategy, and implementation note. State that NLinear/DLinear/PatchTST are compact reproducible references and distinguish them from official implementations.

- [ ] **Step 4: Insert the same-axis prediction comparison figure and regenerated result table**

Use `figure/baseline_comparison_by_scenario.pdf`. The caption must say that curves show the last 120 common test dates while metrics use the complete common tail-test interval.

- [ ] **Step 5: Rewrite ablation discussion around full and extreme subsets**

Insert `figure/extreme_multimodal_comparison.pdf` and the generated extreme-case table. Claim an extreme-case advantage only for target/metric pairs with an actual error reduction. Describe non-improvements as evidence limits or modality-data alignment limitations.

- [ ] **Step 6: Update conclusion language if needed**

Replace unconditional phrases such as “均优于” or “显著提升” when regenerated results do not support them. Keep the paper's method scope unchanged.

- [ ] **Step 7: Run static consistency checks**

Run:

```powershell
rg -n "Evaluatiing|TBD|TODO|显著提升|稳定优于|均优于|baseline_comparison_by_scenario|extreme_multimodal_comparison" .\section .\maintext.tex
```

Expected: no misspelled heading or placeholders; every strong claim is supported by the generated CSVs; both new figure filenames appear exactly once.

---

### Task 7: Compile, render, and verify the paper

**Files:**
- Regenerate: `maintext.pdf`
- Regenerate: LaTeX auxiliary files
- Create: `artifacts/experiment_revision/verification_report.md`

**Interfaces:**
- Consumes the revised LaTeX and generated figures.
- Produces the final compiled PDF and verification record.

- [ ] **Step 1: Compile with XeLaTeX through latexmk**

Run:

```powershell
latexmk -xelatex -interaction=nonstopmode -halt-on-error maintext.tex
```

Expected: exit code 0 and an updated `maintext.pdf`.

- [ ] **Step 2: Check unresolved references and serious layout warnings**

Run:

```powershell
rg -n "undefined references|Citation.*undefined|Reference.*undefined|LaTeX Error|Overfull \\hbox" .\maintext.log
```

Expected: no undefined citation/reference, LaTeX error, or materially overfull experiment table/figure.

- [ ] **Step 3: Render experiment pages to PNG and inspect them**

Use `pdftoppm -png -r 160 maintext.pdf artifacts/experiment_revision/render/page`, locate the pages containing the new captions, and inspect them for cropped axes, unreadable legends, float-only blank pages, and table overflow.

- [ ] **Step 4: Cross-check every manuscript number against artifacts**

Write `verification_report.md` with artifact paths, row counts, the three target test sizes, extreme-case sizes, figure filenames, compilation command, compilation status, and any justified discrepancy from the original manuscript.

- [ ] **Step 5: Refresh checksums after all generated numeric files are final**

Re-run the Task 4 checksum command. Do not checksum `maintext.pdf` or figures because compilation metadata and rendering may change without changing numeric evidence.

