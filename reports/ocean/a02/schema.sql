PRAGMA foreign_keys=ON;
CREATE TABLE respondents (
 respondent_id INTEGER PRIMARY KEY,
 race TEXT, age TEXT, engnat TEXT, gender TEXT, hand TEXT, source TEXT, country TEXT,
 constant_response INTEGER NOT NULL CHECK(constant_response IN (0,1))
);
CREATE TABLE items (
 item_id TEXT PRIMARY KEY,
 trait TEXT NOT NULL CHECK(trait IN ('O','C','E','A','N')),
 reverse_scored INTEGER NOT NULL CHECK(reverse_scored IN (0,1))
);
CREATE TABLE responses (
 respondent_id INTEGER NOT NULL REFERENCES respondents(respondent_id),
 item_id TEXT NOT NULL REFERENCES items(item_id),
 response_value INTEGER CHECK(response_value BETWEEN 1 AND 5),
 status TEXT NOT NULL CHECK(status IN ('valid','zero_missing','blank','invalid')),
 CHECK((status='valid' AND response_value IS NOT NULL) OR (status<>'valid' AND response_value IS NULL)),
 PRIMARY KEY(respondent_id,item_id)
);
CREATE INDEX responses_item_idx ON responses(item_id);
CREATE VIEW trait_scores AS
WITH result AS (
 SELECT r.respondent_id,i.trait,COUNT(r.response_value) AS valid_n,
 AVG(CASE WHEN i.reverse_scored=1 THEN 6-r.response_value ELSE r.response_value END) AS score_mean
 FROM responses r JOIN items i ON i.item_id=r.item_id
 GROUP BY r.respondent_id,i.trait
)
SELECT respondent_id,trait,valid_n,
 CASE WHEN valid_n=10 THEN score_mean END AS strict_mean,
 CASE WHEN valid_n>=8 THEN score_mean END AS relaxed_mean,
 CASE WHEN valid_n=10 THEN score_mean*10 END AS strict_sum
FROM result;
