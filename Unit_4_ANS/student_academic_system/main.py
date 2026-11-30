from academic_system import AcademicSystem
from exceptions import AcademicSystemError


def print_menu():
    print("\n--- Student Academic Management System ---")
    print("1. Add Student")
    print("2. Search Student & View Report")
    print("3. Update Student Details")
    print("4. Delete Student")
    print("5. Enter / Update Marks")
    print("6. Record Attendance")
    print("7. Display All Student Reports")
    print("8. Export Consolidated Text Report")
    print("9. Exit")


def main():
    system = AcademicSystem()

    while True:
        print_menu()
        choice = input("Enter your choice (1-9): ").strip()

        try:
            if choice == "1":
                roll = input("Enter Roll Number: ")
                name = input("Enter Full Name: ")
                dept = input("Enter Department: ")
                student = system.add_student(roll, name, dept)
                print(f"Student '{student.name}' ({student.roll_number}) added successfully.")

            elif choice == "2":
                roll = input("Enter Roll Number to search: ")
                student = system.search_student(roll)
                print(student.display_report())

            elif choice == "3":
                roll = input("Enter Roll Number to update: ")
                name = input("Enter new Name (leave blank to keep unchanged): ").strip()
                dept = input("Enter new Department (leave blank to keep unchanged): ").strip()
                student = system.update_student(roll, name or None, dept or None)
                print(f"Updated record for {student.roll_number}.")

            elif choice == "4":
                roll = input("Enter Roll Number to delete: ")
                system.delete_student(roll)
                print(f"Student record '{roll.upper()}' deleted.")

            elif choice == "5":
                roll = input("Enter Roll Number: ")
                subj = input("Enter Subject Code (e.g., CS101): ")
                marks = float(input("Enter Marks (0-100): "))
                system.enter_marks(roll, subj, marks)
                print("Marks recorded successfully.")

            elif choice == "6":
                roll = input("Enter Roll Number: ")
                status = input("Is the student present? (y/n): ").strip().lower()
                if status not in ("y", "n"):
                    print("Invalid input. Enter 'y' or 'n'.")
                    continue
                system.record_attendance(roll, status == "y")
                print("Attendance updated.")

            elif choice == "7":
                if not system.students:
                    print("No student records found.")
                for student in system.students.values():
                    print(student.display_report())

            elif choice == "8":
                path = system.generate_text_report()
                print(f"Consolidated report exported to: {path}")

            elif choice == "9":
                print("Exiting Student Academic Management System.")
                break

            else:
                print("Invalid choice. Please select a number between 1 and 9.")

        except ValueError:
            print("Input Error: Please enter valid numeric values where required.")
        except AcademicSystemError as e:
            print(f"System Error: {e}")


if __name__ == "__main__":
    main()