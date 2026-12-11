import duckdb
from pathlib import Path

# Project root directory
ROOT = Path(__file__).resolve().parents[2]

# Database path
DB_PATH = ROOT / "database" / "finopsflow.duckdb"

# Dataset paths
FOCUS_FILE = ROOT / "data" / "cleaned" / "focus_cleaned.csv"
APP_FILE = ROOT / "data" / "cleaned" / "app_events_cleaned.csv"

# Connect to DuckDB
con = duckdb.connect(str(DB_PATH))

print("Connected to FinOpsFlow database!")

# Load FOCUS billing data
con.execute("""
    CREATE OR REPLACE TABLE focus_billing AS
    SELECT * FROM read_csv_auto(?)
""", [str(FOCUS_FILE)])

print("FOCUS billing data loaded!")

# Load application events data
con.execute("""
    CREATE OR REPLACE TABLE app_events AS
    SELECT * FROM read_csv_auto(?)
""", [str(APP_FILE)])

print("Application events data loaded!")

# Display record counts
print("\nDatabase Record Counts:")

print("FOCUS billing:",
      con.execute("SELECT COUNT(*) FROM focus_billing").fetchone()[0])

print("Application events:",
      con.execute("SELECT COUNT(*) FROM app_events").fetchone()[0])

# Display tables
print("\nAvailable Tables:")
print(con.execute("SHOW TABLES").fetchall())

con.close()

print("\nData ingestion completed successfully!")