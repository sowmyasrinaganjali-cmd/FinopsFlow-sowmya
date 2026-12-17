-- FinOpsFlow: Cost Per Active User Analysis

WITH cloud_cost AS (
    SELECT
        SUM(EffectiveCost) AS total_cloud_cost
    FROM focus_billing
),

active_users AS (
    SELECT
        COUNT(DISTINCT UserID) AS total_active_users
    FROM app_events
)

SELECT
    total_cloud_cost,
    total_active_users,

    ROUND(
        total_cloud_cost / NULLIF(total_active_users, 0),
        2
    ) AS cost_per_active_user

FROM cloud_cost, active_users;