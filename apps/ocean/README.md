# OCEAN interactive research dashboard (A07)

Independent educational portfolio by Malyka Mabom. Seven sections: overview, trait explorer (observed quantile intervals and fictional radar profiles), correlations, psychometrics, clustering, robustness/fairness, and provenance. This is not a diagnostic tool or a personality classifier.

## Run locally (Windows PowerShell or terminal)
From this folder (or `apps/ocean` in the private repo):

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Use the local URL printed by Streamlit (usually http://localhost:8501). Stop with Ctrl+C. To test: `python test_dashboard.py`. The Colab notebook reconstructs this folder and generates a ZIP; no tunnel, token or public deployment is required. Extract the ZIP before running locally. An authorized private Streamlit deployment can use `apps/ocean/app.py`, with requirements listed in `apps/ocean/requirements.txt`. Do not make the repository public.

## Data and privacy
Snapshot is drawn exclusively from previously committed A02–A06 aggregates; A02 metadata replicates A01 counts. Git blob hashes check snapshot integrity, not external validity. The snapshot does not contain raw records, trained model objects, individual predictions, credentials, private research or participant inputs. Fictional example profiles are fixed; nothing is collected. The data card is based on the publisher and IPIP key linked in-app. Retain suppression and don't derive small group sizes through subtraction. Age, language and recorded gender are coarse convenience-sample descriptors, not causal predictors or proof of fairness. No clinical use, employment decisions or implied academic affiliation. This is an internally validated educational app, not a live hosted deployment.
