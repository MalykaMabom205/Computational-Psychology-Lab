PRAGMA foreign_keys=ON;
CREATE TABLE depression_items (SEQN INTEGER PRIMARY KEY, "DPQ010" REAL, "DPQ020" REAL, "DPQ030" REAL, "DPQ040" REAL, "DPQ050" REAL, "DPQ060" REAL, "DPQ070" REAL, "DPQ080" REAL, "DPQ090" REAL, "DPQ100" REAL, FOREIGN KEY(SEQN) REFERENCES respondents(SEQN));

CREATE TABLE engineered_features (SEQN INTEGER PRIMARY KEY, "age_years" REAL, "age_group" TEXT, "sex_code" REAL, "race_ethnicity_code" REAL, "poverty_ratio" REAL, "education_code" REAL, "household_income_code" REAL, "weekday_sleep_hours_code" REAL, "weekend_sleep_hours_code" REAL, "sleep_trouble_reported" REAL, "vigorous_work" REAL, "vigorous_recreation" REAL, "moderate_recreation" REAL, "sedentary_minutes" REAL, "asthma_history" REAL, "arthritis_history" REAL, "coronary_heart_disease_history" REAL, "cancer_history" REAL, FOREIGN KEY(SEQN) REFERENCES respondents(SEQN));

CREATE TABLE medical_conditions (SEQN INTEGER PRIMARY KEY, "MCQ010" REAL, "MCQ160A" REAL, "MCQ160C" REAL, "MCQ220" REAL, FOREIGN KEY(SEQN) REFERENCES respondents(SEQN));

CREATE TABLE phq_outcomes(
 SEQN INTEGER PRIMARY KEY REFERENCES respondents(SEQN),
 phq_valid_n INTEGER NOT NULL CHECK(phq_valid_n BETWEEN 0 AND 9),
 phq9_score INTEGER CHECK(phq9_score BETWEEN 0 AND 27),
 phq9_band TEXT CHECK(phq9_band IN ('none_minimal','mild','moderate','moderately_severe','severe')),
 phq9_ge10 INTEGER CHECK(phq9_ge10 IN (0,1)),
 CHECK((phq_valid_n=9 AND phq9_score IS NOT NULL AND phq9_band IS NOT NULL AND phq9_ge10 IS NOT NULL)
 OR (phq_valid_n<9 AND phq9_score IS NULL AND phq9_band IS NULL AND phq9_ge10 IS NULL)),
 CHECK(phq9_score IS NULL OR phq9_ge10=CASE WHEN phq9_score>=10 THEN 1 ELSE 0 END),
 CHECK(phq9_score IS NULL OR phq9_band=CASE WHEN phq9_score<5 THEN 'none_minimal' WHEN phq9_score<10 THEN 'mild' WHEN phq9_score<15 THEN 'moderate' WHEN phq9_score<20 THEN 'moderately_severe' ELSE 'severe' END)
 );

CREATE TABLE physical_activity (SEQN INTEGER PRIMARY KEY, "PAQ605" REAL, "PAQ650" REAL, "PAQ665" REAL, "PAD680" REAL, FOREIGN KEY(SEQN) REFERENCES respondents(SEQN));

CREATE TABLE respondents (SEQN INTEGER PRIMARY KEY, "RIDAGEYR" REAL, "RIAGENDR" REAL, "RIDRETH3" REAL, "RIDSTATR" REAL, "DMDEDUC2" REAL, "INDHHIN2" REAL, "INDFMPIR" REAL, "WTINT2YR" REAL NOT NULL CHECK(WTINT2YR >= 0), "WTMEC2YR" REAL NOT NULL CHECK(WTMEC2YR >= 0), "SDMVSTRA" REAL, "SDMVPSU" REAL, "adult_mec" REAL NOT NULL CHECK(adult_mec IN (0,1)));

CREATE TABLE sleep (SEQN INTEGER PRIMARY KEY, "SLD012" REAL, "SLD013" REAL, "SLQ050" REAL, FOREIGN KEY(SEQN) REFERENCES respondents(SEQN));

CREATE INDEX idx_adult_mec ON respondents(adult_mec);

CREATE INDEX idx_respondent_design ON respondents(SDMVSTRA,SDMVPSU);

CREATE VIEW v_adult_mec_outcomes AS SELECT SEQN,phq_valid_n,phq9_score,phq9_band,phq9_ge10 FROM phq_outcomes;

CREATE VIEW v_adult_mec_predictors AS SELECT f.SEQN,f."age_years",f."sex_code",f."race_ethnicity_code",f."poverty_ratio",f."household_income_code",f."vigorous_work",f."vigorous_recreation",f."moderate_recreation",f."sedentary_minutes",f."asthma_history" FROM engineered_features f JOIN respondents d ON f.SEQN=d.SEQN WHERE d.adult_mec=1;

CREATE VIEW v_severity_summary AS SELECT phq9_band AS severity, COUNT(*) AS n FROM phq_outcomes WHERE phq9_score IS NOT NULL GROUP BY phq9_band;

CREATE VIEW v_survey_design AS SELECT SEQN,adult_mec,WTINT2YR,WTMEC2YR,SDMVSTRA,SDMVPSU FROM respondents;
