# Computational Psychology Lab

## Unified Streamlit dashboard

**[Launch the live public Streamlit dashboard](https://computational-psychology-lab.streamlit.app/)** — deployed on Streamlit Community Cloud and verified on 28 December 2026 (Python 3.12; all seven navigation sections rendered, charts and aggregate controls visible, public/searchable sharing confirmed).

**[Explore the unified dashboard source and launch instructions](apps/unified/README.md)** — seven research sections spanning OCEAN, NHANES, NSCH, retrospective model validation and fairness, research report downloads, methods and provenance. 78 pinned aggregate sources; 83 automated integration checks passed. Start locally with `python -m streamlit run apps/unified/streamlit_app.py` after installing `apps/unified/requirements.txt`. No individual records or private research. The app is educational and does not provide clinical decisions.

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

## A02 — OCEAN scoring, preliminary psychometrics and SQL (Colab verified)

Six code cells executed on the original publisher archive, including live acquisition. All 50 codebook items matched official IPIP wording; 18 items reverse-scored for OCEAN (high N = neuroticism). 19,718 complete questionnaires, 985,950 response records, 98,595 respondent-trait view rows; strict and relaxed Python/SQL scores agree exactly to numerical tolerance, integrity and foreign keys passed. Preliminary alpha 0.794–0.892; not evidence of construct validity or measurement invariance. A01 counts reproduced, but historical A01 hash metadata unavailable at its linked path, so the publisher data/codebook hashes were newly pinned. No person-level exports.

- [A02 notebook](notebooks/ocean/A02_OCEAN_Personality_Scoring_Psychometric_Validation_and_SQL.ipynb)
- [Audit](reports/ocean/a02/audit_summary.md) and [metadata](reports/ocean/a02/research_metadata.json)
- [Schema](reports/ocean/a02/schema.sql) and [aggregate SQL](reports/ocean/a02/aggregate_queries.sql)
- [Trait summary](reports/ocean/a02/trait_summary.csv), [preliminary reliability](reports/ocean/a02/preliminary_reliability.csv) and [sensitivity](reports/ocean/a02/sensitivity.csv)

Saved A02 Colab independently verified: all six code cells executed without errors. Do not publish the local SQLite database.

## A03 — OCEAN statistical EDA and personality trait analysis (Colab verified)

All nine code cells executed on the pinned publisher release; A02 source hashes and all ten mean/SD checks matched. 19,718 complete profiles; strongest Pearson association E–A (r=0.3340); 10/10 pair tests and 15/15 unadjusted demographic tests pass separate Holm corrections. All reported demographic groups meet n≥100; no intersections. Excluding 26 constant responses changed means by at most 0.00112 and correlations by at most 0.00240. Exploratory sample associations, not causal, clinically validated, representative, or evidence of measurement invariance. Numeric zero p-values indicate underflow. No respondent-level exports.

- [A03 notebook](notebooks/ocean/A03_OCEAN_Statistical_EDA_and_Trait_Analysis.ipynb)
- [Audit](reports/ocean/a03/audit_summary.md) and [research metadata](reports/ocean/a03/research_metadata.json)
- [Trait summary](reports/ocean/a03/trait_summary.csv), [correlations](reports/ocean/a03/trait_correlations.csv), [demographic tests](reports/ocean/a03/demographic_tests.csv), [mean sensitivity](reports/ocean/a03/sensitivity_means.csv)

Saved A03 Colab independently verified: all nine code cells executed without errors.

## A04 — OCEAN advanced psychometrics and factor analysis (Colab verified)

All ten code cells executed on pinned original archive. Ten A02 mean/SD and five alpha checks passed; 19,718 complete profiles split into 13,802 discovery and 5,916 held-out rows. Full-sample alpha 0.794–0.892 and single-factor omega 0.793–0.893; KMO 0.909. Discovery PCA-eigenvalue parallel analysis (100 independently permuted marginal-preserving nulls) retained seven components. Gaussian varimax EFA compared 1, 5 and 7 factors; five-factor dominant-domain agreement 50/50 on both discovery and independent held-out replication, minimum Tucker congruence 0.9982. Frozen held-out correlation RMSE 0.12814, 0.03517, 0.02682 respectively. All models converged. Approximate ordinal-as-interval analysis; same previously explored sample, not CFA, measurement invariance or external validation. No individual-level exports.

- [A04 notebook](notebooks/ocean/A04_OCEAN_Advanced_Psychometrics_and_Factor_Analysis.ipynb)
- [Audit](reports/ocean/a04/audit_summary.md) and [metadata](reports/ocean/a04/research_metadata.json)
- [Reliability](reports/ocean/a04/reliability.csv), [item diagnostics](reports/ocean/a04/item_diagnostics.csv), [parallel analysis](reports/ocean/a04/parallel_analysis.csv), [factor model metrics](reports/ocean/a04/factor_model_metrics.csv), [loadings](reports/ocean/a04/factor_loadings.csv) and [stability](reports/ocean/a04/factor_stability.csv)

Saved A04 Colab independently verified: all ten cells executed without errors.

## A05 — OCEAN unsupervised learning and personality clustering (Colab verified)

All nine code cells executed on the pinned original archive; 10/10 A02 mean/SD parity checks. 19,718 full profiles; 11,830 train, 3,944 validation and 3,944 held-out. Compared 21 configurations across K-means, full-covariance GMM and Ward (2,500-row training subset, nearest-centroid extension), k=2–8. Validation silhouette selected two clusters for each; K-means highest (0.1988 validation, 0.1943 held-out), median bootstrap ARI 0.9683 versus GMM 0.9064 and Ward 0.3720 (20 refits per method). Continuous Gaussian null max silhouette median 0.1931, p95 0.1994 over 20 matched simulations; no compelling evidence of fixed types. Held-out RMSE of two-cluster K-means 0.8904 vs two continuous PCA dimensions 0.6809 (not equal-complexity encodings). Exploratory same-sample evaluation; no individual labels, records, or model binaries exported.

- [A05 notebook](notebooks/ocean/A05_OCEAN_Unsupervised_Learning_and_Personality_Clustering.ipynb)
- [Audit](reports/ocean/a05/audit_summary.md) and [metadata](reports/ocean/a05/research_metadata.json)
- [Validation](reports/ocean/a05/validation_metrics.csv), [held-out metrics](reports/ocean/a05/heldout_metrics.csv), [stability](reports/ocean/a05/stability_summary.csv), [continuous null](reports/ocean/a05/continuous_null_summary.csv), [representation comparison](reports/ocean/a05/representation_comparison.csv)

Saved A05 Colab independently verified: all nine code cells executed without errors and aggregate audit matched.

## A06 — OCEAN responsible AI, fairness and explainability (Colab verified)

All ten code cells executed on the pinned publisher archive. A05 cluster counts, ten profile means and both silhouettes reproduced; held-out silhouette 0.1943. Eight subgroup domains reportable, two suppressed (minimum 100 per cluster cell). Reliability bootstrap and 200 exploratory conditional item-response tests (99 Holm-significant; 18 also meet absolute effect ≥0.20). Extraversion led permutation assignment flips (22.37%) and its ablation had lowest held-out ARI (0.4713). These are descriptive, same-sample robustness and geometric explanations, not formal DIF, measurement invariance, supervised error metrics or fairness certification. No respondent-level exports.

- [A06 notebook](notebooks/ocean/A06_OCEAN_Responsible_AI_Fairness_and_Explainability.ipynb)
- [Audit](reports/ocean/a06/audit_summary.md) and [metadata](reports/ocean/a06/research_metadata.json)
- [Representation](reports/ocean/a06/subgroup_representation.csv), [reliability](reports/ocean/a06/subgroup_reliability.csv), [conditional item screen](reports/ocean/a06/conditional_item_screen.csv), [permutation](reports/ocean/a06/permutation_summary.csv), [ablation](reports/ocean/a06/feature_ablation.csv)

Saved A06 Colab independently verified: all ten code cells executed without errors, pinned source and A05 reproduction checks passed, and aggregate audit matched.

## A07 — OCEAN interactive research dashboard (Colab verified)

All five notebook code cells executed; 20 aggregate Git blob hashes and score/model parity verified; suppression preserved. All 16 Streamlit AppTest navigation/widget checks passed across seven research sections. Local server health endpoint returned OK. The app displays data quality, five-trait quantile summaries and fixed fictional radar profiles, correlations, psychometrics, clustering, demographic robustness, feature ablation and provenance. No personal input, participant records, trained model binaries or private faculty research. Not a clinical tool or live deployment.

- [A07 notebook](notebooks/ocean/A07_OCEAN_Interactive_Research_Dashboard.ipynb)
- [Streamlit app](apps/ocean/app.py)
- [Setup instructions](apps/ocean/README.md)
- [Source verification](apps/ocean/source_verification.json) and [test results](apps/ocean/test_results.json)

Run all in Colab to regenerate the downloadable app ZIP. Locally, from the repository root: `python -m pip install -r apps/ocean/requirements.txt`, then `python -m streamlit run apps/ocean/app.py`. Keep the repository private. Saved A07 Colab independently verified: all five code cells executed without errors, 20 aggregate source hashes verified, 16 AppTest checks passed, and ZIP produced.

## A08 — OCEAN research report and reproducibility (Colab verified)

All four notebook code cells executed. All 29 pinned aggregate Git blob hashes matched; cohort, scoring, model, suppression and A07 test parity verified. Six-page report, editable Markdown, four aggregate figures and provenance ZIP generated. Core conclusion: stable two-cluster K-means separation was weak and comparable to continuous null; no compelling evidence for fixed natural personality types. Exploratory synthesis of A01–A07, not new respondent-level analysis, external validation or peer-reviewed research.

- [A08 Colab notebook](notebooks/ocean/A08_OCEAN_Research_Report_and_Reproducibility.ipynb)
- [Research report](reports/ocean/a08/A08_OCEAN_Research_Report.md)
- [Research provenance](reports/ocean/a08/research_provenance.json)

Run all in Colab to recreate the complete report package from the frozen aggregate snapshot. No credentials, respondent-level records, model binaries or private academic materials. A01–A08 complete; saved personal A08 Colab independently verified (four cells, 29 hashes, six-page PDF and ZIP).

## Ethics and scope

Convenience-sampled, anonymous online self-reports are not a representative clinical population, diagnostic evidence, or suitable for employment screening. Do not attempt individual linkage or reidentification. Do not commit source microdata, participant-level scores, private faculty materials, access credentials, or proprietary work. This project is independent of prospective faculty-supervised research. Any later collaboration or clinical-data use needs distinct approval and appropriate data terms. See [ETHICS.md](ETHICS.md).

## Dataset B — NHANES 2017–2018

**B01 verified:** acquisition and audit of five official components (DEMO_J, DPQ_J, SLQ_J, PAQ_J, MCQ_J), 9,254 demographics records, 5,533 adult MEC records, 5,068 complete PHQ-9 questionnaires, and 175/175 matching published frequency bins. No duplicate or orphan SEQN. Counts are unweighted audit measures, not prevalence estimates.

- [B01 notebook](notebooks/nhanes/B01_NHANES_Data_Acquisition_and_Audit.ipynb)
- [Aggregate audit summary](reports/nhanes/b01/audit_summary.md)
- [Research metadata and source hashes](reports/nhanes/b01/research_metadata.json)
- [Official NHANES source](https://wwwn.cdc.gov/nchs/nhanes/)

Download the notebook and upload to Colab; Runtime → Run all. The notebook uses pandas, numpy, matplotlib, lxml and Python standard library. It exports aggregate-only audit tables and PNGs. No raw data, person-level scores, or private faculty material are committed. B02 verified; see below.

### B02 — Integration, PHQ-9 scoring and SQL (verified)

All five source hashes match B01. 9,254 full survey records retained; 5,533 adult MEC records; 5,068 complete PHQ-9 questionnaires; 4,380 complete outcome + conservative default predictors. SQLite integrity and foreign keys passed; independently recomputed SQL scores had zero discrepancies. The score bands and sensitivity outputs are unweighted sample summaries, not national prevalence or diagnoses.

- [B02 Colab notebook](notebooks/nhanes/B02_NHANES_Data_Integration_PHQ9_Scoring_and_SQL.ipynb)
- [Aggregate audit](reports/nhanes/b02/audit_summary.md)
- [SQL schema](reports/nhanes/b02/schema.sql) and [aggregate queries](reports/nhanes/b02/aggregate_queries.sql)
- [Research metadata](reports/nhanes/b02/research_metadata.json)

Download the notebook, upload to Colab and run all. It creates a local SQLite database; never commit that database or microdata. B03 verified; see below.

### B03 — Survey-weighted epidemiology & EDA (verified)

B03 retains all 8,704 positive MEC weight records, including 5,533 adult MEC and 5,068 complete PHQ-9 responses. All five source hashes match B01/B02. The weighted complete-response screening-positive estimate is 8.53% (approximate design-aware 95% CI 7.49–9.70%); unweighted comparator 9.06%. Weighted extreme all-adult missing-outcome bounds 8.04–13.90%. Exploratory, conditional on outcome availability; not official prevalence, diagnosed depression, or causal findings. Taylor linearization with domain-aware design, logit-t CIs, project-specific reliability screen (not formal NCHS clearance). All 34 subgroup domains passed this screen.

- [B03 notebook](notebooks/nhanes/B03_NHANES_Depression_Epidemiology_and_EDA.ipynb)
- [Aggregate audit](reports/nhanes/b03/audit_summary.md)
- [Research metadata](reports/nhanes/b03/research_metadata.json)
- [Weighted estimates](reports/nhanes/b03/overall_weighted.csv)

Run all in Colab. Only aggregate reports are committed. B04 verified; see below.

 
### B04 — Survey-weighted regression and inference (verified)

All 11 code cells executed on the original CDC files; all five hashes matched B01–B03. The full positive MEC design comprises 8,704 records; the primary complete-case regression includes 4,412 adults and 386 positive PHQ-9 screens. Design-aware Taylor-linearized covariance uses 15 strata and 30 masked PSU pairs, with 9 conservative residual degrees of freedom for the primary model. All four primary exposure contrasts passed Holm correction at 0.05. The adjusted odds ratio for poverty-income ratio below 1 versus at least 2 was 2.95 (pointwise 95% CI 2.29–3.81). These B03-informed, cross-sectional associations are exploratory, not clinical diagnoses or causal claims.

- [B04 Colab notebook](notebooks/nhanes/B04_NHANES_Survey_Weighted_Regression_and_Inference.ipynb)
- [Aggregate audit](reports/nhanes/b04/audit_summary.md)
- [Primary regression](reports/nhanes/b04/primary_regression.csv)
- [Missing-data and specification sensitivity](reports/nhanes/b04/missing_and_specification_sensitivity.csv)
- [Research metadata](reports/nhanes/b04/research_metadata.json)

Run all in Colab; the notebook generates aggregate CSVs and forest plots in a ZIP. No individual-level records or private research materials are committed. B05 verified; see below.


### B05 — Predictive machine learning and validation (verified)

All 13 notebook code cells executed on verified 2017–2018 CDC files. Eligible adults with complete PHQ-9: 5,068 (459 positive). Masked stratum-PSU-disjoint training/calibration/validation/test: 2,372/837/934/925 (15/5/5/5 PSUs); training-only preprocessing, normalized MEC-weighted fitting, independent sigmoid calibration, validation-only weighted F1 threshold and weighted average-precision selection. Random forest selected, threshold 0.12; test weighted ROC-AUC 0.6195, AP 0.1730 (prevalence baseline 0.0967), F1 0.2253, recall 0.3281, Brier 0.0858. Logistic regression and XGBoost compared. Model discrimination is modest, same-cycle B03/B04-informed, and test covers only five PSUs. Not clinically validated, diagnostic, future prediction, or nationally representative performance.

- [B05 Colab notebook](notebooks/nhanes/B05_NHANES_Predictive_Machine_Learning_and_Validation.ipynb)
- [Aggregate audit](reports/nhanes/b05/audit_summary.md)
- [Validation metrics](reports/nhanes/b05/validation_metrics.csv)
- [Held-out test metrics](reports/nhanes/b05/test_metrics.csv)
- [Calibration metrics](reports/nhanes/b05/calibration_metrics.csv)
- [Research metadata](reports/nhanes/b05/research_metadata.json)

Run all in Colab. Aggregate ZIP contains only safe reports and plots. Fitted model bundles remain local and must not be committed or shared. B06 verified; see below.


### B06 — Explainable AI, fairness and error analysis (verified)

All 14 code cells executed on the verified CDC sources. B05 selected Random Forest reproduced with pinned scikit-learn 1.6.1 and SHAP 0.49.1; locked threshold 0.12 and test AP 0.1730, AUC 0.6195, F1 0.2253. Poverty ratio led grouped positive-class raw probability TreeSHAP and calibrated weighted AP permutation importance. 11 subgroup domains reportable, 4 suppressed. Recorded-sex sensitivity 44.94% vs 8.69%; overall weighted sensitivity 32.81%. Ablation test AP 0.1439 without sex/race and 0.1423 without age/sex/race; sensitivity fell. Exploratory retrospective internal audit, not clinical diagnosis, causal effects, nationally representative performance, or fairness certification. No alternative selected from test data.

- [B06 Colab notebook](notebooks/nhanes/B06_NHANES_Explainable_AI_Fairness_and_Error_Analysis.ipynb)
- [Aggregate audit](reports/nhanes/b06/audit_summary.md)
- [SHAP summary](reports/nhanes/b06/shap_summary.csv) and [permutation importance](reports/nhanes/b06/permutation_importance.csv)
- [Subgroup audit](reports/nhanes/b06/subgroup_metrics.csv) and [calibration bins](reports/nhanes/b06/subgroup_calibration_bins.csv)
- [Ablation](reports/nhanes/b06/ablation_metrics.csv) and [disparity gaps](reports/nhanes/b06/disparity_gaps.csv)
- [Research metadata](reports/nhanes/b06/research_metadata.json)

Run all in a fresh Colab session; restart if package installation requires it. Aggregate ZIP includes safe tables and figures only. B07 verified; see below.


### B07 — Interactive aggregate research dashboard (verified)

All five notebook code cells executed, all 21 aggregate source Git blob hashes verified, and all 13 Streamlit AppTest navigation/widget checks passed across seven research sections. The aggregate-only dashboard presents the verified B01–B06 research, with existing suppression intact and no individual predictions or model binaries. Not clinically validated; not a live deployment.

- [B07 Colab notebook](notebooks/nhanes/B07_NHANES_Interactive_Research_Dashboard.ipynb)
- [Streamlit app](apps/nhanes/app.py)
- [Setup and deployment instructions](apps/nhanes/README.md)
- [Automated test results](apps/nhanes/test_results.json)

Run locally from the repository root: `python -m pip install -r apps/nhanes/requirements.txt`, then `streamlit run apps/nhanes/app.py`. Optional Streamlit Community Cloud main file: `apps/nhanes/app.py`. Keep the repository private and use authorized deployment only. B08 executed; see below.


### B08 — Research report and reproducibility (executed)

All four notebook code cells executed; all 28 pinned aggregate source Git blob hashes matched. A seven-page independent portfolio research report and Markdown version synthesize B01–B07, including survey-weighted epidemiology, adjusted associations, classifier validation, explanations, subgroup errors, missing-data sensitivity, limitations and reproducibility. B08 is a synthesis of verified prior aggregate results, not a new respondent-level analysis, clinical validation, or peer-reviewed study.

- [B08 Colab notebook](notebooks/nhanes/B08_NHANES_Research_Report_and_Reproducibility.ipynb)
- [Research report](reports/nhanes/b08/B08_NHANES_Research_Report.md)
- [Source provenance and verification](reports/nhanes/b08/research_provenance.json)

Upload the notebook to Colab and Run all to regenerate the PDF, Markdown, aggregate figures, provenance and report ZIP from the embedded verified snapshot. No credentials needed. No respondent records, predictions, model binaries or private faculty research are published. NHANES report pipeline complete; saved personal Colab B08 run independently verified (four cells, no errors, 28 hashes and report ZIP). OCEAN A01–A08 completed; NSCH C08 executed.

## Dataset C — National Survey of Children's Health (2023)

**C01 Colab verified:** corrected Census 2023e topical Stata public-use release; all seven notebook code cells executed on live official files. Five pinned official source hashes matched, 55,162 records and 456 source fields, 37 selected definitions verified against the codebook, 55,162 unique household PSUs, 102 crossed FIPSST × STRATUM strata (zero singleton), all 55,162 positive finite FWC weights, six separate poverty imputations (10,601 flagged imputed). Eight skip-rule checks and all 24 published frequency bins matched, including rounded weighted totals. Audit counts, not prevalence or diagnoses. Preserve design rows, missingness categories and all six implicates for C02; no respondent-level exports.

- [C01 notebook](notebooks/nsch/C01_NSCH_Data_Acquisition_and_Audit.ipynb)
- [Audit summary](reports/nsch/c01/audit_summary.md) and [research metadata](reports/nsch/c01/research_metadata.json)
- [Variable dictionary](reports/nsch/c01/variable_dictionary.csv), [missingness](reports/nsch/c01/missingness.csv), [survey design](reports/nsch/c01/survey_design.json), [skip logic](reports/nsch/c01/skip_logic.csv) and [frequency parity](reports/nsch/c01/published_frequency_parity.csv)
- [Official release](https://www.census.gov/programs-surveys/nsch/data/datasets/nsch2023.html)

Personal C01 Colab run independently verified (seven cells, zero errors, source and audit checks matched).

**C02 Colab verified:** 55,162 design rows retained; 45,693 children ages 3–17 in the primary outcome domain. Current ADHD, depression and anxiety outcomes preserve explicit unknowns; six poverty implicates maintained independently. Seven code cells passed against official source files, four C01 aggregate hashes matched, 24 frequency bins matched; SQLite integrity and four negative constraint checks passed, with zero Python–SQL discrepancies. No prevalence estimates or diagnoses asserted. Saved C02 Colab run verified: all seven code cells, no errors, original code matched, outcome audit and SQL results matched.

- [C02 notebook](notebooks/nsch/C02_NSCH_Data_Integration_Outcome_Definition_and_SQL.ipynb)
- [C02 aggregate audit](reports/nsch/c02/audit_summary.md)
- [C02 SQL schema](reports/nsch/c02/schema.sql)
- [C02 SQL verification](reports/nsch/c02/sql_verification.json)

**C03 Colab verified:** 11 code cells passed against live official data; all 12 C02 audit rows matched; 12 independent Taylor point/variance checks passed. Full 55,162 household PSUs and 102 crossed strata retained; 45,693 children ages 3–17. Weighted complete-response prevalence: ADHD 10.54%, depression 4.21%, anxiety 10.86%, any current 17.93%. Six poverty implicates pooled; subgroup reliability flags and suppression, co-occurrence, healthcare access and missingness bounds. Descriptive caregiver reports only; no causal inference or independent survey-package parity. Saved C03 Colab run verified: 11 code cells, no errors, identical code, prevalence and pooled poverty results matched.

- [C03 notebook](notebooks/nsch/C03_NSCH_Survey_Weighted_Epidemiology_and_Statistical_EDA.ipynb)
- [C03 aggregate audit](reports/nsch/c03/audit_summary.md)
- [C03 prevalence](reports/nsch/c03/prevalence.csv)
- [C03 pooled poverty estimates](reports/nsch/c03/poverty_pooled.csv)

**C04 Colab verified:** all 13 code cells passed on official data, eight C03 prevalence/SE rows matched; 120 converged fits, six independent optimizer/covariance checks and three intercept prevalence/SE checks. Full design Taylor sandwich with six poverty implicates pooled; nine primary contrasts, eight Holm rejections at 0.05, 36 sensitivity contrasts, four exploratory associations. Below-100% FPL vs 400%+ adjusted OR: ADHD 1.47, depression 1.93, anxiety 1.38. Cross-sectional associations only; no diagnosis or causal claims. Saved C04 Colab run verified: identical 13 code cells, no errors, 120 fits and aggregate results matched.

- [C04 notebook](notebooks/nsch/C04_NSCH_Survey_Weighted_Regression_and_Statistical_Inference.ipynb)
- [C04 aggregate audit](reports/nsch/c04/audit_summary.md)
- [C04 primary hypotheses](reports/nsch/c04/primary_hypotheses.csv)
- [C04 sensitivity](reports/nsch/c04/sensitivity.csv)

**C05 Colab verified:** 14 code cells passed on official data; 45,258 known current ADHD outcomes, 435 unknown excluded. Household-disjoint train/selection/calibration/test (24,891/6,789/6,789/6,789), nine candidates and three families. Random forest selected by weighted validation AP; weighted test ROC-AUC 0.6473, AP 0.1737, Brier 0.09034, baseline AP 0.1031. Independent calibration and threshold selection, conditional test-resampling intervals and poverty ablation. Modest same-cycle discrimination, no clinical or individual use; no external validation. Saved C05 Colab run verified: identical 14 cells, no errors, displayed split, model selection, calibration and test results matched.

- [C05 notebook](notebooks/nsch/C05_NSCH_Predictive_Machine_Learning_and_Model_Validation.ipynb)
- [C05 aggregate audit](reports/nsch/c05/audit_summary.md)
- [C05 test metrics](reports/nsch/c05/test_metrics.csv)
- [C05 feature governance](reports/nsch/c05/feature_governance.csv)

**C06 Colab verified:** all 16 cells passed; seven locked C05 metrics matched, threshold 0.085. Exact grouped Shapley on calibrated probability (16 coalitions, 24 independent orderings, 512 test observations, finite weighted training background), permutation importance, 20 supported and 10 suppressed subgroup rows, 56 conditional gap comparisons, six feature ablations. Reported-sex recall gap 48.71 percentage points; no-sex ablation reduced gap but also AP. Age 3–5 recall zero at locked threshold; no individual or clinical use. Saved C06 Colab verified: 16 identical code cells, zero errors, displayed aggregate results matched.

- [C06 notebook](notebooks/nsch/C06_NSCH_Explainable_AI_Fairness_and_Error_Analysis.ipynb)
- [C06 aggregate audit](reports/nsch/c06/audit_summary.md)
- [C06 subgroup metrics](reports/nsch/c06/subgroup_metrics.csv)
- [C06 feature ablation](reports/nsch/c06/feature_ablation.csv)

**C07 Colab verified:** five code cells rebuilt an offline aggregate Streamlit dashboard; 28 source Git blob hashes, cross-stage parity and suppression checks verified; 27 integration checks passed across seven sections and alternate controls; local Streamlit health endpoint returned OK. No external hosting or individual predictions. Saved C07 Colab verified: five identical executed code cells, zero errors, all 27 checks and seven pages matched.

- [C07 notebook](notebooks/nsch/C07_NSCH_Interactive_Research_Dashboard.ipynb)
- [C07 Streamlit dashboard](dashboards/nsch/README.md)
- [C07 source verification](reports/nsch/c07/source_verification.json)
- [C07 test results](reports/nsch/c07/test_results.json)

**C08 Colab verified:** four code cells, 36 pinned aggregate source hashes, cross-stage validation, a six-page independent NSCH report and an eight-entry reproducibility ZIP. Saved C08 Colab verified: all four identical code cells executed without errors; 36 aggregate sources and eight ZIP entries matched. All A01–A08, B01–B08 and C01–C08 notebooks developed and executed. No microdata estimation in C08; no external clinical validation.

- [C08 notebook](notebooks/nsch/C08_NSCH_Research_Report_and_Reproducibility.ipynb)
- [C08 report](reports/nsch/c08/C08_NSCH_Research_Report.md)
- [C08 research provenance](reports/nsch/c08/research_provenance.json)

Repository is public as requested; publish only disclosure-reviewed aggregate materials. No private faculty material, source microdata or person-level scores are committed. Unified dashboard deployed publicly and live navigation verified.

## Dataset D — ADHD-200 (D01–D08 executed)

Official INDI RawDataBIDS acquisition and metadata audit: all seven code cells executed on the live archive; 19 pinned phenotypic files, 1,062 BIDS source rows, 961 unique site-qualified IDs, 100 exact duplicates, one conflicting ID group quarantined, 960 retained. Ten site/protocol folders, 961 structural and 1,402 resting BOLD files listed; no MRI contents downloaded. Historical test membership unresolved; no modeling or diagnosis claims. Non-commercial research only; the full aggregate ZIP remains local pending publication and disclosure review. Personal Colab run pending.

- [D01 notebook](notebooks/adhd200/D01_ADHD200_Data_Acquisition_and_Audit.ipynb)
- [D01 audit and limitations](reports/adhd200/d01/audit_summary.md)
- [Official ADHD-200 source](https://fcon_1000.projects.nitrc.org/indi/adhd200/)

### D02 — Integration, feature engineering, SQL and leakage prevention (executed)

All ten code cells ran against official INDI S3 sources; 19 phenotypic and 10 imaging-listing hashes matched D01. 961 inventory keys, 960 retained phenotypes, 934 known binary labels; SQLite integrity and foreign keys passed, two Python–SQL parity comparisons, five negative constraint tests, 29,760 source-field observations. Seven institution-held-out folds plus seven sensitivity folds excluding named legacy test rows, all participant/institution disjoint. Default age and recorded-sex baseline only; heterogeneous handedness and IQ measurements preserved separately, no target-adjacent predictors or MRI inventory proxies. No model fit, historical competition split or clinical claims. Temporary database removed, private aggregate ZIP not committed. Personal Colab run pending.

- [D02 notebook](notebooks/adhd200/D02_ADHD200_Data_Integration_Feature_Engineering_and_SQL.ipynb)
- [D02 audit](reports/adhd200/d02/audit_summary.md)
- [SQL schema](reports/adhd200/d02/schema.sql) and [aggregate queries](reports/adhd200/d02/aggregate_queries.sql)

### D03 — Statistical EDA, site effects and neuroimaging quality features (executed)

All 11 code cells passed on live official INDI data; 29 D01/D02 source hashes verified. Six exploratory tests with Holm correction, stratified permutation tests, subtype summaries and structural/coded missingness sensitivity. Official MRIQC BOLD derivative matching and deterministic, phenotype-blind sample; seven quality/acquisition fields verified. Private 16-entry ZIP verified. No voxel data, clinical biomarkers, model training or participant-level exports; personal Colab run pending.

- [D03 notebook](notebooks/adhd200/D03_ADHD200_Statistical_EDA_and_Neuroimaging_Features.ipynb)
- [D03 audit](reports/adhd200/d03/audit_summary.md)

### D04 — Site-aware regression and statistical inference (executed)

All 12 code cells passed; 29 D01/D02 source hashes and D03 MRIQC derivative listing hash verified. Two primary likelihood-ratio tests with Holm correction; site fixed effects, independent IRLS verification, same-cohort adjustment comparison, 22 sensitivity estimates, nonlinear age and missing-label bounds. No individual data, imaging biomarkers or predictive models released. Private 16-entry ZIP verified; personal Colab run pending.

- [D04 notebook](notebooks/adhd200/D04_ADHD200_Site_Aware_Regression_and_Statistical_Inference.ipynb)
- [D04 audit](reports/adhd200/d04/audit_summary.md)

### D05 — Predictive ML and cross-site validation (executed)

All 12 code cells passed; 29 pinned source hashes and D04 Git blob verified. Seven primary and seven sensitivity institution-held-out outer folds with grouped nested selection, calibration, and threshold selection. Logistic regression, random forest, XGBoost, age-only ablation and prevalence baseline; weak pooled discrimination. No clinical deployment, participant data or trained model binaries. Private 14-entry ZIP verified; personal Colab run pending.

- [D05 notebook](notebooks/adhd200/D05_ADHD200_Predictive_Machine_Learning_and_Cross_Site_Validation.ipynb)
- [D05 audit](reports/adhd200/d05/audit_summary.md)

### D06 — Explainable AI, fairness and error analysis (executed)

All 14 code cells passed. D05 primary metrics and selection parity verified independently; exact two-feature Shapley enumeration and numerical additivity, held-out within-site permutation importance, supported subgroup/calibration checks, subtype errors and four ablation benchmarks. Weak discrimination and observed disparities preclude clinical use. Private 23-entry ZIP verified; personal Colab run pending.

- [D06 notebook](notebooks/adhd200/D06_ADHD200_Explainable_AI_Fairness_and_Error_Analysis.ipynb)
- [D06 audit](reports/adhd200/d06/audit_summary.md)

### D07 — Interactive research dashboard (executed)

Three code cells passed; 45 pinned artifact member hashes, 28 aggregate tables, cross-stage parity, 17 AppTest checks across seven sections and localhost health verified. Public source is methodology-only by default; the private snapshot is not committed or publicly deployed.

- [D07 notebook](notebooks/adhd200/D07_ADHD200_Interactive_Research_Dashboard.ipynb)
- [Dashboard source and instructions](dashboards/adhd200/README.md)
- [D07 audit](reports/adhd200/d07/audit_summary.md)

### D08 — Research report and reproducibility (executed)

Six code cells passed against the verified original aggregate bundle using a simulated Drive mount. The notebook rebuilds the D07 snapshot, checks all 45 pinned members and 28 aggregate tables, repeats 17 dashboard tests, and creates a private five-page research report, model card, aggregate tables and checksum manifest. These are not clinical tools; underlying models were not refit in D08. Private report and data are not committed. Personal Colab run pending.

- [D08 notebook](notebooks/adhd200/D08_ADHD200_Research_Report_and_Reproducibility.ipynb)

## Expanded research roadmap

See [ROADMAP.md](ROADMAP.md) for the unified plan: OCEAN, NHANES and NSCH executed; unified aggregate dashboard deployed publicly; D ADHD-200, E ABCD Study (controlled access via NIH Brain Development Cohorts Data Hub), and F MIMIC-IV (credentialed, separate healthcare research branch). D01–D08 executed; ABCD and MIMIC-IV remain planned only, with documented access and governance gates. Do not merge respondent records across studies.
