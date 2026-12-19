-- FinOpsFlow: Cloud Billing Staging Model

SELECT
    ProviderName,
    ServiceName,
    RegionName,
    ResourceId,
    EffectiveCost,
    ListCost,
    PricingCategory

FROM {{ source('finopsflow', 'focus_billing') }}