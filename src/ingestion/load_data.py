import duckdb
import os

# Project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

# Database location
DB_PATH = os.path.join(
    BASE_DIR, "database", "finopsflow.duckdb"
)

# Cleaned data location
DATA_DIR = os.path.join(BASE_DIR, "data", "cleaned")

# Connect to database
con = duckdb.connect(DB_PATH)

print("Connected to FinOpsFlow database!")

# Display cleaned files
print("\nAvailable cleaned datasets:")

for file in os.listdir(DATA_DIR):
    print(file)

con.close()