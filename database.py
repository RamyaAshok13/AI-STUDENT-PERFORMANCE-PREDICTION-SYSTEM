import sqlite3

# Create database connection
connection = sqlite3.connect("student_predictions.db")

cursor = connection.cursor()

# Create prediction table
cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    department TEXT,
    grade TEXT,
    percentage TEXT,
    result TEXT,
    risk TEXT,
    recommendation TEXT
)
""")

connection.commit()
connection.close()

print("Database created successfully!")