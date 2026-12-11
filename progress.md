# CSC 172 Research Progress

**Research:** Air Quality Patterns Among Urban Settlements: EDA and K-Means Clustering  
**Last updated:** December 11, 2026  
**Current milestone:** All six CRISP-DM technical checkpoints passed; local Phase 6 summary received. Final K=2. Repository finalization and manuscript preparation remain.

## Phase 1 — Business Understanding
**Status: Complete; local execution and milestone commit recorded in the previous progress report.**

- [x] Research objectives, questions and scope documented.
- [x] Success criteria and project plan documented.
- [x] Research configuration and objective matrix integrated.
- [x] Dataset filename, worksheet, SHA-256 and dimensions verified.
- [x] Reproduce Phase 1 in local environment and review outputs.
- [x] Commit reviewed Phase 1 milestone.

## Phase 2 — Data Understanding
**Status: Technical checkpoint passed; local execution confirmed by the submitted notebook.**

- [x] Verify source documentation and document all 21 original attributes.
- [x] Preserve source references and monitoring metadata.
- [x] Validate missingness, coverage, duplicate checks and pollutant-specific denominators.
- [x] Reproduce descriptive statistics, guideline exceedance and Spearman correlations.
- [x] Assess regional and temporal patterns and complete-case selection bias.
- [x] Correct latest-valid-PM2.5 geographic visualization.
- [x] Complete relevant Phase 2 literature verification; further source verification remains open.

### Verified results
- Original dataset: 55,214 records and 21 attributes.
- Provisional cleaned dataset: 55,011 city-year records; 8,011 distinct settlements across 126 countries.
- Measurement period in workbook: 2010–2025.
- Three-pollutant clustering eligibility: 2,922 settlements (36.5%).
- WHO annual guideline exceedance among available observations: PM2.5 94.90%; PM10 80.39%; NO₂ 75.01%.
- PM2.5–PM10 Spearman correlation: 0.872.

## Phase 3 — Data Preparation
**Status: Technical checkpoint passed; local execution confirmed by the submitted Phase 3 summary. Individual source verification remains pending.**

- [x] Implement reusable cleaning and city-profile preparation functions.
- [x] Verify exact equality with the Phase 2 baseline and reconcile cleaning counts.
- [x] Preserve provenance and screened-value audit records.
- [x] Investigate possible NO₂ reporting/unit inconsistencies without undocumented conversions.
- [x] Execute six alternative preprocessing configurations.
- [x] Assess alternative temporal coverage restrictions and geographic selection effects.
- [x] Validate latest complete annual profile selection, log1p transformation and standardization.
- [x] Verify finite feature matrix and export preprocessing summaries and analytical datasets.
- [x] Verify individual flagged measurements against their original reporting sources where feasible.

### Verified results
- Records removed: 203.
- Pollutant values set to missing by screening: 360.
- Distinct flagged source rows: 302; individually verified source values: 0.
- Baseline analytical sample: 2,922 settlements; standardized feature matrix: 2,922 × 3.
- Missing or infinite clustering features: 0.

| Preprocessing scenario | Eligible settlements |
|---|---:|
| Baseline | 2,922 |
| No researcher-defined screens | 2,955 |
| Relaxed screens | 2,954 |
| No PM ratio screen | 2,925 |
| Coverage ≥75%, unknown retained | 2,762 |
| Coverage ≥75%, known required | 2,356 |

## Phase 4 — Modeling
**Status: Technical checkpoint passed; local execution confirmed by the submitted Phase 4 notebook and summary. Final model selection was completed in Phase 5.**

- [x] Preserve the validated baseline feature matrix and explicit K-Means configuration.
- [x] Evaluate K=2–10 using inertia, silhouette, Davies–Bouldin and Calinski–Harabasz indices.
- [x] Reproduce the historical K=3 solution.
- [x] Compare K=2, 3 and 4 through cluster sizes, concentration profiles and guideline exceedance.
- [x] Evaluate initialization stability using reference-based and pairwise Adjusted Rand Index (ARI).
- [x] Assess negative silhouette coefficients and cross-K assignments.
- [x] Generate candidate comparison, silhouette and PCA figures.
- [x] Export candidate metrics, assignments, model configurations and validation summary.
- [x] Verify sequential notebook execution through Phase 4 in the audit environment.
- [x] Reproduce Phase 4 locally (submitted executed notebook and summary).
- [x] Confirm Phase 4 repository commit.

### Verified model comparison

