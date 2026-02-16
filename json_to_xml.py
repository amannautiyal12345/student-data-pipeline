import json
import xml.etree.ElementTree as ET

print("Program started")

# Read JSON file
with open("students.json", "r") as f:
    data = json.load(f)

# Create root element
root = ET.Element("Students")

for item in data:
    student = ET.SubElement(root, "Student")
    
    for key, value in item.items():
        child = ET.SubElement(student, key)
        child.text = str(value)

# Write XML file
tree = ET.ElementTree(root)
tree.write("students_from_json.xml")

print("XML file created successfully!")
