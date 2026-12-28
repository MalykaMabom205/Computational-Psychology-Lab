# Computational Psychology Lab | Unified Streamlit Dashboard

Independent research portfolio by Malyka Mabom. Seven research sections combine navigation, not participants: OCEAN (psychometrics), NHANES 2017–2018 (adult PHQ-9) and corrected 2023 NSCH (child mental health). Each study retains its original metrics, populations and survey methods. No microdata, trained models, participant inputs or clinical decisions.

## Launch locally
From this directory (Python 3.11 or 3.12 recommended):
```sh
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```
Or from the repository root use `python -m pip install -r apps/unified/requirements.txt` and `python -m streamlit run apps/unified/streamlit_app.py`.

## Streamlit Community Cloud
**[Open the live public dashboard](https://computational-psychology-lab.streamlit.app/)** — deployed and verified 28 December 2026. All seven live sections rendered, including data visualization, report library, methods and roadmap; public/searchable sharing was confirmed. Python 3.12.16 is the deployed runtime. Python 3.14 is not supported by the pinned Altair version; select Python 3.12 for a new deployment.

Select repository `MalykaMabom205/Computational-Psychology-Lab`, branch `main`, entrypoint `apps/unified/streamlit_app.py`. No secrets or database connections are needed. The public repository contains the entire pinned aggregate snapshot; the app does not download respondent records.

## Verify locally
```sh
python test_dashboard.py
```
83 integration checks passed across seven pages, including alternate selectors, report navigation, schema/identifier and suppression checks, and tampered snapshot rejection. The deployable source pins 78 aggregate files against Git blob hashes at the recorded upstream commit. C08 saved Colab code and results matched all four executed cells (36 sources and eight ZIP entries). The app provides the previous research reports as Markdown and provenance JSON; logs retain test results. No new respondent-level statistical analyses, external clinical validation or research approval are claimed.

## Governance
OCEAN self-reports are continuous traits, not types or diagnoses. NHANES PHQ-9 is a screening symptom scale; NSCH contains caregiver-reported conditions. Retrospective model metrics are descriptive and not interchangeable. No participant linkage or pooled estimates across studies. Suppressed estimates remain blank, low-reliability estimates stay out of charts, and restricted datasets are not acquired here. Prospective faculty-supervised research stays separate.
