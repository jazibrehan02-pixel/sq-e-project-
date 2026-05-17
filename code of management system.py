students = []

# Add Student
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    department = input("Enter department: ")

    student = {
        "name": name,
        "roll": roll,
        "department": department
    }

    students.append(student)
    print("Student added successfully!\n")


# View Students
def view_students():
    if len(students) == 0:
        print("No students found.\n")

    else:
        print("\nStudent List:")
        for s in students:
            print(f"Name: {s['name']}")
            print(f"Roll No: {s['roll']}")
            print(f"Department: {s['department']}")
            print("-------------------")


# Search Student
def search_student():
    roll = input("Enter roll number to search: ")

    for s in students:
        if s["roll"] == roll:
            print("\nStudent Found:")
            print(f"Name: {s['name']}")
            print(f"Department: {s['department']}\n")
            return

    print("Student not found.\n")


# Update Student
def update_student():
    roll = input("Enter roll number to update: ")

    for s in students:
        if s["roll"] == roll:

            new_name = input("Enter new name: ")
            new_department = input("Enter new department: ")

            s["name"] = new_name
            s["department"] = new_department

            print("Student updated successfully!\n")
            return

    print("Student not found.\n")


# Delete Student
def delete_student():
    roll = input("Enter roll number to delete: ")

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student deleted successfully!\n")
            return

    print("Student not found.\n")


# Main Menu
while True:

    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice.\n")
