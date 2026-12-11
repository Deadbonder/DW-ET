WITH rider_spend AS (
    SELECT rider,
           COUNT(*)  AS rides,
           SUM(fare) AS spend
    FROM rides
    WHERE status = 'Completed'
    GROUP BY rider
)
SELECT rider,
       rides,
       spend,
       CASE
           WHEN spend >= 800 THEN 'Premium'
           WHEN spend >= 400 THEN 'Regular'
           ELSE 'Low'
       END AS segment
FROM rider_spend
ORDER BY rider;

WITH rider_spend AS (
    SELECT rider,
           SUM(fare) AS spend
    FROM rides
    WHERE status = 'Completed'
    GROUP BY rider
),
segments AS (
    SELECT rider,
           spend,
           CASE
               WHEN spend >= 800 THEN 'Premium'
               WHEN spend >= 400 THEN 'Regular'
               ELSE 'Low'
           END AS segment
    FROM rider_spend
)
SELECT segment,
       COUNT(*)   AS riders,
       SUM(spend) AS total_spend
FROM segments
GROUP BY segment
ORDER BY total_spend DESC;

SELECT COALESCE(status, 'Unknown') AS status,
       COUNT(*) AS rides
FROM rides
GROUP BY COALESCE(status, 'Unknown')
ORDER BY rides DESC;

SELECT d.name,
       COUNT(*) AS total_rides,
       SUM(CASE WHEN r.status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled,
       ROUND(SUM(CASE WHEN r.status = 'Cancelled' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS cancel_pct
FROM drivers d
JOIN rides r ON r.driver_id = d.driver_id
GROUP BY d.driver_id, d.name
HAVING SUM(CASE WHEN r.status = 'Cancelled' THEN 1 ELSE 0 END) > 0
ORDER BY cancel_pct DESC;