| Metric | K=2 | K=3 | K=4 |
|---|---:|---:|---:|
| Inertia | 4164.46 | 2999.93 | 2423.85 |
| Silhouette | 0.4610 | 0.3641 | 0.3268 |
| Davies–Bouldin | 0.8049 | 0.9451 | 0.9838 |
| Calinski–Harabasz | 3226.48 | 2805.26 | 2545.06 |
| Mean reference ARI | 0.999862 | 0.993590 | 0.924293 |
| Mean pairwise ARI | 0.999725 | 0.999778 | 0.922897 |
| Negative silhouette (%) | 0.38 | 2.46 | 4.31 |

K=2 was the Phase 4 provisional recommendation based on the strongest combined internal evaluation results across K=2–10. Its two groups contain 1,844 and 1,078 settlements. K=3 remains the historical baseline and supplementary descriptive candidate. PCA explains 97.14% of transformed feature variance in its first two components and is used for visualization only. Initialization stability does not establish robustness to sample or preprocessing changes.

## Phase 5 — Evaluation
**Status: Technical checkpoint passed; local execution confirmed by submitted Phase 5 notebook and summary. Repository commit not independently verified. Final descriptive model: K=2.**

- [x] Evaluate alternative plausibility and PM ratio screens, and two coverage restrictions.
- [x] Compare K=2, 3 and 4 in 12 configurations (36 fits, including baseline).
- [x] Compare both reduced-feature alternatives on matched and expanded samples.
- [x] Compare fixed 2024 profiles and latest profiles of identical settlements.
- [x] Match country-city identifiers and report common, added, lost and changed-year counts; compare ARI on common and same-year subsets.
- [x] Evaluate 20 repeated 80% subsamples per K (60 fits); fit scaler on selected rows and predict omitted rows.
- [x] Assess regional and temporal representation changes.
- [x] Justify final cluster count and retain baseline preprocessing with explicit limitations.
- [x] Export sensitivity tables, plots, final assignments, profiles and decision configuration.
- [x] Execute the entire notebook through Phase 5 in a fresh audit kernel without errors.
- [x] Reproduce Phase 5 locally; submitted notebook and summary reviewed.
- [x] Confirm Phase 5 repository commit.

### Verified results

| Metric | K=2 | K=3 | K=4 |
|---|---:|---:|---:|
| Mean scenario ARI (11 alternatives) | 0.8535 | 0.7826 | 0.7636 |
| Minimum scenario ARI | 0.6652 | 0.6092 | 0.4785 |
| Mean omitted-sample ARI | 0.9918 | 0.9523 | 0.9319 |
| Minimum omitted-sample ARI | 0.9727 | 0.8873 | 0.8788 |
| Highest silhouette within scenario (of 12) | 12 | 0 | 0 |

K=2 sensitivity ARI: no researcher screens 0.9822; relaxed screens 0.9822; no PM ratio screen 1.0000; 75% coverage unknown retained 0.9769; strict known coverage 0.7603; PM2.5 + NO₂ matched 0.6821; PM10 + NO₂ matched 0.7811; expanded feature alternatives 0.6652 and 0.7714; fixed 2024 0.8359; latest profiles on 2024 cities 0.9508. Direct fixed-vs-latest matched-city ARI is 0.8821 (1,802 cities; 105 changed years). Strict coverage and fixed 2024 increase European representation to 72.1% and 76.9%, respectively. Scenario means weight dependent scenarios equally and are descriptive only.

### Final descriptive model

K=2 is selected for the three-feature baseline with latest complete annual profiles, log1p and StandardScaler. K=3 remains supplementary. The selection reflects baseline internal metrics, highest silhouette in every tested scenario and superior average perturbation stability; it does not establish discrete natural categories. Retain all three features for environmental coverage; feature dependence and uncertain screening assumptions are reported limitations.

| Profile | Settlements | PM2.5 median | PM10 median | NO₂ median | PM2.5 exceedance | PM10 exceedance | NO₂ exceedance |
|---|---:|---:|---:|---:|---:|---:|---:|
| Relatively lower concentrations | 1,844 | 8.981 | 16.368 | 11.940 | 92.90% | 58.62% | 61.39% |
| Relatively elevated concentrations | 1,078 | 27.000 | 52.105 | 23.507 | 100% | 100% | 96.57% |

Concentrations in µg/m³. All medians exceed WHO annual guidelines; profiles are not health-risk categories. No individual flagged source measurements have been independently confirmed. Subsample stability is not external validation.

## Phase 6 — Deployment
**Status: Technical checkpoint passed in the audit environment and in the submitted local Phase 6 summary. All six phases implemented; saved local notebook outputs and final repository commit require confirmation.**

