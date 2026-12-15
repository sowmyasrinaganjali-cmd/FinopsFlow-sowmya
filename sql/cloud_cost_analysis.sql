-- FinOpsFlow: Cloud Expenditure Analysis

SELECT
    ProviderName,
    COUNT(*) AS total_records,
    SUM(EffectiveCost) AS total_cloud_cost

FROM focus_billing

GROUP BY ProviderName

ORDER BY total_cloud_cost DESC;