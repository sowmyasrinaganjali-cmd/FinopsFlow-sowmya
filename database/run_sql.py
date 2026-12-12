import duckdb

# Connect to our database
con = duckdb.connect("database/finopsflow.duckdb")

# Read SQL file
with open("sql/01_data_profiling.sql", "r") as file:
    sql_queries = file.read()

# Execute each SQL query
queries = sql_queries.split(";")

for query in queries:
    if query.strip():
        result = con.execute(query).fetchdf()
        print("\nQuery Result:")
        print(result.to_string(index=False))

# Close connection
con.close()

print("\nSQL execution completed successfully!")