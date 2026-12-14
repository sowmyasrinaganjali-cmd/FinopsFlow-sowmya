-- FinOpsFlow: Daily Active Users Analysis

SELECT
    CAST(EventDate AS DATE) AS activity_date,
    COUNT(DISTINCT UserID) AS daily_active_users

FROM app_events

GROUP BY CAST(EventDate AS DATE)

ORDER BY activity_date;