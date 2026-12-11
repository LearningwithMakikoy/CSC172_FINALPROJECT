# Air Quality Patterns Among Urban Settlements: EDA and K-Means Clustering

**Researcher:** Marcus Miguel L. Cuaton  
**Institution:** Mindanao State University – Iligan Institute of Technology  
**Course:** CSC172 

## Overview
Exploratory analysis and K-Means clustering of annual PM2.5, PM10 and NO₂ measurements from the WHO Ambient Air Quality Database (June 2026, Version 8.0), organized under the six iterative CRISP-DM phases. Descriptive analysis uses city-year observations; clustering uses one complete annual profile per country-city combination. Results describe available reported measurements, not official health-risk categories or global rankings.

## Current status
Phase 1 technical checkpoint executed successfully using the supplied workbook. Researcher review and local reproduction remain pending. Original baseline EDA and K-Means code is retained; K=3 is provisional, and the full notebook has not yet been revalidated. See [progress.md](progress.md).

## Repository structure
```text
CSC172_Air_Quality/
├── CSC172_Air_Quality_CRISP_DM.ipynb
├── README.md
├── progress.md
├── requirements.txt
├── .gitignore
└── data/
    ├── README.md
    └── who-ambient-air-quality-database-version-2026-v8.xlsx  # local, ignored by Git
```

## Local setup (Windows / VS Code)
Use Python 3.13 (the checkpoint was tested with Python 3.13.5). Open the repository root in VS Code; install the Microsoft Python and Jupyter extensions. From Git Bash:

```bash
py -3.13 -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Select `.venv` as the notebook kernel. If Python 3.13 is unavailable, install it from python.org first, or use another compatible environment and document any dependency changes. For PowerShell, activation is `.\.venv\Scripts\Activate.ps1`; activation is optional if using `.venv/Scripts/python.exe` directly.

Place the original WHO workbook inside `data/` (the local starter archive already contains it). Open the notebook and run cells in order from the top through **PHASE 1 CHECKPOINT — STOP HERE FOR NOW**. Do not use Run All for this milestone. Verify the PASS messages, save the notebook, and update progress only after reviewing the outputs. If a check fails, retain the error and investigate instead of bypassing the assertion.

## Dataset
Source: [WHO Ambient Air Quality Database](https://www.who.int/data/gho/data/themes/air-pollution/who-air-quality-database). The baseline uses the June 2026 V8.0 workbook, recorded download date November 12, 2026. The raw workbook is intentionally not tracked in Git; consult `data/README.md` for its identity. Do not upload private or restricted course reference materials without permission.

## Reproducibility
The requirements file pins the core packages used in the audit environment, plus the notebook kernel. The full workflow still requires plotting and end-to-end checks. Subsequent phases will add sensitivity analysis, final model selection, exports and manuscript preparation.
