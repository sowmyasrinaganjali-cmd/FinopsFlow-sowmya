SELECT
    ProviderName,
    ServiceName,
    RegionName,
    SUM(EffectiveCost) AS total_effective_cost,
    SUM(ListCost) AS total_list_cost,
    COUNT(DISTINCT ResourceId) AS resource_count
FROM {{ ref('stg_cloud_billing') }}
GROUP BY
    ProviderName,
    ServiceName,
    RegionName