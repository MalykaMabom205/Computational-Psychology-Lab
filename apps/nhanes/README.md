# NHANES Computational Psychology Lab — B07

Independent educational aggregate-only dashboard by Malyka Mabom. Seven pages: overview, epidemiology, regression, model validation, feature explanations, fairness and errors, and methods/provenance.

## Run locally
Use Python 3.11 or 3.12. From this directory:
```bash
python -m pip install -r requirements.txt
python test_dashboard.py
streamlit run app.py
```
Open the localhost URL printed by Streamlit. No credentials or internet are needed once dependencies are installed.

## Deploy (optional)
Use the existing private GitHub repository and Streamlit Community Cloud (if authorized for your private repo). Select main and main file path `apps/nhanes/app.py`. The app folder contains pinned dependencies. Keep access private if desired; do not change repository visibility or publish private research. No live cloud deployment has been performed.

## Data and safety
The fixed JSON snapshot contains 21 precomputed aggregate artifacts from reports/nhanes/b01–b06. Every source Git blob hash is checked when loaded. The dashboard has no clinical form, prediction endpoint, respondent records, model binaries, credentials or external data fetching. B03 estimates are conditional on observed outcomes; B04 odds are associations; B05/B06 results are internal descriptive metrics from five test PSUs. XGBoost uses the original B05 repository execution. Suppressed groups remain blank. The app must not be used to diagnose, predict future onset or make care decisions.

The B07 notebook reproduces this folder and runs the automated test suite in Colab. Colab does not itself host the Streamlit UI; download the generated ZIP and run locally or deploy with appropriate authorization.
