import duckdb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DB_PATH = ROOT / "database" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH))

print("CONNECTED TO FINOPSFLOW DATABASE")

# Display all columns
print("\nFOCUS BILLING TABLE STRUCTURE:")

columns = con.execute("""
    DESCRIBE focus_billing
""").fetchdf()

print(columns)

# Check total records
total_records = con.execute("""
    SELECT COUNT(*) FROM focus_billing
""").fetchone()[0]

print("\nTotal billing records:", total_records)

# Check missing values
print("\nNULL VALUE CHECK:")

null_counts = con.execute("""
    SELECT
        COUNT(*) FILTER (WHERE EffectiveCost IS NULL)
        AS missing_effective_cost
    FROM focus_billing
""").fetchdf()

print(null_counts)

con.close()

print("\nFOCUS VALIDATION CHECK COMPLETED")