import duckdb
from pathlib import Path

# Project root
ROOT = Path(__file__).resolve().parents[2]

# Connect to database
DB_PATH = ROOT / "database" / "finopsflow.duckdb"
con = duckdb.connect(str(DB_PATH))

# Output directory
OUTPUT_DIR = ROOT / "data" / "parquet"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Convert FOCUS billing table
con.execute("""
    COPY focus_billing
    TO ?
    (FORMAT PARQUET)
""", [str(OUTPUT_DIR / "focus_billing.parquet")])

print("FOCUS billing converted successfully!")

# Convert application events table
con.execute("""
    COPY app_events
    TO ?
    (FORMAT PARQUET)
""", [str(OUTPUT_DIR / "app_events.parquet")])

print("Application events converted successfully!")

con.close()

print("Parquet conversion completed!")