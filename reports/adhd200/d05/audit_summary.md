# D05 — nested institution-held-out predictive ML audit

Executed December 28, 2026 (US Central), Python 3.12.16, scikit-learn 1.8.0, XGBoost 3.2.0. All 12 code cells passed; all 29 pinned phenotype and imaging inventory source hashes and D04 Git blob verified. Seven primary and seven legacy-name-exclusion sensitivity outer folds, with disjoint outer institutions and within-training inner grouped validation. Age and source-recorded sex only; no site/diagnosis-adjacent covariates. Prevalence baseline, logistic regression, random forest, XGBoost, selected policy and age-only ablation. Inner macro-site Brier selection, train-only OOF sigmoid calibration and threshold selection; OOF scores reused for tuning and calibration but outer test untouched. Single-class/sparse-site discrimination suppression; pooled and macro-site evaluation, calibration summaries. Private 14-entry ZIP integrity verified.

Weak cross-institution discrimination; no clinical or deployable prediction claim, external validation, trained binaries, participant-level data, private faculty materials or detailed results published. Personal Colab execution pending.

[Notebook](../../../notebooks/adhd200/D05_ADHD200_Predictive_Machine_Learning_and_Cross_Site_Validation.ipynb) | [Official ADHD-200 source](https://fcon_1000.projects.nitrc.org/indi/adhd200/)
