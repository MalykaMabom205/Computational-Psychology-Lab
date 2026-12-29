
PRAGMA foreign_keys=ON;
CREATE TABLE institution(institution TEXT PRIMARY KEY);
CREATE TABLE site(site TEXT PRIMARY KEY, institution TEXT NOT NULL REFERENCES institution(institution));
CREATE TABLE participant(site TEXT NOT NULL REFERENCES site(site), pid TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ('retained','quarantined')), PRIMARY KEY(site,pid));
CREATE TABLE scan_inventory(site TEXT NOT NULL,pid TEXT NOT NULL,
  t1w_files INTEGER NOT NULL CHECK(t1w_files>=0),bold_files INTEGER NOT NULL CHECK(bold_files>=0),
  PRIMARY KEY(site,pid),FOREIGN KEY(site,pid) REFERENCES participant(site,pid));
CREATE TABLE phenotype(site TEXT NOT NULL,pid TEXT NOT NULL,age_years REAL CHECK(age_years>=0 AND age_years<120),
  recorded_sex TEXT CHECK(recorded_sex IN ('female','male')),age_band TEXT CHECK(age_band IN ('under_12','12_to_17','18_plus')),
  hand_category TEXT CHECK(hand_category IN ('left','right','ambidextrous')), hand_numeric REAL CHECK(hand_numeric BETWEEN -1 AND 1),
  hand_state TEXT NOT NULL CHECK(hand_state IN ('categorical','numeric_source_scale','field_absent','blank','not_available','pending','sentinel_-999')),
  legacy_present INTEGER NOT NULL CHECK(legacy_present IN (0,1)), named_test_flag INTEGER NOT NULL CHECK(named_test_flag IN (0,1) AND named_test_flag<=legacy_present),
  CHECK(hand_category IS NULL OR hand_numeric IS NULL),PRIMARY KEY(site,pid),FOREIGN KEY(site,pid) REFERENCES participant(site,pid));
CREATE TABLE outcome(site TEXT NOT NULL,pid TEXT NOT NULL,
  dx_subtype TEXT CHECK(dx_subtype IN ('control','combined','hyperactive_impulsive','inattentive')),
  dx_binary INTEGER CHECK(dx_binary IN (0,1)),
  CHECK((dx_subtype IS NULL AND dx_binary IS NULL) OR (dx_subtype IS NOT NULL AND dx_binary IS NOT NULL AND
    ((dx_subtype='control' AND dx_binary=0) OR (dx_subtype<>'control' AND dx_binary=1)))),
  PRIMARY KEY(site,pid),FOREIGN KEY(site,pid) REFERENCES phenotype(site,pid));
CREATE TABLE source_field(site TEXT NOT NULL,pid TEXT NOT NULL,field TEXT NOT NULL,raw_token TEXT,
  value_state TEXT NOT NULL CHECK(value_state IN ('present','field_absent','blank','not_available','pending','sentinel_-999')),
  PRIMARY KEY(site,pid,field),FOREIGN KEY(site,pid) REFERENCES phenotype(site,pid));
CREATE TABLE source_provenance(source TEXT PRIMARY KEY,sha256 TEXT NOT NULL CHECK(length(sha256)=64),bytes INTEGER NOT NULL,rows INTEGER NOT NULL);
CREATE TABLE listing_provenance(site TEXT PRIMARY KEY REFERENCES site(site),sha256 TEXT NOT NULL CHECK(length(sha256)=64),listed_objects INTEGER NOT NULL);
CREATE TRIGGER phenotype_retained BEFORE INSERT ON phenotype WHEN
  (SELECT status FROM participant WHERE site=NEW.site AND pid=NEW.pid)<>'retained'
  BEGIN SELECT RAISE(ABORT,'quarantined participant'); END;
CREATE VIEW v_integration AS SELECT p.site,p.pid,s.institution,p.status,i.t1w_files,i.bold_files,
  f.age_years,f.recorded_sex,f.age_band,f.hand_category,f.hand_numeric,f.hand_state,f.legacy_present,f.named_test_flag,o.dx_subtype,o.dx_binary
  FROM participant p JOIN site s USING(site) JOIN scan_inventory i USING(site,pid)
  LEFT JOIN phenotype f USING(site,pid) LEFT JOIN outcome o USING(site,pid);
CREATE VIEW v_baseline_features AS SELECT site,pid,age_years,recorded_sex FROM phenotype;
CREATE VIEW v_known_outcomes AS SELECT site,pid,dx_binary FROM outcome WHERE dx_binary IS NOT NULL;
CREATE VIEW v_site_quality AS SELECT site,COUNT(*) AS inventory_n,SUM(status='retained') AS retained_n,
  SUM(t1w_files>0) AS structural_n, SUM(bold_files>0) AS bold_n FROM v_integration GROUP BY site;
