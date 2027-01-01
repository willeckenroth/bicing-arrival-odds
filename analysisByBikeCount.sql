WITH pairs AS (
    SELECT
        bikes_available AS value_now,
        LEAD(bikes_available, 2) OVER (PARTITION BY station_id ORDER BY last_updated) AS value_later,
        LEAD(last_updated, 2) OVER (PARTITION BY station_id ORDER BY last_updated) - last_updated AS time_passed
    FROM readings
    WHERE status = 'IN_SERVICE'
)

SELECT
    value_now,
    COUNT(*) AS times_seen,
    ROUND(100.0 * COUNT(*) FILTER (WHERE value_later > 0) / COUNT(*), 1) AS percent
FROM pairs
WHERE value_now BETWEEN 0 AND 5
  AND time_passed BETWEEN INTERVAL '9 minutes' AND INTERVAL '11 minutes'
GROUP BY value_now
ORDER BY value_now;
