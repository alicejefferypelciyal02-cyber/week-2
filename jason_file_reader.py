
import json

file = open("student.json", "r")

data = json.load(file)

file.close()

print("Student Details")
print("Name:", data["name"])
print("Roll Number:", data["roll_number"])
print("Department:", data["department"])
print("Marks:", data["marks"])
