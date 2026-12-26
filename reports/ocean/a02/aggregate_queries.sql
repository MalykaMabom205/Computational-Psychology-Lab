SELECT trait, COUNT(strict_mean) AS n, AVG(strict_mean) AS mean,
 COUNT(relaxed_mean) AS relaxed_n, AVG(relaxed_mean) AS relaxed_mean
FROM trait_scores GROUP BY trait ORDER BY trait;