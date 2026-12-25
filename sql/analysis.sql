-- Q1: Which reasons drive the most refund tickets?
SELECT reason, COUNT(*) AS tickets, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM refunds),1) AS pct,
       ROUND(AVG(resolution_hours),1) AS avg_hours
FROM refunds GROUP BY reason ORDER BY tickets DESC;

-- Q2: Do slow resolutions lead to repeat contact?
SELECT CASE WHEN resolution_hours>24 THEN 'Over 24h' ELSE '24h or less' END AS speed,
       COUNT(*) AS tickets, ROUND(100.0*AVG(contacted_again),1) AS repeat_pct
FROM refunds GROUP BY speed;

-- Q3: How many tickets are low risk (amount <= 200 and fewer than 3 past refunds)?
SELECT COUNT(*) AS eligible,
       ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM refunds),1) AS pct,
       ROUND(100.0*AVG(approved),1) AS approval_pct
FROM refunds WHERE amount<=200 AND past_refunds_90d<3;
