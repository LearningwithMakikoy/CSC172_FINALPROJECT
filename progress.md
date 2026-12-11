# CSC 172 Research Progress

## Phase 1 — Business Understanding
**Status: Technical checkpoint passed in audit environment; researcher review/local execution pending.**

- [x] Research objectives, questions and scope documented.
- [x] Success criteria and project plan documented.
- [x] Research configuration and objective matrix integrated.
- [x] Dataset filename, worksheet, SHA-256 and dimensions verified in audit environment.
- [ ] Reproduce Phase 1 in local environment and review outputs.
- [ ] Commit reviewed Phase 1 milestone.

## Phase 2 — Data Understanding
**Status: Existing baseline; requires validation.**
- [ ] Verify source documentation and variable definitions.
- [ ] Validate missingness, coverage, paired denominators and descriptive interpretations.
- [ ] Complete relevant literature verification.

## Phase 3 — Data Preparation
**Status: Existing baseline; requires validation.**
- [ ] Verify cleaning assumptions and preserve provenance metadata.
- [ ] Validate integrity and implement alternative preprocessing configurations.

## Phase 4 — Modeling
**Status: Provisional baseline K=3; final K undecided.**
- [ ] Compare K=2, 3 and 4 with common preprocessing and interpretability criteria.

## Phase 5 — Evaluation
**Status: Baseline evaluation exists; sensitivity tests pending.**
- [ ] Assess feature, plausibility, year and coverage sensitivity.
- [ ] Assess initialization and sample stability; justify final K.

## Phase 6 — Deployment
**Status: Pending.**
- [ ] Validate full sequential execution and resolve plotting errors if present.
- [ ] Export cleaned datasets, cluster assignments, profiles, figures and configuration.
- [ ] Document reproduction and update procedure.

## Manuscript
- [ ] Finalize sections after corresponding phase validation.
- [ ] Confirm instructor page limit (template refers to a two-page abstract).
- [ ] Write abstract after final results and verify references.

## Current blockers / decisions
- K=3 is provisional; K=2 has the highest saved silhouette score.
- Complete-case selection and unequal measurement years require sensitivity analysis.
- Previous audit encountered a plotting compatibility error; full run is not yet verified.
- Raw workbook remains local and is excluded from Git.
