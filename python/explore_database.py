import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("data/raw/database.sqlite")
cursor = conn.cursor()

# Get all tables
cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type='table';
""")

tables = cursor.fetchall()

print("=" * 70)
print("DATABASE PROFILE")
print("=" * 70)

for table in tables:
    table_name = table[0]

    # Count rows
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    row_count = cursor.fetchone()[0]

    # Count columns
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = cursor.fetchall()

    print(f"\n📋 Table : {table_name}")
    print(f"   Rows    : {row_count}")
    print(f"   Columns : {len(columns)}")

conn.close()