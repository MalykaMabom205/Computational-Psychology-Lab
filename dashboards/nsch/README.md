# NSCH C07 — Interactive Research Dashboard
Malyka Mabom | Independent Computational Psychology Lab

Seven sections cover survey-weighted prevalence, co-occurrence, disparities, care access, statistical regression, retrospective ADHD validation, SHAP, demographic fairness and methods. C01–C06 aggregate artifacts are hash-pinned in the snapshot. No respondent data, model binaries, credentials, external network calls or individual score inputs. Research only, not clinical decision support. Suppressed cells remain blank; low-reliability epidemiological results are not graphed.

## Run locally
Extract the ZIP, then open a terminal in the extracted folder:
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the printed localhost URL. Stop with Ctrl+C. No public tunnel required. This dashboard is a frozen 2023 survey snapshot, not current live surveillance.

## Verify
Run `python test_dashboard.py` from the same folder. The notebook rebuilds this directory, verifies 28 aggregate hashes and tests controls before producing the ZIP. Source provenance and test results are included. Tests establish app execution, not external clinical validity or a hosted deployment.
