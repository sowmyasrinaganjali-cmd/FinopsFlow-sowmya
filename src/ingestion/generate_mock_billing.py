import csv
import random
from pathlib import Path
from datetime import datetime, timedelta

ROOT = Path(__file__).resolve().parents[2]

AWS_PATH = ROOT / "data" / "raw_data" / "aws_cur" / "aws_cur.csv"
AZURE_PATH = ROOT / "data" / "raw_data" / "azure_billing" / "azure_billing.csv"

AWS_PATH.parent.mkdir(parents=True, exist_ok=True)
AZURE_PATH.parent.mkdir(parents=True, exist_ok=True)

random.seed(42)

start_date = datetime(2026, 1, 1)

# ---------------- AWS CUR DATA ----------------

aws_columns = [
    "identity/LineItemId",
    "bill/PayerAccountId",
    "lineItem/UsageAccountId",
    "lineItem/UsageStartDate",
    "lineItem/UsageEndDate",
    "lineItem/ProductCode",
    "product/ProductName",
    "lineItem/UsageType",
    "lineItem/UnblendedCost",
    "lineItem/CurrencyCode",
    "lineItem/ResourceId"
]

aws_services = [
    ("AmazonEC2", "Elastic Compute Cloud"),
    ("AmazonS3", "Simple Storage Service"),
    ("AmazonRDS", "Relational Database Service"),
    ("AWSLambda", "Lambda")
]

with open(AWS_PATH, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=aws_columns)
    writer.writeheader()

    for i in range(10000):
        date = start_date + timedelta(days=random.randint(0, 180))
        code, product = random.choice(aws_services)

        writer.writerow({
            "identity/LineItemId": f"AWS-{i+1:06}",
            "bill/PayerAccountId": "100000000001",
            "lineItem/UsageAccountId": f"10000000{random.randint(1, 999):03}",
            "lineItem/UsageStartDate": date.isoformat(),
            "lineItem/UsageEndDate": (date + timedelta(hours=1)).isoformat(),
            "lineItem/ProductCode": code,
            "product/ProductName": product,
            "lineItem/UsageType": "MockUsage",
            "lineItem/UnblendedCost": round(random.uniform(0.1, 50), 4),
            "lineItem/CurrencyCode": "USD",
            "lineItem/ResourceId": f"aws-resource-{random.randint(1, 500)}"
        })

# ---------------- AZURE BILLING DATA ----------------

azure_columns = [
    "BillingAccountId",
    "SubscriptionId",
    "UsageDateTime",
    "ResourceGroup",
    "ResourceId",
    "ResourceName",
    "ServiceName",
    "MeterCategory",
    "Quantity",
    "UnitOfMeasure",
    "CostInBillingCurrency",
    "BillingCurrency"
]

azure_services = [
    ("Virtual Machines", "Compute"),
    ("Storage", "Storage"),
    ("Azure SQL Database", "Databases"),
    ("Azure Functions", "Compute")
]

with open(AZURE_PATH, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=azure_columns)
    writer.writeheader()

    for i in range(10000):
        date = start_date + timedelta(days=random.randint(0, 180))
        service, category = random.choice(azure_services)

        writer.writerow({
            "BillingAccountId": "AZ-100001",
            "SubscriptionId": f"sub-{random.randint(1, 999):03}",
            "UsageDateTime": date.isoformat(),
            "ResourceGroup": f"resource-group-{random.randint(1, 50)}",
            "ResourceId": f"azure-resource-{random.randint(1, 500)}",
            "ResourceName": f"resource-{i+1}",
            "ServiceName": service,
            "MeterCategory": category,
            "Quantity": round(random.uniform(1, 100), 2),
            "UnitOfMeasure": "Hours",
            "CostInBillingCurrency": round(random.uniform(0.1, 50), 4),
            "BillingCurrency": "USD"
        })

print("Mock billing datasets generated successfully!")
print("AWS CUR records: 10,000")
print("Azure billing records: 10,000")
print("AWS file:", AWS_PATH)
print("Azure file:", AZURE_PATH)