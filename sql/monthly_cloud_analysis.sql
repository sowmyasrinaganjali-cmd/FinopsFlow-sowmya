

SELECT
DATE_TRUNC('month', CAST(ChargePeriodStart AS DATE)) AS billing_month,
ProviderName,
SUM(EffectiveCost) AS monthly_cloud_cost,
COUNT(\*) AS total_records

FROM focus_billing

GROUP BY
DATE_TRUNC('month', CAST(ChargePeriodStart AS DATE)),
ProviderName

ORDER BY
bill
