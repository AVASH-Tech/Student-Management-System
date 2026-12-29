import csv
import os

FILE = "students.csv"

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter the marks: ")

    file_exists = os.path.exists(FILE)

    with open(FILE,"a",newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["Name","Roll","Marks"]) 

        writer.writerow([name,roll,marks])

    print("Student added Successfully")

def view_students():
    if not os.path.exists(FILE):
        print("No students records found")
        return

    with open(FILE,"r") as f:
        reader = csv.reader(f)

        for row in reader:
            print(row)

while True:
    print("\n--- Student Management System---")
    print("1.Add Student")
    print("2.View Students")
    print("3.Exit")

    choice = input("Enter your choice:")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")