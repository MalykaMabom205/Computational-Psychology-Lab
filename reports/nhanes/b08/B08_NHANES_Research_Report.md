# Socioeconomic and behavioral correlates of depressive symptoms

A survey-weighted, explainable machine-learning study of NHANES 2017-2018

**Malyka Mabom | Computational Psychology Lab | 26 December 2026**

Independent portfolio research report (not peer reviewed).

## Abstract and research questions

Background: Depressive symptom measurement can support population research, but screening is not a diagnosis. This independent portfolio study examines socioeconomic and behavioral associations with concurrent elevated depressive symptoms and audits the limitations of a non-clinical classifier.

Methods: Five official NHANES components were linked by SEQN. The adult MEC cohort contained 5,533 participants, of whom 5,068 had nine valid PHQ-9 responses. Survey-aware descriptive and logistic regression analyses used MEC weights, masked strata and PSUs. Three classifiers used PSU-disjoint train, calibration, validation and test groups. SHAP, permutation importance, subgroup error analysis and demographic ablation audited the locked selected model.

Results: Among complete adult screens, the weighted positive fraction was 8.53% (approximate 95% CI 7.49%-9.70%). The adjusted odds ratio for poverty ratio below 1 versus at least 2 was 2.95; four primary tests passed Holm adjustment. Random Forest was selected on validation AP; internal weighted test AUC 0.6195, AP 0.1730, recall 32.81%. Poverty ratio led both explanation methods. Subgroup errors and ablation trade-offs revealed important limitations.

Conclusion: Socioeconomic associations and weak individual-level classification can coexist. This study supports exploratory research and methodological learning, not diagnostic inference, causal claims, clinical deployment or fairness certification. The findings motivate external validation and improved missingness and survey-design methods.

Research questions: (1) How common are elevated symptoms among observed adult screens, and how sensitive are estimates to missingness? (2) Which socioeconomic and behavioral characteristics are associated after adjustment? (3) Can classifiers discriminate concurrent symptoms, and where do they fail? (4) How do global explanations, subgroup calibration and ablation inform responsible model evaluation?

Keywords: survey epidemiology; PHQ-9; socioeconomic disparities; classification; explainability; fairness; reproducibility.

## 1. Data and analytical methods

| Stage | Verified cohort / integrity result |
| --- | --- |
| B01 acquisition | 9,254 demographic records; 5 official files; 175/175 codebook bins matched |
| B02 integration | 5,533 adult MEC; 5,068 complete; 25 partial; 440 no valid items |
| B03 design | 8,704 positive MEC weight records; 15 strata; 30 masked PSU pairs |
| B04 regression | 4,412 complete cases; 386 screen-positive events |
| B05 / B06 ML | 5,068 complete screens; 459 events; 925 test records, 89 events |

Source and processing: DEMO_J, DPQ_J, SLQ_J, PAQ_J and MCQ_J, CDC/NCHS 2017-2018 public-use files. SEQN one-to-one validation, schema and codebook checks, source hashes and SQLite integrity checks passed. No duplicate/orphan IDs and zero discrepancies from independent SQL scoring. Nine symptom items scored 0-3; missing, refused and unknown codes excluded from complete scores. Sum 0-27; threshold >=10. DPQ100 is not a scored item. Sleep variables were excluded from machine learning to limit symptom overlap.

Survey inference: WTMEC2YR, SDMVSTRA and SDMVPSU; full positive-weight MEC frame retained with zero outside-domain contributions. B03 weighted ratios used Taylor-linearized variance and approximate logit-t intervals; B04 used weighted logistic score equations and a stratified sandwich, conservative residual design df=9 for the primary model. Four primary contrasts were adjusted for age, recorded sex and other included exposures with Holm correction. Custom covariance checks passed but were not benchmarked against R survey. No causal design or independent confirmatory hypotheses.

ML design: fixed random seed 2027; 15/5/5/5 masked PSU groups for training, calibration, validation and testing. Training-only preprocessing and mean-normalized MEC weights, logistic regression, random forest, XGBoost. Weighted sigmoid calibration on independent groups. AP-selected model and positive-class F1 threshold on validation only. Model comparison is not a national performance estimate; B03/B04 already inspected this cycle.

