import duckdb
import os

# Get project root directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

# Create database folder
DB_DIR = os.path.join(BASE_DIR, "database")

os.makedirs(DB_DIR, exist_ok=True)

# Database path
DB_PATH = os.path.join(DB_DIR, "finopsflow.duckdb")

# Connect to DuckDB
connection = duckdb.connect(DB_PATH)

print("DuckDB connected successfully!")

# Check database version
version = connection.execute(
    "SELECT version()"
).fetchone()

print("DuckDB Version:", version[0])

connection.close()

print("Database setup completed!")