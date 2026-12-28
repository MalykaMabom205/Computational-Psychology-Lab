# NSCH 2023 — Child mental health, care access and responsible ML
Malyka Mabom | Independent Computational Psychology Lab

## Child mental health, healthcare access and responsible ML

Independent portfolio research | Malyka Mabom | December 2026. National Survey of Children’s Health (NSCH), corrected 2023 topical public-use release.

Research question: how do caregiver-reported current ADHD, anxiety and depression vary across childhood, socioeconomic context and access to care, and what are the limitations of a retrospective model of existing ADHD labels?

| Evidence stage | Verified result |
| --- | --- |
| Acquisition (C01) | 55,162 survey records; 24 codebook frequency checks; 8 skip checks |
| Integration (C02) | 0 SQL/Python discrepancies; 45,693 children aged 3–17 |
| Statistics (C03–C04) | 102 strata; 6 poverty implicates; 120 converged fits |
| Modeling (C05–C06) | 6,789 held-out records; 20 supported and 10 suppressed subgroups |
| Dashboard (C07) | 7 sections; 27 integration checks; saved Colab verified |

Survey design: child final weights (FWC), state-by-stratum groups and household PSU. Weighted domain estimates retain the full design frame. Taylor linearization and Rubin pooling support uncertainty estimates; custom survey code was checked internally, not externally benchmarked.

Caregiver-reported current conditions are not independent clinical assessments. The study is cross-sectional, not a causal or longitudinal investigation. All deliverables in C08 use previously computed, de-identified aggregate tables only.

## Weighted prevalence and co-occurrence

Chart: prevalence.png (included in the downloadable report package).

| Outcome | Valid n | Weighted % | 95% CI |
| --- | --- | --- | --- |
| ADHD | 45,258 | 10.54% | 10.00–11.08 |
| Depression | 45,443 | 4.21% | 3.88–4.55 |
| Anxiety | 45,266 | 10.86% | 10.37–11.36 |
| Any current | 44,926 | 17.93% | 17.27–18.59 |

Among children with current ADHD and known paired responses, 40.19% also had current anxiety and 16.70% had current depression. Among children reporting depression with known paired responses, 81.42% reported anxiety. These are conditional prevalence estimates, not causal pathways.

Missing outcome sensitivity: assigning all unknown outcomes respectively negative or positive gives the following weighted bounds for ages 3–17. These are extreme-case bounds, not confidence intervals.

| Outcome | Lower bound | Complete response | Upper bound |
| --- | --- | --- | --- |
| ADHD | 10.43% | 10.54% | 11.52% |
| Depression | 4.19% | 4.21% | 4.77% |
| Anxiety | 10.75% | 10.86% | 11.79% |
| Any current | 17.58% | 17.93% | 19.54% |

## Socioeconomic associations and care access

Chart: poverty_odds.png (included in the downloadable report package).

| Outcome | Adjusted OR | 95% CI | Holm p |
| --- | --- | --- | --- |
| ADHD | 1.47 | 1.17–1.85 | 0.0031 |
| Depression | 1.93 | 1.36–2.73 | 0.0017 |
| Anxiety | 1.38 | 1.12–1.70 | 0.0046 |

Contrast: family poverty level below 100% versus at least 400% of federal poverty level. Six poverty implicates were pooled. The nine primary contrasts include age and reported sex; eight survived Holm correction at 0.05. Nominal intervals are shown; 36 specification/missingness sensitivity contrasts and four exploratory associations are documented separately.

Care access: 12.25% received mental-health care; 3.17% had unmet mental-health need among all valid responses; among children with receipt or need, 20.56% had unmet need. Denominators differ and groups can overlap.

Adjusted odds are not risk ratios or causal effects. Residual confounding, differential diagnosis/access, measurement error and noncollapsibility limit inference.

## Retrospective ADHD label modeling

