import mysql.connector
import json

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Aman@2004",
    database="studentdb1"
)

# Important for key-value format
cursor = db.cursor(dictionary=True)

# Fetch all students
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

# Convert to JSON
json_data = json.dumps(rows, indent=4, default=str)

print("\nStudents JSON Data:\n")
print(json_data)

# Save to file
with open("students.json", "w") as f:
    f.write(json_data)

print("\nJSON file created successfully!")

db.close()
