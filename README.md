# Agusan Marsh Conservation Analytics Dashboard

A modular Streamlit implementation of the supplied study: **Clustering and Predictive Analysis of Community Conservation Behavior Toward Agusan Marsh Wildlife Sanctuary Using Survey-Based Data Mining**.

## Upload-first access

When the app opens, only the required **Upload Dataset** screen is available. Upload a non-empty CSV, XLSX, or XLS survey dataset and select **Continue to Dashboard**. The eight analysis pages become available only after the dataset is loaded into the current Streamlit session. You can replace or clean the data later in **Survey Data Management**. No respondent-level sample data is preloaded.

## Requirements
- Python 3.10–3.12 recommended
- CSV, XLSX, or XLS survey export

## Install and run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL printed by Streamlit (normally http://localhost:8501).

## Pages
1. Dashboard Overview
2. Survey Data Management
3. Demographic and Conservation Assessment
4. K-Means Behavioral Clustering
5. Predictive Classification
6. Statistical and Feature Analysis
7. Conservation Analytics
8. Reports and Recommendations

## Data handling
Upload the survey dataset on the required Upload Dataset screen before accessing the dashboard. You can replace the dataset later in Survey Data Management. The app does not include fabricated respondent records or assume fixed column names. It keeps the uploaded and cleaned data in Streamlit session state. Cleaning actions are user-selected; no records are silently deleted. For analyses, choose the columns corresponding to the manuscript constructs. The future participation target should map to Section F, Item 31.

## Methods aligned to manuscript
- K-Means with K-Means++ initialization, 10 restarts, random_state=42; elbow and silhouette evaluation.
- Decision Tree, Gaussian Naive Bayes, and Random Forest classification; 80/20 train-test split and classification metrics.
- One-way ANOVA, Spearman rank correlation, and Random Forest feature importance.
- Dynamic categorical/numeric preprocessing and missing-value imputation within modeling pipelines.

## Manuscript benchmarks
Historical manuscript values are displayed separately from new uploaded-data analyses. The primary benchmark requested is the three-cluster solution (37 Active Conservationists, 35 Emerging Participants, 87 Passive Bystanders; silhouette 0.1149). The manuscript also mentions a distinct four-cluster analysis; do not treat the two as the same solution. The model and statistical benchmark tables are likewise reference values, not recalculated outputs.

## Important interpretation notes
- The manuscript reports 159 respondents. That count is not injected into live dataset metrics.
- The target is future conservation participation likelihood (Section F, Item 31); avoid target-derived predictors and personally identifying information.
- Small samples, class imbalance, missing data, and violated statistical assumptions can affect estimates. Check warnings and assumptions before interpreting results.
- Cluster labels are not automatically assigned to new data; cluster IDs are algorithmic groups and need interpretation from their profiles.
- Recommendations are program proposals and should be checked with local stakeholders.

## Platform note
The manuscript names Microsoft Power BI as its dashboard platform. This requested deliverable is built with Streamlit to match the specified Python workflow. It is not a Power BI `.pbix` file.

## Project layout
- `app.py`: entry point
- `pages/`: eight dashboard pages
- `utils/`: data loading, cleaning, preprocessing, clustering, classification, statistics, feature importance, reporting, and recommendations
- `assets/`: dashboard CSS
- `data/`, `models/`, `reports/`: working directories