## 2. Weighted epidemiology and missing outcomes

| Measure | Estimate | Approx. 95% CI |
| --- | --- | --- |
| Screen positive (complete adult screens) | 8.53% | 7.49%-9.70% |
| Mean PHQ-9 score | 3.159 | 2.993-3.325 |

Unweighted positive screens: 459/5,068 (9.06%). Weighted completeness among adult MEC records was 93.87%. Extreme all-adult missing-outcome assignments yielded 8.04%-13.90% (sensitivity bounds, not confidence intervals). These estimates are conditional on observed complete responses unless explicitly stated otherwise.

Figure 1. Poverty-income ratio groups; approximate pointwise design-aware 95% CIs, complete screens only. (Figure is generated by the B08 notebook and included in the PDF.)

Symptom correlations: weighted Pearson low mood and self-worth 0.606; anhedonia and low mood 0.566; sleep and energy 0.536. These describe co-occurrence in the observed sample, not a causal symptom network or a validated diagnostic model.

## 3. Adjusted associations and sensitivity

| Primary contrast | Adjusted OR | 95% CI | Holm p |
| --- | --- | --- | --- |
| Poverty ratio <1 vs >=2 | 2.95 | 2.29-3.81 | 1.979e-05 |
| Poverty ratio 1 to <2 vs >=2 | 2.14 | 1.34-3.42 | 0.01292 |
| No vigorous recreation vs yes | 2.01 | 1.32-3.05 | 0.01292 |
| Sedentary time (+120 min) | 1.15 | 1.04-1.27 | 0.01413 |

All four primary contrasts remained associated after Holm correction. The largest adjusted odds ratio among these contrasts was for poverty ratio below 1. Odds ratios are not risk ratios, and adjustment does not establish causality. Effects are cross-sectional; measured confounding remains incomplete, unmeasured factors and reverse causation are possible. Changes in adjusted OR can also reflect noncollapsibility.

| Sensitivity scenario | OR (poverty ratio <1 vs >=2) |
| --- | --- |
| primary complete case | 2.95 |
| poverty unknown category | 2.94 |
| missing outcome low assignment | 2.79 |
| missing outcome high assignment | 2.56 |
| race matched primary | 2.95 |
| race adjusted (White reference) | 3.06 |
| asthma matched primary | 2.97 |
| asthma adjusted | 2.90 |

Missing-outcome low and high assignments honor partial-item constraints and are stress tests, not mathematical OR bounds. Missing-category analysis is not an imputation or a remedy for selection bias. Race/ethnicity and asthma adjustments are exploratory, with particularly limited residual degrees of freedom for the expanded race model.

## 4. Machine learning: internal validation

| Partition | Records | Positive | PSUs |
| --- | --- | --- | --- |
| train | 2372 | 206 | 15 |
| calibration | 837 | 59 | 5 |
| validation | 934 | 105 | 5 |
| test | 925 | 89 | 5 |

| Model | AUC | AP | Recall | F1 |
| --- | --- | --- | --- | --- |
| Prevalence baseline | 0.500 | 0.097 | 100.00% | 0.176 |
| Logistic regression | 0.632 | 0.159 | 10.04% | 0.131 |
| Random forest | 0.620 | 0.173 | 32.81% | 0.225 |
| XGBoost | 0.603 | 0.156 | 68.94% | 0.200 |

Random Forest was selected using weighted validation average precision, then locked at 0.12. Test AP 0.1730 versus baseline 0.0967; precision 17.15% and recall 32.81%. Classification is modest, and accuracy is not the primary measure in this imbalanced cohort. The prevalence baseline flags everyone at its validation-selected threshold; 100% recall does not imply useful discrimination.

| Model | Raw Brier | Calibrated Brier |
| --- | --- | --- |
| Logistic regression | 0.08625 | 0.08590 |
| Random forest | 0.08575 | 0.08582 |
| XGBoost | 0.08702 | 0.08650 |

