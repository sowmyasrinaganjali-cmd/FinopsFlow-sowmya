WITH cloud_cost AS (
    SELECT SUM(EffectiveCost) AS total_cost
    FROM {{ ref('stg_cloud_billing') }}
 ),
 
active_users AS (
    SELECT COUNT(DISTINCT UserID) AS total_users
     FROM {{ ref('stg_app_events') }}
 )
 
 SELECT
     total_cost,
     total_users,
     total_cost / NULLIF(total_users, 0) AS cost_per_active_user
 FROM cloud_cost
  CROSS JOIN active_users