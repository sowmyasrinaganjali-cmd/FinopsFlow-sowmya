import pandas as pd

# Load FOCUS billing dataset
focus_df = pd.read_csv("data/focus_sample_10000.csv")

# Load App Events dataset
events_df = pd.read_csv("data/app_events_51k.csv")

# Inspect FOCUS dataset
print("\n===== FOCUS DATASET =====")

print("\nFirst 5 Rows:")
print(focus_df.head())

print("\nDataset Shape:")
print(focus_df.shape)

print("\nColumn Names:")
print(focus_df.columns.tolist())

print("\nDataset Information:")
print(focus_df.info())

print("\nMissing Values:")
print(focus_df.isnull().sum())

print("\nDuplicate Rows:")
print(focus_df.duplicated().sum())


# Inspect App Events dataset
print("\n===== APP EVENTS DATASET =====")

print("\nFirst 5 Rows:")
print(events_df.head())

print("\nDataset Shape:")
print(events_df.shape)

print("\nColumn Names:")
print(events_df.columns.tolist())

print("\nMissing Values:")
print(events_df.isnull().sum())

print("\nDuplicate Rows:")
print(events_df.duplicated().sum())