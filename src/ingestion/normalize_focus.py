import duckdb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DB_PATH = ROOT / "database" / "finopsflow.duckdb"
OUTPUT_DIR = ROOT / "data" / "parquet"

con = duckdb.connect(str(DB_PATH))

print("Starting FOCUS normalization...")

# AWS TO COMMON FOCUS SCHEMA

con.execute("""
CREATE OR REPLACE TABLE aws_focus AS

SELECT
    'AWS' AS ProviderName,
    "lineItem/UsageStartDate" AS ChargePeriodStart,
    "lineItem/UsageEndDate" AS ChargePeriodEnd,
    "lineItem/UsageAccountId" AS SubAccountId,
    "product/ProductName" AS ServiceName,
    "lineItem/ResourceId" AS ResourceId,
    "lineItem/UnblendedCost" AS EffectiveCost,
    "lineItem/CurrencyCode" AS BillingCurrency

FROM aws_cur_raw
""")

print("AWS normalization completed!")

# AZURE TO COMMON FOCUS SCHEMA

con.execute("""
CREATE OR REPLACE TABLE azure_focus AS

SELECT
    'Azure' AS ProviderName,
    UsageDateTime AS ChargePeriodStart,
    UsageDateTime AS ChargePeriodEnd,
    SubscriptionId AS SubAccountId,
    ServiceName,
    ResourceId,
    CostInBillingCurrency AS EffectiveCost,
    BillingCurrency

FROM azure_billing_raw
""")

print("Azure normalization completed!")

# COMBINE BOTH PROVIDERS

con.execute("""
CREATE OR REPLACE TABLE unified_billing AS

SELECT * FROM aws_focus

UNION ALL

SELECT * FROM azure_focus
""")

# EXPORT NORMALIZED DATA

con.execute("""
COPY unified_billing
TO ?
(FORMAT PARQUET)
""", [str(OUTPUT_DIR / "unified_billing.parquet")])

# VERIFICATION

print("\nNORMALIZATION RESULTS")

print("AWS records:",
      con.execute("SELECT COUNT(*) FROM aws_focus").fetchone()[0])

print("Azure records:",
      con.execute("SELECT COUNT(*) FROM azure_focus").fetchone()[0])

print("Unified records:",
      con.execute("SELECT COUNT(*) FROM unified_billing").fetchone()[0])

print("\nUNIFIED FOCUS SCHEMA")

print(con.execute("DESCRIBE unified_billing").fetchdf())

print("\nPROVIDER SUMMARY")

print(con.execute("""
    SELECT ProviderName,
           COUNT(*) AS TotalRecords,
           SUM(EffectiveCost) AS TotalCost
    FROM unified_billing
    GROUP BY ProviderName
""").fetchdf())

con.close()

print("\nFOCUS NORMALIZATION COMPLETED!")