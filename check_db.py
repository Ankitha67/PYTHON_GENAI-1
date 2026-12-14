import sqlite3

connection = sqlite3.connect(
    "python_genai/DAY5/emp.db"
)

cursor = connection.cursor()

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
)

tables = cursor.fetchall()

print("Database Tables:", tables)

for table in tables:
    print("\nTable:", table[0])

    cursor.execute(f'SELECT * FROM "{table[0]}"')

    for row in cursor.fetchall():
        print(row)

connection.close()