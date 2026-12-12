-- FinOpsFlow: Initial Data Profiling

-- 1. Cloud Billing Analysis
SELECT
    COUNT(*) AS total_records,
    SUM(EffectiveCost) AS total_cloud_cost
FROM focus_billing;


-- 2. Application Activity Analysis
SELECT
    COUNT(*) AS total_events,
    COUNT(DISTINCT UserID) AS unique_users,
    MIN(EventDate) AS start_date,
    MAX(EventDate) AS end_date
FROM app_events;


-- 3. Daily Active Users
SELECT
    EventDate,
    COUNT(DISTINCT UserID) AS daily_active_users
FROM app_events
GROUP BY EventDate
ORDER BY EventDate;