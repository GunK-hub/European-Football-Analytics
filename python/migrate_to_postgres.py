import sqlite3
import psycopg2
import pandas as pd
from sqlalchemy import create_engine

print("=" * 60)
print("FOOTBALL ANALYTICS ETL")
print("=" * 60)

# -----------------------------------
# Connect to SQLite
# -----------------------------------

sqlite_conn = sqlite3.connect("data/raw/database.sqlite")
print("✅ Connected to SQLite")

# -----------------------------------
# Connect to PostgreSQL
# -----------------------------------

postgres_conn = psycopg2.connect(
    host="localhost",
    database="football_analytics",
    user="postgres",
    password="GUNWANT45",      # Replace if your password is different
    port="5432"
)

print("✅ Connected to PostgreSQL")

# -----------------------------------
# Create SQLAlchemy Engine
# -----------------------------------

engine = create_engine(
    "postgresql+psycopg2://postgres:GUNWANT45@localhost:5432/football_analytics"
)

# -----------------------------------
# Get all table names
# -----------------------------------

tables = pd.read_sql("""
SELECT name
FROM sqlite_master
WHERE type='table';
""", sqlite_conn)

print("\nStarting migration...\n")

# -----------------------------------
# Migrate each table
# -----------------------------------

for table in tables["name"]:

    # Skip SQLite internal table
    if table == "sqlite_sequence":
        continue

    print("=" * 50)
    print(f"Reading table: {table}")

    # Read table from SQLite
    df = pd.read_sql(f"SELECT * FROM {table}", sqlite_conn)

    print(f"Rows    : {len(df)}")
    print(f"Columns : {len(df.columns)}")

    # Write to PostgreSQL
    df.to_sql(
        name=table.lower(),
        con=engine,
        if_exists="replace",
        index=False,
        method="multi"
    )

    print(f"✅ {table} migrated successfully!\n")

print("=" * 60)
print("🎉 ALL TABLES MIGRATED SUCCESSFULLY!")
print("=" * 60)

# -----------------------------------
# Close Connections
# -----------------------------------

sqlite_conn.close()
postgres_conn.close()
engine.dispose()

print("✅ Connections closed.")