Calibration reduced test Brier loss for logistic regression and XGBoost but slightly increased it for Random Forest. These results use the committed B05 environment (scikit-learn 1.8.0 and XGBoost 3.1.3). User Colab replication on XGBoost 3.4.1 yielded different XGBoost metrics (AUC 0.61239, AP 0.14759, threshold 0.09) but the identical selected Random Forest metrics and threshold. No alternative selected on test outcomes.

## 5. Explainability, fairness and error analysis

Figure 2. Raw forest probability TreeSHAP; calibrated weighted AP permutation on 20 repeats. Different scales, no causal interpretation. (Figure is generated by the B08 notebook and included in the PDF.)

| Recorded sex | Sensitivity | False-positive rate | Observed | Mean predicted |
| --- | --- | --- | --- | --- |
| Female | 44.94% | 24.90% | 12.89% | 9.00% |
| Male | 8.69% | 9.60% | 6.46% | 7.24% |

Eleven of 15 subgroup domains reportable; four suppressed under minimum n, events/non-events and PSU coverage rules. Unweighted confusion: 660 TN, 176 FP, 56 FN, 33 TP. Weighted false-negative rate 67.19%. Recorded sex is not gender identity; race/ethnicity is a social classification. Disparities are descriptive, not evidence of causal discrimination.

| Model variant | AP | Recall | F1 |
| --- | --- | --- | --- |
| B05 full | 0.173 | 32.81% | 0.225 |
| Without sex/race | 0.144 | 7.19% | 0.096 |
| Without age/sex/race | 0.142 | 7.98% | 0.097 |

Removing demographic variables narrowed some gaps but impaired sensitivity; it does not guarantee fairness or remove proxies. B06 pinned scikit-learn 1.6.1 and SHAP 0.49.1 and reproduced the locked model. No individual SHAP rows or prediction records are released.

## 6. Discussion, limitations and reproducibility

Interpretation: poverty-income ratio was associated with elevated depressive symptoms and led both global model explanation methods. This convergence is not independent confirmation: all stages used the same cycle and overlapping observations. Low predictive discrimination despite statistical associations is a substantive result. Population-level associations should not be translated into individual diagnosis or treatment.

Limitations: one cross-sectional cycle; outcome is self-reported current symptoms, not clinical diagnosis; complete-outcome selection and socioeconomic missingness; residual confounding, sampling and measurement bias; approximate survey variance and no independent benchmark; limited design degrees of freedom; five test PSUs and no external or temporal validation; calibration and fairness estimates are descriptive and small groups suppressed. No formal model deployment or clinical utility assessment.

Research ethics: public-use aggregate outputs only; never link respondents or publish microdata, predictions, model binaries or private academic materials. No use for clinical, employment or insurance decisions. The portfolio is independent from Dr. Gurel’s prospective faculty-supervised research. No affiliation, IRB approval or peer review is claimed.

Reproducibility: B01-B06 independently executed and subsequently verified using saved Colab results. B07 generated an aggregate-only dashboard with 21 source hashes and 13 AppTest checks across seven pages; user Colab output reproduced both checks. App is not a live deployment. B08 recomputes 28 Git blob hashes and verifies cohort, outcome, selected-model and suppression consistency; it synthesizes prior results rather than rerunning data analysis.

Future work: benchmark survey inference with R survey; preregister hypotheses in a separate cycle; evaluate missing-data approaches and external validation; explore appropriate fairness uncertainty and measurement validity. Resume OCEAN psychometrics and NSCH developmental mental health as distinct branches; do not join unrelated participant records.

References and sources: CDC/NCHS. NHANES 2017-2018 Depression Screener (DPQ_J), codebook and analytic notes. https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DPQ_J.htm

CDC/NCHS. NHANES tutorial: variance estimation. https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx

Kroenke K, Spitzer RL, Williams JB. The PHQ-9: validity of a brief depression severity measure. J Gen Intern Med. 2001;16:606-613. doi:10.1046/j.1525-1497.2001.016009606.x.

Project records: https://github.com/MalykaMabom205/Computational-Psychology-Lab (private portfolio; traceable aggregate artifacts listed in the accompanying provenance manifest).
