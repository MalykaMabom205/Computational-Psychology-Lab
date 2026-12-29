SELECT * FROM v_site_quality;
SELECT status,COUNT(*) AS n FROM participant GROUP BY status;
SELECT COUNT(*) AS known_outcome_n FROM v_known_outcomes;
SELECT COUNT(*) AS retained_feature_n FROM v_baseline_features;
