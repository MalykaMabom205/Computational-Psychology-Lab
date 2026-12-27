-- Audit counts only, NOT design-based prevalence estimates.
SELECT COUNT(*) records,COUNT(DISTINCT household_psu) households,COUNT(DISTINCT design_stratum) strata,
 SUM(eligible_3_17) primary_domain_n,SUM(eligible_6_17) sensitivity_domain_n FROM design_full;
SELECT o.condition,o.outcome_status,COUNT(*) n
 FROM condition_outcomes o JOIN design_full d USING(child_id)
 WHERE d.eligible_3_17=1 GROUP BY o.condition,o.outcome_status ORDER BY o.condition,o.outcome_status;
SELECT implicate,fpl_band,COUNT(*) n
 FROM poverty_categorized p JOIN design_full d USING(child_id)
 WHERE d.eligible_3_17=1 GROUP BY implicate,fpl_band ORDER BY implicate,fpl_band;
-- For actual inference in C03/C04: use design_full / analysis_full without dropping out-of-domain rows.
-- Join poverty_categorized using child_id AND fix implicate=1,2,...,6 separately; combine estimates and variances using Rubin's rules.
