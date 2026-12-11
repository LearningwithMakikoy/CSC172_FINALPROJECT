# CSC 172 Research Progress

**Research:** Air Quality Patterns Among Urban Settlements: EDA and K-Means Clustering  
**Last updated:** December 11, 2026  
**Current milestone:** Phase 4 technically validated; Phase 5 — Evaluation is next.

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
**Status: Technical checkpoint passed in the audit environment; local execution and commit not yet confirmed. Final K remains undecided.**

- [x] Preserve the validated baseline feature matrix and explicit K-Means configuration.
- [x] Evaluate K=2–10 using inertia, silhouette, Davies–Bouldin and Calinski–Harabasz indices.
- [x] Reproduce the historical K=3 solution.
- [x] Compare K=2, 3 and 4 through cluster sizes, concentration profiles and guideline exceedance.
- [x] Evaluate initialization stability using reference-based and pairwise Adjusted Rand Index (ARI).
- [x] Assess negative silhouette coefficients and cross-K assignments.
- [x] Generate candidate comparison, silhouette and PCA figures.
- [x] Export candidate metrics, assignments, model configurations and validation summary.
- [x] Verify sequential notebook execution through Phase 4 in the audit environment.
- [x] Reproduce Phase 4 locally, review outputs, and commit the milestone.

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

K=2 is the provisional recommendation based on the strongest combined internal evaluation results across K=2–10. Its two groups contain 1,844 and 1,078 settlements. K=3 remains the historical baseline and supplementary descriptive candidate. PCA explains 97.14% of transformed feature variance in its first two components and is used for visualization only. Initialization stability does not establish robustness to sample or preprocessing changes.

## Phase 5 — Evaluation
**Status: Next phase; baseline internal evaluation and initialization stability completed in Phase 4. Sensitivity experiments pending.**

- [ ] Evaluate cluster sensitivity to alternative plausibility and PM ratio screens.
- [ ] Evaluate temporal coverage restrictions.
- [ ] Compare three-pollutant profiles with PM2.5 + NO₂ and PM10 + NO₂ alternatives.
- [ ] Compare latest complete profiles with fixed 2024 profiles.
- [ ] Quantify sample composition differences and ARI on common settlement identifiers.
- [ ] Evaluate repeated subsampling stability for the leading candidate models.
- [ ] Assess geographic and temporal representation limitations.
- [ ] Justify the final cluster count and preprocessing configuration.
- [ ] Export evaluation summaries and execute the Phase 5 checkpoint.

## Phase 6 — Deployment
**Status: Pending; intermediate outputs already exported during Phases 3 and 4.**

- [x] Establish intermediate dataset, configuration and candidate-result exports.
- [ ] Validate final full sequential execution in a fresh kernel.
- [ ] Export final cleaned datasets, cluster assignments, profiles, figures and configuration.
- [ ] Persist final preprocessing and clustering parameters/model.
- [ ] Document reproduction and update procedure.
- [ ] Complete final research implementation and validation summary.

## Manuscript
- [x] Audit CSC paper template and methodological writing references.
- [x] Establish paper outline and provisional research workflow/conceptual framework.
- [x] Prepare provisional Business and Data Understanding, Data Preparation and Modeling subsections.
- [x] Establish EDA and candidate-model results for provisional Results and Discussion.
- [ ] Finalize Introduction, literature review and verified numbered references.
- [ ] Finalize Evaluation and Deployment, Results and Discussion, and Conclusion after Phase 5–6.
- [ ] Confirm instructor page limit (template refers to a two-page abstract).
- [ ] Confirm course identifier: repository/progress file uses CSC 172; original paper template and research instructions use CSC 133.
- [ ] Write abstract after final results and verify final manuscript formatting and numerical claims.

## Current blockers / decisions
- K=2 is provisionally preferred; K=3 is the historical baseline; final K is intentionally unset.
- Complete-case selection, correlated particulate matter features, unequal measurement years and temporal coverage require clustering sensitivity analysis.
- Researcher-defined plausibility limits are not official WHO validity thresholds; individual source-level anomaly verification remains unresolved.
- WHO website measurement-period summary differs from the supplied workbook; report the observed workbook period transparently.
- Earlier plotting error was resolved for the audited Phase 4 sequential execution; final full-run validation remains necessary after Phase 5–6.
- Raw workbook remains local and excluded from Git.
- Phase 4 local execution and repository commit have not yet been confirmed.

## Next action
Run the Phase 4 notebook from a fresh kernel, confirm its checkpoint, save the notebook, update and commit this progress report, and retain `outputs/phase4/phase4_summary.json` for Phase 5.

## Validation evidence
- `outputs/phase3/phase3_summary.json`: submitted Phase 3 checkpoint.
- `outputs/phase4/phase4_summary.json`: independently executed Phase 4 checkpoint.
- `outputs/phase4/candidate_metrics.csv`, `initialization_stability.csv`, and `cluster_profiles.csv`: candidate comparison evidence.
