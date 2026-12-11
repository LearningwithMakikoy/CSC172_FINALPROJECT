# Air Quality Patterns Among Urban Settlements: EDA and K-Means Clustering

**Researcher:** Marcus Miguel L. Cuaton  
**Institution:** Mindanao State University – Iligan Institute of Technology  
**Framework:** CRISP-DM  
**Course identifier:** Repository uses CSC 172; the original assignment and paper template use CSC 133. Confirm with the instructor before submission.

## Overview
This observational study describes annual PM2.5, PM10 and NO₂ concentrations in the supplied WHO Ambient Air Quality Database, June 2026 (Version 8.0). Exploratory analyses use city-year records; clustering uses the latest complete annual profile for each country-city identifier. The selected descriptive K-Means solution uses K=2; K=3 is supplementary. The profiles are not official WHO health-risk classifications, global rankings or causal estimates.

## Status
All six CRISP-DM phases are implemented and 64 code cells executed without errors in a fresh audit kernel. Both saved-model and portable-JSON replay reproduced all 2,922 ranked labels. The source workbook hash matches the submitted Phase 5 summary; the matrix hash differs, although the Phase 5 numerical tables match within tolerance (rtol=1e-9, atol=1e-10). The exact local matrix was not supplied, so bitwise cross-environment identity is not established. See [progress.md](progress.md) and `outputs/phase6/phase6_summary.json` for technical validation and outstanding limitations. Local Phase 6 execution, repository commit, final manuscript review, and individual source-level anomaly verification remain outstanding until confirmed.

## Key results
- Original workbook: 55,214 records × 21 attributes; measurement years 2010–2025.
- Cleaned analytical sample: 55,011 city-year records, 8,011 settlements, 126 countries.
- Model input: 2,922 complete settlement profiles × 3 features, log1p then StandardScaler.
- Final K=2: 1,844 and 1,078 settlements; silhouette 0.4610, mean initialization ARI 0.999862, mean omitted-sample ARI 0.991800.
- K=2 had the highest silhouette among K=2,3,4 in all 12 sensitivity configurations.

| Profile | n | PM2.5 median | PM10 median | NO₂ median |
|---|---:|---:|---:|---:|
| Relatively lower concentrations | 1,844 | 8.981 | 16.368 | 11.940 |
| Relatively elevated concentrations | 1,078 | 27.000 | 52.105 | 23.507 |

Units: µg/m³. Even the relatively lower profile has median concentrations above all three WHO 2021 annual guidelines.

## Repository structure
```text
CSC172_Air_Quality_CRISP_DM.ipynb
README.md
progress.md
requirements.txt
data/
  who-ambient-air-quality-database-version-2026-v8.xlsx  # local only
outputs/
  phase3/  # generated preparation evidence
  phase4/  # generated candidate-model evidence
  phase5/  # generated evaluation evidence
  phase6/
    data/       # cleaned records, selected profiles, assignments and standardized matrix
    model/      # fitted joblib pipeline and portable JSON parameters
    tables/     # descriptive statistics, comparisons and cluster summaries
    figures/    # PNG (300 DPI) and SVG
    audit/      # source review register, cleaning log and earlier checkpoint summaries
    validate_package.py
    manifest.json
    phase6_summary.json
```
The downloadable Phase 6 bundle contains the final notebook and Phase 6 outputs; earlier phase directories are regenerated when the notebook runs.

## Reproduce in VS Code (Windows / Git Bash)
Use Python 3.13; audit Python and core library versions are recorded in `outputs/phase6/phase6_summary.json`. Reuse the existing virtual environment if already set up. For a clean setup:

```bash
py -3.13 -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

1. Open the repository root in VS Code with the Python and Jupyter extensions installed.
2. Place the original WHO workbook at `data/who-ambient-air-quality-database-version-2026-v8.xlsx`.
3. Open `CSC172_Air_Quality_CRISP_DM.ipynb` and select the `.venv` kernel.
4. Restart the kernel and Run All. Do not bypass failing assertions or execute cells out of order.
5. Confirm `[PASS] Phase 6 technical checkpoint — all six CRISP-DM phases implemented.`
6. Verify the final exports independently, from the repository root:

```bash
python outputs/phase6/validate_package.py
python outputs/phase6/validate_package.py --trusted-model
```

The first command uses only CSV and JSON for centroid assignment replay. The second also deserializes the supplied joblib object; use it only for trusted files and matching package versions. The manifest detects accidental changes to listed files; it does not authenticate their author. The manifest and validation summary are excluded from their own manifest. Re-execution may produce different figure bytes or tiny floating-point differences across environments; compare key results and investigate material discrepancies.

For Google Colab, keep the same file name and place the source in the notebook's `data/` directory; the loading cell can prompt for upload. Colab versions may differ; document changes. The pinned environment is the independently tested environment, not a guarantee on every platform.

## Dataset provenance
- [WHO database overview](https://www.who.int/data/gho/data/themes/air-pollution/who-air-quality-database)
- [WHO Global Air Quality Guidelines (2021)](https://www.who.int/publications/i/item/9789240034228)
- Release: June 2026, V8.0. Recorded download date: November 12, 2026.
- Worksheet: `GlobalCity_Db_V8.0_2026-06-28`.
- Workbook SHA-256: `d4f128df1b4649bc7fe9e03ee32cabb00abc24725de9a1c22398966035e38bbe`.

Raw workbook is not included in the bundle and should remain excluded from Git. Check the source terms and instructor requirements before publicly redistributing derived datasets or course materials. The observed workbook year range differs from the website summary identified earlier; report the workbook characteristics explicitly.

## Saved model and update procedure
The saved joblib object contains the fitted log1p transformation, StandardScaler and K-Means estimator, with the ordered feature names and raw-to-ranked label map. It accepts **already screened complete annual pollutant measurements** (µg/m³), not raw WHO worksheets. Model labels 1 and 2 are relative concentration profiles. Portable configuration records scaler means and scales, centers and feature order; the standalone validator reproduces assignments by nearest centroid. This does not provide a validated predictor for new populations.

For a new WHO release, archive the original baseline; verify schema, units, source hash, missingness and anomalies; rerun preparation, clustering and sensitivity; review final K and cluster mappings; issue a separate versioned set of results. Do not bypass the original workbook identity checks or automatically reuse this model on a different release.

## Limitations and appropriate use
The 36.5% complete-case inclusion rate, geographically uneven monitoring, varying years/station types and coverage, and uncertain screening assumptions constrain interpretation. Individual flagged values are unverified. Feature reduction and strict coverage materially change partitions. The moderate silhouette indicates imperfect separation; internal ARI does not establish external validity. Use outputs for exploratory comparative research, not health-risk classification, country ranking, causal attribution or regulatory compliance.

## Manuscript
The research paper is a separate deliverable. Finalize literature and numbered citations, verify instructor page limit and course code, adapt figures to the prescribed typography, write the abstract and conclusion from final evidence, and confirm any required AI-assistance disclosure. The notebook records the original scaffold assistance and subsequent ChatGPT-assisted implementation; the researcher must review the results and comply with course policies.
