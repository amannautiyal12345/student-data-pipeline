import mysql.connector

#  Connect Python to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Aman@2004",
    database="studentdb1"
)

cursor = db.cursor()

#  Student data 
students = [
    (101, "2002-05-14", "10", "Python, SQL", 23),
    (102, "2001-09-22", "12", "Java, Spring", 24),
    (103, "2003-01-10", "11", "Python, ML", 23),
    (104, "2000-12-05", "12", "C++, DSA", 25)
]

#  INSERT data into database
sql = """
INSERT INTO students
(StudentID, DOB, Standard, Skills, Age)
VALUES (%s, %s, %s, %s, %s)
"""

cursor.executemany(sql, students)
db.commit()

print(" Students saved in database")

# -----------------------------------

# READ data from database
cursor.execute("SELECT * FROM students")

print("\n Student Table")
for row in cursor.fetchall():
    print(row)

# -----------------------------------

# UPDATE and DELETE

# Update grade
cursor.execute(
    "UPDATE students SET Standard='11' WHERE StudentID=102"
)
db.commit()
print("\n Student grade updated")

# Delete student
cursor.execute(
    "DELETE FROM students WHERE StudentID=104"
)
db.commit()
print(" Student deleted")

# -----------------------------------

# READ again to check result
cursor.execute("SELECT * FROM students")

print("\n Final Student Table")
for row in cursor.fetchall():
    print(row)

# -----------------------------------

# Close database
db.close()
print("\nDatabase closed")





