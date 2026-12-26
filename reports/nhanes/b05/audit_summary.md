# B05 — verified internal model validation

- Eligible complete PHQ-9 adults: 5,068; positive responses: 459.
- PSU-disjoint train/calibration/validation/test: 2372/837/934/925; test positives: 89.
- Selected on weighted validation AP: Random forest; locked threshold 0.12.
- Held-out weighted ROC-AUC 0.6195; AP 0.1730; positive-class F1 0.2253; precision 0.1715; recall 0.3281; Brier 0.0858.
- Held-out weighted prevalence baseline AP 0.0967.
- Passed source, scoring, disjointness, training-only preprocessing, weighted metric, and model serialization checks.
- Exploratory cross-sectional classification; test only five PSUs. No diagnosis, future prediction, external validation or representative performance claim. No participant data or model binary in aggregate archive.
