

SELECT
    EventDate,
    UserID,
    Product

FROM {{ source('finopsflow', 'app_events') }}