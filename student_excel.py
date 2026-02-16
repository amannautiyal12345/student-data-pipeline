import pandas as pd
from datetime import datetime

# ---------------------------------------------
# Step 1: Create student data
# ---------------------------------------------
# Each dictionary represents one student record
student_data = {
    "StudentID": [101, 102, 103, 104],
    "DOB": ["2002-05-14", "2001-09-22", "2003-01-10", "2000-12-05"],
   "Standard": ["10", "12", "11", "12"],
    "Skills": ["Python, SQL", "Java, Spring", "Python, ML", "C++, DSA"]
}

# Convert dictionary to DataFrame
df = pd.DataFrame(student_data)

# ---------------------------------------------
# Step 2: Write data to Excel file
# ---------------------------------------------
file_name = "studentinformation.xlsx"

# Writing data to Excel
df.to_excel(file_name, index=False)

print("Excel file created and student data written successfully.")

# ---------------------------------------------
# Step 3: Read data back from Excel
# ---------------------------------------------
df = pd.read_excel(file_name)

# Convert DOB column to datetime format
df["DOB"] = pd.to_datetime(df["DOB"])

# ---------------------------------------------
# Step 4: Calculate Age from DOB
# ---------------------------------------------
# Function to calculate age from date of birth
def calculate_age(dob):
    today = datetime.today()
    return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

# Create new Age column
df["Age"] = df["DOB"].apply(calculate_age)

# ---------------------------------------------
# Step 5: Update Excel file with Age column
# ---------------------------------------------
df.to_excel(file_name, index=False)

print("Age column calculated and Excel file updated.")

# ---------------------------------------------
# Step 6: Display total number of students
# ---------------------------------------------
total_students = len(df)
print("Total number of students:", total_students)

# ---------------------------------------------
# Step 7: Display final data
# ---------------------------------------------
print("\nFinal Student Information:")
print(df)
