# Student Management System - Basic Version

students = []  # List of dictionaries to store students

def add_student():
    print("\n--- Add Student ---")
    try:
        sid = int(input("Enter Student ID: "))
        name = input("Enter Name: ").strip()
        age = int(input("Enter Age: "))
        marks = int(input("Enter Marks: "))
        course = input("Enter Course: ").strip()

        student = {
            "id": sid,
            "name": name,
            "age": age,
            "marks": marks,
            "course": course
        }
        students.append(student)
        print(f"✅ Student {name} added successfully!")
    except ValueError:
        print("❌ Invalid input! Please enter numbers for ID, Age, and Marks.")

def view_all_students():
    print("\n--- All Students ---")
    if not students:
        print("No students found.")
        return

    print(f"{'ID':<5} {'Name':<15} {'Age':<5} {'Marks':<6} {'Course'}")
    print("-" * 50)
    for s in students:
        print(f"{s['id']:<5} {s['name']:<15} {s['age']:<5} {s['marks']:<6} {s['course']}")

def search_student():
    print("\n--- Search Student ---")
    if not students:
        print("No students to search.")
        return

    sid = input("Enter Student ID to search: ").strip()
    if not sid.isdigit():
        print("❌ Invalid ID format.")
        return

    sid = int(sid)
    found = False
    for s in students:
        if s["id"] == sid:
            print("\nStudent Found:")
            print(f"ID: {s['id']}")
            print(f"Name: {s['name']}")
            print(f"Age: {s['age']}")
            print(f"Marks: {s['marks']}")
            print(f"Course: {s['course']}")
            found = True
            break

    if not found:
        print("❌ Student with this ID not found.")

def update_student():
    print("\n--- Update Student ---")
    if not students:
        print("No students to update.")
        return

    sid = input("Enter Student ID to update: ").strip()
    if not sid.isdigit():
        print("❌ Invalid ID format.")
        return

    sid = int(sid)
    found = False
    for s in students:
        if s["id"] == sid:
            print(f"Updating record for {s['name']}...")

            s["name"] = input(f"Name ({s['name']}): ").strip() or s["name"]
            try:
                new_age = input(f"Age ({s['age']}): ").strip()
                s["age"] = int(new_age) if new_age else s["age"]

                new_marks = input(f"Marks ({s['marks']}): ").strip()
                s["marks"] = int(new_marks) if new_marks else s["marks"]

                s["course"] = input(f"Course ({s['course']}): ").strip() or s["course"]
                print("✅ Student record updated successfully!")
            except ValueError:
                print("❌ Invalid input for age or marks.")
            found = True
            break

    if not found:
        print("❌ Student with this ID not found.")

def delete_student():
    print("\n--- Delete Student ---")
    if not students:
        print("No students to delete.")
        return

    sid = input("Enter Student ID to delete: ").strip()
    if not sid.isdigit():
        print("❌ Invalid ID format.")
        return

    sid = int(sid)
    found = False
    for s in students:
        if s["id"] == sid:
            confirm = input(f"Do you want to delete {s['name']}? (y/n): ").strip().lower()
            if confirm == 'y':
                students.remove(s)
                print("✅ Student record deleted successfully!")
            else:
                print("Operation cancelled.")
            found = True
            break

    if not found:
        print("❌ Student with this ID not found.")

def menu():
    while True:
        print("\n" + "="*40)
        print(" STUDENT MANAGEMENT SYSTEM ")
        print("="*40)
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("-"*40)

        choice = input("Enter your choice (1–6): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            view_all_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("👋 Thank you for using the Student Management System!")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    menu()