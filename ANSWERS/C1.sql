WITH driver_stats AS (
    SELECT d.driver_id,
           d.name,
           d.city,
           d.referred_by,
           COUNT(*)    AS completed_rides,
           SUM(r.fare) AS total_fare
    FROM drivers d
    JOIN rides r ON r.driver_id = d.driver_id
    WHERE r.status = 'Completed'
    GROUP BY d.driver_id, d.name, d.city, d.referred_by
),
city_avg AS (
    SELECT city,
           AVG(total_fare) AS city_avg
    FROM driver_stats
    GROUP BY city
)
SELECT ds.name,
       ds.city,
       ds.total_fare,
       ROUND(ca.city_avg, 2) AS city_avg,
       ROUND((ds.total_fare - ca.city_avg) * 100.0 / ca.city_avg, 2) AS pct_above,
       COALESCE(ref.name, 'Direct') AS referred_by
FROM driver_stats ds
JOIN city_avg ca ON ca.city = ds.city
LEFT JOIN drivers ref ON ref.driver_id = ds.referred_by
WHERE ds.total_fare > ca.city_avg
ORDER BY pct_above DESC;