Known outcomes: 45,258 children; 435 unknown outcomes excluded. Household-disjoint train / selection / calibration / test: 24,891 / 6,789 / 6,789 / 6,789. Features: age, reported sex, adult education and reported poverty band; all condition and care variables excluded from the model.

| Weighted test model | ROC-AUC | AP | Brier |
| --- | --- | --- | --- |
| Baseline | 0.500 | 0.103 | 0.0925 |
| Logistic regression | 0.634 | 0.154 | 0.0910 |
| Random forest | 0.647 | 0.174 | 0.0903 |
| XGBoost | 0.642 | 0.176 | 0.0904 |

Random forest selected by validation AP, not test performance. Independent calibration and threshold selection preceded testing. Test ROC-AUC 0.6473, AP 0.1737 versus baseline AP 0.1031. At threshold 0.085, recall 74.0%, precision 13.7%, specificity 46.3%. Modest discrimination and low precision prohibit clinical use.

| Conditional test bootstrap | 2.5th percentile | 97.5th percentile |
| --- | --- | --- |
| roc_auc | 0.6080 | 0.6901 |
| average_precision | 0.1390 | 0.2217 |
| AP minus baseline | 0.0423 | 0.1132 |
| brier | 0.0820 | 0.0986 |

The 150 conditional stratified test resamples do not represent full national survey design inference or temporal/external validation. No clinical threshold or individual prediction is recommended.

## Subgroup errors and model explainability

Chart: subgroup_errors.png (included in the downloadable report package).

At the locked threshold, reported female recall was 41.4% and male recall 90.1% (difference -48.7 percentage points). Ages 3–5 recall was 0.0%. Subgroup calibration and overlap are reported; neither equalized performance nor fairness is established.

Removing reported sex reduced the recall gap to -1.1 percentage points, but AP fell to 0.121. Each ablation used its own validation-selected threshold. A smaller gap does not prove fairness.

| Grouped Shapley feature | Weighted mean absolute probability contribution |
| --- | --- |
| reported sex | 0.0419 |
| age years | 0.0343 |
| adult education | 0.0113 |
| reported poverty band | 0.0044 |

Exact four-player weighted finite-background game (16 coalitions, 512 test observations, 40 draws); permutation importance and six ablations are complementary, not causal. Ten of 30 subgroup rows suppressed; no individual attribution exported.

## Interpretation, limitations and next research

Conclusion: childhood mental-health conditions overlap; socioeconomic associations and unmet need warrant descriptive and methodological study. The retrospective model fails important subgroup checks. Its value is educational evidence of validation and responsible non-deployment.

Limitations: caregiver-report and diagnostic access bias, nonresponse, cross-sectional design, limited predictors, unmeasured confounding, imperfect calibration and no independent cohort. Neither the survey nor the model adjudicates diagnostic criteria.

Rebuild C01–C06 with the official corrected public-use release and versioned notebooks. C07 is an offline aggregate dashboard. C08 verifies 36 Git blob hashes, source lineage, frequency and skip audits, survey design continuity, SQL integrity, eight prevalence rows, regression fits, locked model parity, suppression and dashboard checks. C08 does not rerun microdata estimation.

No participant linkage across OCEAN, NHANES or NSCH. No private faculty material or participant-level records, credentials or fitted models in public GitHub. Future ADHD-200, ABCD and MIMIC-IV work depends on applicable terms and access approvals.

Sources: U.S. Census Bureau, 2023 NSCH corrected topical public-use data, variable list and methodology; C01–C07 versioned aggregate tables. Official release: https://www.census.gov/programs-surveys/nsch/data/datasets/nsch2023.html

Technical documentation: https://www.census.gov/programs-surveys/nsch/technical-documentation.html

Repository: https://github.com/MalykaMabom205/Computational-Psychology-Lab | Source manifest and hashes in research_provenance.json. Independent portfolio report, not peer reviewed or approved as a clinical tool.
