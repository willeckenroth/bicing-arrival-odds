WITH pairs AS (
    SELECT
        bikes_available AS bikes_now,
        LEAD(bikes_available, 2) OVER (PARTITION BY station_id ORDER BY last_updated) AS bikes_later,
        LEAD(last_updated, 2) OVER (PARTITION BY station_id ORDER BY last_updated) - last_updated AS time_passed
    FROM readings
    WHERE status = 'IN_SERVICE'
)

SELECT
    COUNT(*) AS times_seen,
    ROUND(100.0 * COUNT(*) FILTER (WHERE bikes_later > 0) / COUNT(*), 1) AS percent_with_a_bike
FROM pairs
WHERE bikes_now = 2
  AND time_passed BETWEEN INTERVAL '9 minutes' AND INTERVAL '11 minutes';