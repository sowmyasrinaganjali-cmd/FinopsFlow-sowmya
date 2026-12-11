import duckdb
from pathlib import Path

# Project paths
ROOT = Path(__file__).resolve().parents[2]

DB_PATH = ROOT / "database" / "finopsflow.duckdb"

AWS_FILE = ROOT / "data" / "raw_data" / "aws_cur" / "aws_cur.csv"
AZURE_FILE = ROOT / "data" / "raw_data" / "azure_billing" / "azure_billing.csv"

OUTPUT_DIR = ROOT / "data" / "parquet"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Connect to DuckDB
con = duckdb.connect(str(DB_PATH))

print("Connected to FinOpsFlow database!")

# ---------------- AWS INGESTION ----------------

con.execute("""
    CREATE OR REPLACE TABLE aws_cur_raw AS
    SELECT *
    FROM read_csv_auto(?)
""", [str(AWS_FILE)])

aws_count = con.execute(
    "SELECT COUNT(*) FROM aws_cur_raw"
).fetchone()[0]

print("AWS billing data loaded:", aws_count)

con.execute("""
    COPY aws_cur_raw
    TO ?
    (FORMAT PARQUET)
""", [str(OUTPUT_DIR / "aws_cur.parquet")])

print("AWS Parquet file created!")

# ---------------- AZURE INGESTION ----------------

con.execute("""
    CREATE OR REPLACE TABLE azure_billing_raw AS
    SELECT *
    FROM read_csv_auto(?)
""", [str(AZURE_FILE)])

azure_count = con.execute(
    "SELECT COUNT(*) FROM azure_billing_raw"
).fetchone()[0]

print("Azure billing data loaded:", azure_count)

con.execute("""
    COPY azure_billing_raw
    TO ?
    (FORMAT PARQUET)
""", [str(OUTPUT_DIR / "azure_billing.parquet")])

print("Azure Parquet file created!")

# ---------------- VERIFICATION ----------------

print("\nDATABASE TABLES:")
print(con.execute("SHOW TABLES").fetchall())

print("\nINGESTION SUMMARY")
print("AWS records:", aws_count)
print("Azure records:", azure_count)
print("Total records:", aws_count + azure_count)

con.close()

print("\nAWS and Azure ingestion completed successfully!")