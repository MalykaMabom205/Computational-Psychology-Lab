PRAGMA foreign_keys=ON;
CREATE TABLE child (
 child_id INTEGER PRIMARY KEY,
 household_psu TEXT NOT NULL UNIQUE CHECK(length(household_psu)>0),
 age INTEGER NOT NULL CHECK(age BETWEEN 0 AND 17)
);
CREATE TABLE survey_design (
 child_id INTEGER PRIMARY KEY REFERENCES child(child_id),
 state_fips TEXT NOT NULL,
 sampling_stratum TEXT NOT NULL CHECK(sampling_stratum IN ('1','2A')),
 fwc REAL NOT NULL CHECK(fwc>0)
);
CREATE TABLE demographics (
 child_id INTEGER PRIMARY KEY REFERENCES child(child_id),
 sex INTEGER NOT NULL CHECK(sex IN (1,2)),
 race INTEGER NOT NULL CHECK(race IN (1,2,3,4,5,7)),
 hispanic INTEGER NOT NULL CHECK(hispanic IN (1,2)),
 sex_imputed INTEGER NOT NULL CHECK(sex_imputed IN (0,1)),
 race_imputed INTEGER NOT NULL CHECK(race_imputed IN (0,1)),
 hispanic_imputed INTEGER NOT NULL CHECK(hispanic_imputed IN (0,1)),
 education INTEGER NOT NULL CHECK(education BETWEEN 1 AND 4),
 poverty_imputed INTEGER NOT NULL CHECK(poverty_imputed IN (0,1))
);
CREATE TABLE poverty_implicate (
 child_id INTEGER NOT NULL REFERENCES child(child_id),
 implicate INTEGER NOT NULL CHECK(implicate BETWEEN 1 AND 6),
 fpl INTEGER NOT NULL CHECK(fpl BETWEEN 50 AND 400),
 PRIMARY KEY(child_id,implicate)
);
CREATE TABLE item (
 variable TEXT PRIMARY KEY, domain TEXT NOT NULL, description TEXT NOT NULL
);
CREATE TABLE allowed_response (
 variable TEXT NOT NULL REFERENCES item(variable), token TEXT NOT NULL,
 PRIMARY KEY(variable,token)
);
CREATE TABLE response (
 child_id INTEGER NOT NULL REFERENCES child(child_id),
 variable TEXT NOT NULL,
 token TEXT NOT NULL,
 PRIMARY KEY(child_id,variable),
 FOREIGN KEY(variable,token) REFERENCES allowed_response(variable,token)
);
CREATE INDEX response_variable_idx ON response(variable,token);
CREATE VIEW design_full AS
 SELECT c.child_id,c.household_psu,c.age,d.state_fips,d.sampling_stratum,
 d.state_fips||':'||d.sampling_stratum AS design_stratum,d.fwc,
 (c.age BETWEEN 3 AND 17) AS eligible_3_17,(c.age BETWEEN 6 AND 17) AS eligible_6_17
 FROM child c JOIN survey_design d USING(child_id);
CREATE VIEW condition_pairs AS
 SELECT child_id,substr(variable,4,2) AS condition_code,
 MAX(CASE WHEN substr(variable,-1)='A' THEN token END) AS ever_token,
 MAX(CASE WHEN substr(variable,-1)='B' THEN token END) AS current_token
 FROM response WHERE variable IN ('K2Q31A','K2Q31B','K2Q32A','K2Q32B','K2Q33A','K2Q33B')
 GROUP BY child_id,substr(variable,4,2);
CREATE VIEW condition_outcomes AS
 SELECT child_id, CASE condition_code WHEN '31' THEN 'ADHD' WHEN '32' THEN 'Depression' WHEN '33' THEN 'Anxiety' END AS condition,
 CASE WHEN ever_token='2' AND current_token='.l' THEN 'never'
      WHEN ever_token='1' AND current_token='2' THEN 'past_only'
      WHEN ever_token='1' AND current_token='1' THEN 'current'
      ELSE 'unknown' END AS outcome_status,
 CASE WHEN ever_token='2' AND current_token='.l' THEN 0
      WHEN ever_token='1' AND current_token='2' THEN 0
      WHEN ever_token='1' AND current_token='1' THEN 1
      ELSE NULL END AS current_flag
 FROM condition_pairs;
CREATE VIEW child_outcomes AS
 SELECT child_id,
 MAX(CASE WHEN condition='ADHD' THEN current_flag END) AS adhd,
 MAX(CASE WHEN condition='Depression' THEN current_flag END) AS depression,
 MAX(CASE WHEN condition='Anxiety' THEN current_flag END) AS anxiety,
 CASE WHEN SUM(current_flag)>0 THEN 1 WHEN COUNT(current_flag)=3 THEN 0 ELSE NULL END AS any_current,
 CASE WHEN COUNT(current_flag)=3 THEN SUM(current_flag) ELSE NULL END AS known_count
 FROM condition_outcomes GROUP BY child_id;
CREATE VIEW poverty_categorized AS
 SELECT child_id,implicate,fpl,
 CASE WHEN fpl<100 THEN '<100' WHEN fpl<200 THEN '100-199' WHEN fpl<400 THEN '200-399' ELSE '400+' END AS fpl_band
 FROM poverty_implicate;
-- Keep all full-design rows when constructing survey domains; select ONE implicate per analysis.
CREATE VIEW analysis_full AS
 SELECT d.*, g.sex,g.race,g.hispanic,g.education,g.sex_imputed,g.race_imputed,g.hispanic_imputed,g.poverty_imputed,
 o.adhd,o.depression,o.anxiety,o.any_current,o.known_count
 FROM design_full d JOIN demographics g USING(child_id) JOIN child_outcomes o USING(child_id);
