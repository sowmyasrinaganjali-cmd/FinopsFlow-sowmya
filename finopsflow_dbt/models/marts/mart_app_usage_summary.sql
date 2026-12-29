SELECT
    EventDate,
    Product,
    COUNT(DISTINCT UserID) AS active_users
FROM {{ ref('stg_app_events') }}
GROUP BY
    EventDate,
    Product