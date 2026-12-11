
import csv

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    with open("students.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([roll, name, marks])

    print("Student added successfully!")

def search_student():
    roll = input("Enter Roll Number to search: ")

    with open("students.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == roll:
                print("Student Found:", row)
                return

    print("Student not found")

def delete_student():
    roll = input("Enter Roll Number to delete: ")
    students = []

    with open("students.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] != roll:
                students.append(row)

    with open("students.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(students)

    print("Student deleted successfully!")

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        search_student()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice")
