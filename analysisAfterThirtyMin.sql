WITH pairs AS (
    SELECT
        bikes_available AS value_now,
        LEAD(bikes_available, 6) OVER (PARTITION BY station_id ORDER BY last_updated) AS value_later,
        LEAD(last_updated, 6) OVER (PARTITION BY station_id ORDER BY last_updated) - last_updated AS time_passed
    FROM readings
    WHERE status = 'IN_SERVICE'
)

SELECT
    COUNT(*) AS times_seen,
    ROUND(100.0 * COUNT(*) FILTER (WHERE value_later > 0) / COUNT(*), 1) AS percent
FROM pairs
WHERE value_now = 2
  AND time_passed BETWEEN INTERVAL '29 minutes' AND INTERVAL '31 minutes';
