WITH counts AS (
 SELECT phq9_band AS severity, COUNT(*) AS n
 FROM phq_outcomes WHERE phq9_score IS NOT NULL GROUP BY phq9_band
)
SELECT severity,n,ROUND(100.0*n/SUM(n) OVER(),4) AS pct_complete_unweighted FROM counts
ORDER BY CASE severity WHEN 'none_minimal' THEN 1 WHEN 'mild' THEN 2 WHEN 'moderate' THEN 3 WHEN 'moderately_severe' THEN 4 ELSE 5 END;
