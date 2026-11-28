# Agusan Marsh Conservation Analytics

A modular Streamlit dashboard based on the study's Chapter 1–5 objectives and aggregate findings.

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Project structure

- `app.py` — dashboard overview
- `pages/` — separate dashboard modules
- `utils/results.py` — manuscript-reported aggregate values
- `utils/data_processing.py` — CSV/Excel loading and data-quality checks
- `utils/analysis.py` — optional exploratory K-Means and classifier functions
- `utils/ui.py` — theme, KPI, and chart styling
- `utils/config.py` — colors and app constants
- `assets/` — style asset location
- `data/` — optional local data folder (do not commit private respondent data)

## Data and interpretation safeguards

The preloaded values are aggregate results transcribed from the manuscript summary. They are not respondent-level records. Upload the complete survey export in **Dataset Workspace** to inspect actual rows and run optional exploratory analyses.

Exploratory clustering and classification are new runs on the uploaded file and may not reproduce the manuscript's results unless the original preprocessing, feature selection, target construction, and train/test split are replicated. Do not include variables derived from the prediction target among predictors. In particular, verify the use of `Participation_Score` before modeling participation likelihood to avoid target leakage.

The manuscript contains both a primary three-cluster solution and a separate four-group mention. The dashboard presents the primary three-cluster solution only; it does not merge the two results.

The qualitative concern page presents themes, not frequency counts, because counts are not available in the summary.

## Study boundary

This is a survey-based decision-support dashboard for community conservation planning. Predictions are not confirmed future behavior, and results should be interpreted within the study's sample and site context.