- [x] Execute all 64 code cells sequentially without errors in the audit environment.
- [x] Export 55,011 cleaned city-year records and 2,922 selected settlement profiles, assignments and standardized features.
- [x] Persist fitted log1p, StandardScaler and K-Means pipeline with ranked label mapping and portable JSON parameters.
- [x] Reproduce all 2,922 assignments through both reloaded fitted objects and independent nearest-centroid calculation.
- [x] Verify exported cluster counts, medians and WHO exceedance counts.
- [x] Generate eight figures in PNG (300 DPI) and SVG formats.
- [x] Produce source audit trail, SHA-256 manifest (53 listed files), standalone validator, requirements and reproduction instructions.
- [x] Compare Phase 5 submitted numerical evidence against fresh audit; all tested numerical tables agree within tolerance.
- [x] Reproduce Phase 6 locally and review the submitted summary.
- [x] Resolve missing nbformat dependency; local summary records nbformat 5.10.4 and nbclient 0.10.4.
- [x] Save the locally executed notebook with local environment/figure outputs (submitted notebook retains audit output values).
- [x] Confirm separate terminal execution of the standalone validator and final Git commit.

### Validation and limitations
Source workbook SHA-256 matches the submitted checkpoint. The audit and submitted matrix hashes differ, but the compared Phase 5 scenario metrics, robustness, matched comparisons and final profiles agree within rtol=1e-9, atol=1e-10. The actual local matrix was not supplied for element-wise comparison; bitwise cross-environment identity is not established. The current audit's export and model replay agree internally. The manifest excludes itself and the validation summary. The figure font falls back to Liberation Serif in the audit environment; the local summary reports Times New Roman and Python 3.13.7. The submitted notebook retains Python 3.13.5 and Liberation Serif in saved outputs, so the local execution should be saved before the final commit. The local summary reports 53 manifest files verified, 2,922 assignments verified, 55,011 cleaned rows checked, and PASS for both portable centroid and joblib replay. The local source and matrix hashes match the earlier local Phase 5 summary. Individual source measurements remain unverified. Deployment is a local reproducibility package, not a production system.

## Manuscript
- [x] Audit CSC paper template and methodological writing references.
- [x] Establish paper outline and provisional research workflow/conceptual framework.
- [x] Prepare provisional Business and Data Understanding, Data Preparation and Modeling subsections.
- [x] Establish EDA and candidate-model results for provisional Results and Discussion.
- [ ] Finalize Introduction, literature review and verified numbered references.
- [x] Establish final clustering results and sensitivity evidence for Results and Discussion.
- [x] Establish deployment evidence for final Methodology.
- [ ] Finalize Evaluation and Deployment, Results and Discussion, and Conclusion in manuscript.
- [ ] Confirm instructor page limit (template refers to a two-page abstract).
- [ ] Confirm course identifier: repository/progress file uses CSC 172; original paper template and research instructions use CSC 133.
- [ ] Write abstract after final results and verify final manuscript formatting and numerical claims.

## Current blockers / decisions
- K=2 is selected for the primary descriptive analysis; K=3 is supplementary.
- Sensitivity analysis completed: feature selection and strict coverage materially change partitions; complete-case and geographic/temporal selection remain limitations.
- Researcher-defined plausibility limits are not official WHO validity thresholds; individual source-level anomaly verification remains unresolved.
- WHO website measurement-period summary differs from the supplied workbook; report the observed workbook period transparently.
- Full sequential execution through Phase 6 passed in the audit environment. The local Phase 6 summary confirms successful deployment validation; saved notebook outputs need reconciliation.
- Raw workbook remains local and excluded from Git.
- Phase 4 and 5 local execution confirmed; repository commits not independently verified. Phase 6 local summary reviewed; final repository commit and separate terminal verification not yet confirmed.

## Next action
Save the locally executed notebook and run the standalone verifier from the repository root. Review staged files, commit and push the final implementation, and record its commit hash. Proceed to manuscript assembly; confirm course identifier and page limit. Individual source verification remains unresolved and must be disclosed.

## Validation evidence
- `outputs/phase3/phase3_summary.json`: submitted Phase 3 checkpoint.
- `outputs/phase4/phase4_summary.json`: submitted local Phase 4 checkpoint and independently reproduced results.
- `outputs/phase4/candidate_metrics.csv`, `initialization_stability.csv`, and `cluster_profiles.csv`: candidate comparison evidence.

- `outputs/phase5/phase5_summary.json`: Phase 5 audit checkpoint.
- `outputs/phase5/scenario_metrics.csv`, `subsample_summary.csv`, `matched_year_comparison.csv`, `final_profiles.csv`, and `final_selection.json`: evaluation and model-selection evidence.

- `outputs/phase6/phase6_summary.json`, `manifest.json`, `validate_package.py`: deployment and replay evidence; local summary reviewed, separate terminal output pending.
- `outputs/phase6/model/final_model_config.json` and `final_model.joblib`: fitted model and portable parameters.
- `outputs/phase6/data/final_assignments.csv` and `tables/final_profiles.csv`: final descriptive outputs.
