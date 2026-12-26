# Computational Psychology Lab

Independent portfolio research by Malyka Mabom. Computational psychometrics, behavioral statistics, reproducible data engineering, and responsible machine learning.

## Stage 01 — OCEAN data acquisition and audit

**Status:** code executed successfully on the real 19,719-row release. No trait scoring or diagnostic modeling yet.

- [Notebook 01](notebooks/01_Data_Acquisition_and_Audit.ipynb)
- [Audit summary](reports/audit_01/audit_summary.md)
- [Research metadata](reports/audit_01/research_metadata.json)
- [Kaggle dataset](https://www.kaggle.com/datasets/lucasgreenwell/ocean-five-factor-personality-test-responses)
- [Original publisher listing and consent context](https://openpsychometrics.org/_rawdata/)

Run the notebook in Google Colab (upload the notebook locally; Runtime → Run all). The public archive downloads automatically and includes its codebook. The final cell creates an aggregate audit ZIP. The download does not require committed credentials.

### Observed initial audit

| Indicator | Count |
|---|---:|
| Records | 19,719 |
| Complete questionnaires | 19,718 |
| Missed item responses (zero) | 50 |
| Invalid item tokens | 0 |
| Exact duplicate excess | 0 |
| Complete constant-response patterns | 26 |

Quality flags are for review only; no rows were deleted. There is no timing variable.

## Planned stages

02: verified scoring key, completeness policy and SQL schema; 03: statistical EDA; 04: reliability and factor analysis; 05: clustering and stability; 06: fairness and explainability; 07: an aggregate-only educational Streamlit explorer; 08: report and reproducibility.

## Ethics and scope

Convenience-sampled, anonymous online self-reports are not a representative clinical population, diagnostic evidence, or suitable for employment screening. Do not attempt individual linkage or reidentification. Do not commit source microdata, participant-level scores, private faculty materials, access credentials, or proprietary work. This project is independent of prospective faculty-supervised research. Any later collaboration or clinical-data use needs distinct approval and appropriate data terms. See [ETHICS.md](ETHICS.md).

## Dataset B — NHANES 2017–2018

**B01 verified:** acquisition and audit of five official components (DEMO_J, DPQ_J, SLQ_J, PAQ_J, MCQ_J), 9,254 demographics records, 5,533 adult MEC records, 5,068 complete PHQ-9 questionnaires, and 175/175 matching published frequency bins. No duplicate or orphan SEQN. Counts are unweighted audit measures, not prevalence estimates.

- [B01 notebook](notebooks/nhanes/B01_NHANES_Data_Acquisition_and_Audit.ipynb)
- [Aggregate audit summary](reports/nhanes/b01/audit_summary.md)
- [Research metadata and source hashes](reports/nhanes/b01/research_metadata.json)
- [Official NHANES source](https://wwwn.cdc.gov/nchs/nhanes/)

Download the notebook and upload to Colab; Runtime → Run all. The notebook uses pandas, numpy, matplotlib, lxml and Python standard library. It exports aggregate-only audit tables and PNGs. No raw data, person-level scores, or private faculty material are committed. B02 integration/scoring is not started.

### B02 — Integration, PHQ-9 scoring and SQL (verified)

All five source hashes match B01. 9,254 full survey records retained; 5,533 adult MEC records; 5,068 complete PHQ-9 questionnaires; 4,380 complete outcome + conservative default predictors. SQLite integrity and foreign keys passed; independently recomputed SQL scores had zero discrepancies. The score bands and sensitivity outputs are unweighted sample summaries, not national prevalence or diagnoses.

- [B02 Colab notebook](notebooks/nhanes/B02_NHANES_Data_Integration_PHQ9_Scoring_and_SQL.ipynb)
- [Aggregate audit](reports/nhanes/b02/audit_summary.md)
- [SQL schema](reports/nhanes/b02/schema.sql) and [aggregate queries](reports/nhanes/b02/aggregate_queries.sql)
- [Research metadata](reports/nhanes/b02/research_metadata.json)

Download the notebook, upload to Colab and run all. It creates a local SQLite database; never commit that database or microdata. B03 not started.

### B03 — Survey-weighted epidemiology & EDA (verified)

B03 retains all 8,704 positive MEC weight records, including 5,533 adult MEC and 5,068 complete PHQ-9 responses. All five source hashes match B01/B02. The weighted complete-response screening-positive estimate is 8.53% (approximate design-aware 95% CI 7.49–9.70%); unweighted comparator 9.06%. Weighted extreme all-adult missing-outcome bounds 8.04–13.90%. Exploratory, conditional on outcome availability; not official prevalence, diagnosed depression, or causal findings. Taylor linearization with domain-aware design, logit-t CIs, project-specific reliability screen (not formal NCHS clearance). All 34 subgroup domains passed this screen.

- [B03 notebook](notebooks/nhanes/B03_NHANES_Depression_Epidemiology_and_EDA.ipynb)
- [Aggregate audit](reports/nhanes/b03/audit_summary.md)
- [Research metadata](reports/nhanes/b03/research_metadata.json)
- [Weighted estimates](reports/nhanes/b03/overall_weighted.csv)

Run all in Colab. Only aggregate reports are committed. B04 not started.
