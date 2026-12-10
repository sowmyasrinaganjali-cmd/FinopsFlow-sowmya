import pandas as pd
import os

# Load datasets
focus_df = pd.read_csv("data/focus_sample_10000.csv")
events_df = pd.read_csv("data/app_events_51k.csv")

print("DATA CLEANING STARTED")

# 1. Remove exact duplicate rows
focus_df = focus_df.drop_duplicates()
events_df = events_df.drop_duplicates()

# 2. Handle date columns in FOCUS
date_columns = [
    "BillingPeriodStart",
    "BillingPeriodEnd",
    "ChargePeriodStart",
    "ChargePeriodEnd"
]

for col in date_columns:
    if col in focus_df.columns:
        focus_df[col] = pd.to_datetime(
            focus_df[col], errors="coerce", utc=True
        )

# 3. Convert EventDate into date format
events_df["EventDate"] = pd.to_datetime(
    events_df["EventDate"], errors="coerce"
)

# 4. Check missing values
print("\nFOCUS Missing Values:")
print(focus_df.isnull().sum())

print("\nAPP EVENTS Missing Values:")
print(events_df.isnull().sum())

# 5. Create output folder
os.makedirs("data/cleaned", exist_ok=True)

# 6. Save cleaned datasets
focus_df.to_csv("data/cleaned/focus_cleaned.csv", index=False)
events_df.to_csv("data/cleaned/app_events_cleaned.csv", index=False)

print("\nCleaning Completed Successfully!")
print("Cleaned datasets saved in data/cleaned/")