import sqlite3

# Connect to SQLite database (creates DB if not exists)
con = sqlite3.connect("emp.db")
cur = con.cursor()

# Create emp table
cur.execute("""
CREATE TABLE IF NOT EXISTS emp (
    empID INTEGER,
    empName TEXT,
    empDept TEXT,
    empPlace TEXT,
    empCost REAL
)
""")

# Open emp.csv and load data into DB
with open("emp.csv", "r") as f:
    for line in f:
        line = line.strip()

        if not line:
            continue

        data = line.split(",")

        cur.execute(
            "INSERT INTO emp VALUES (?, ?, ?, ?, ?)",
            (data[0], data[1], data[2], data[3], data[4])
        )

# Commit inserted records
con.commit()

# Interactive user input
dept = input("Enter Employee Department : ")

# Fetch matching records
cur.execute(
    "SELECT empName, empDept, empCost FROM emp WHERE empDept = ?",
    (dept,)
)

records = cur.fetchall()

# Create/open log file in append mode
log_file = open("r1.log", "a")

for row in records:
    empName, empDept, empCost = row

    # Write data with ':' separator
    log_file.write(f"{empName}:{empDept}:{empCost}\n")

# Close file and DB
log_file.close()
con.close()

print("Matching records written to r1.log")