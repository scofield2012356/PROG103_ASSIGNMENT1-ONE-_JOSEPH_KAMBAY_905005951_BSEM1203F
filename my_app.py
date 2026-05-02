# Student Result Management Terminal System (SRMTS)
# PROG103 Assignment - Student Record Management System
# Author: Your Full Name
# Student ID: Your Student ID
# Date: April 2026

# Constants
MAX_STUDENTS = 50  # Limit for demonstration
PASS_MARK = 50.0


# Function 1: Calculate grade based on average
def calculate_grade(avg):
    if avg >= 90:
        return "A+ (Excellent)"
    elif avg >= 80:
        return "A (Very Good)"
    elif avg >= 70:
        return "B (Good)"
    elif avg >= 60:
        return "C (Satisfactory)"
    elif avg >= PASS_MARK:
        return "D (Pass)"
    else:
        return "F (Fail)"


# Function 2: Display student details in formatted way
def display_student(student):
    print("-" * 60)
    print(f"Student ID     : {student['id']}")
    print(f"Name           : {student['name']}")
    print(f"Maths          : {student['maths']}")
    print(f"English        : {student['english']}")
    print(f"Science        : {student['science']}")
    print(f"Total          : {student['total']}")
    print(f"Average        : {student['average']:.2f}")
    print(f"Grade          : {student['grade']}")
    print("-" * 60)


# Main Program
students = []  # List to store student dictionaries (data type: list of dicts)

print("=== Welcome to Student Result Management Terminal System (SRMTS) ===")
print("This system helps manage student results in Sierra Leone schools.\n")

while True:
    # Menu (Decision structure)
    print("\nMAIN MENU:")
    print("1. Add New Student Record")
    print("2. View All Student Records")
    print("3. Search Student by ID")
    print("4. Display Class Summary")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":  # Add student (loop for multiple records)
        if len(students) >= MAX_STUDENTS:
            print("Maximum number of students reached!")
            continue

        print("\n--- Enter Student Details ---")
        student_id = input("Enter Student ID (e.g., 001): ").strip()
        name = input("Enter Student Name: ").strip()

        # Input validation with loops and decisions
        while True:
            try:
                maths = float(input("Enter Maths Marks (0-100): "))
                if 0 <= maths <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")

        while True:
            try:
                english = float(input("Enter English Marks (0-100): "))
                if 0 <= english <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")

        while True:
            try:
                science = float(input("Enter Science Marks (0-100): "))
                if 0 <= science <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")

        # Processing: calculations
        total = maths + english + science
        average = total / 3
        grade = calculate_grade(average)

        # Store as dictionary (data type demonstration)
        student = {
            "id": student_id,
            "name": name,
            "maths": maths,
            "english": english,
            "science": science,
            "total": total,
            "average": average,
            "grade": grade
        }

        students.append(student)
        print(f"\nStudent {name} (ID: {student_id}) added successfully!")

    elif choice == "2":  # View all (loop + function)
        if not students:
            print("No student records found.")
        else:
            print(f"\n=== All Student Records ({len(students)} students) ===")
            for student in students:
                display_student(student)

    elif choice == "3":  # Search (loop + decision)
        if not students:
            print("No student records found.")
        else:
            search_id = input("Enter Student ID to search: ").strip()
            found = False
            for student in students:
                if student["id"] == search_id:
                    print("\nStudent Found:")
                    display_student(student)
                    found = True
                    break
            if not found:
                print("Student with this ID not found.")

    elif choice == "4":  # Class Summary (processing + decisions)
        if not students:
            print("No student records found.")
        else:
            total_students = len(students)
            total_avg = sum(s["average"] for s in students) / total_students
            pass_count = sum(1 for s in students if s["average"] >= PASS_MARK)
            fail_count = total_students - pass_count

            print("\n=== Class Summary ===")
            print(f"Total Students     : {total_students}")
            print(f"Class Average      : {total_avg:.2f}")
            print(f"Students Passed    : {pass_count}")
            print(f"Students Failed    : {fail_count}")
            print(f"Pass Rate          : {(pass_count / total_students * 100):.2f}%")

            # Find top performer
            top_student = max(students, key=lambda s: s["average"])
            print(f"Top Performer      : {top_student['name']} (Avg: {top_student['average']:.2f})")

    elif choice == "5":
        print("\nThank you for using SRMTS. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 5.")

# End of program