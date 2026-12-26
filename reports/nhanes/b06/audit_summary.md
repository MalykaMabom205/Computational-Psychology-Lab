# B06 — verified model explanation and fairness audit

- B05 locked Random Forest reproduced (test n=925; threshold 0.12; weighted AP 0.1730).
- Leading grouped SHAP feature: poverty_ratio (0.01994 weighted mean absolute contribution).
- Leading permutation feature: poverty_ratio (0.04260 mean weighted AP drop).
- SHAP additivity maximum error 2.5e-16; 11 reportable and 4 suppressed subgroup domains.
- Ablation test AP: B05 full 0.1730; Without sex/race 0.1439; Without age/sex/race 0.1423.
- All aggregate outputs generated; no individual predictions, explanations, identifiers, or model binaries exported.
- Descriptive internal audit, not clinical diagnosis, population inference, causal effects or fairness certification.
