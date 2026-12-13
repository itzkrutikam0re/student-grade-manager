"""Student Grade Manager.

Stores student grades in a dictionary:
    student_id -> list of grades
"""

def add_student(students):
    """Add a student with an initially empty grade list."""
    student_id = input("Enter student ID: ").strip()

    if not student_id:
        print("Error: Student ID cannot be empty.")
    elif student_id in students:
        print("Error: That student ID already exists.")
    else:
        students[student_id] = []
        print(f"Student {student_id} added successfully.")


def add_grade(students):
    """Append a grade to an existing student's grade list."""
    student_id = input("Enter student ID: ").strip()

    if student_id not in students:
        print("Error: Student ID not found.")
        return

    try:
        grade = float(input("Enter grade (0-100): "))
    except ValueError:
        print("Error: Grade must be a number.")
        return

    if not 0 <= grade <= 100:
        print("Error: Grade must be between 0 and 100.")
        return

    students[student_id].append(grade)
    print("Grade added successfully.")


def update_grade(students):
    """Replace one of an existing student's grades (using a 1-based number)."""
    student_id = input("Enter student ID: ").strip()

    if student_id not in students:
        print("Error: Student ID not found.")
        return

    grades = students[student_id]
    if not grades:
        print("This student has no grades to update.")
        return

    print(f"Current grades: {grades}")
    try:
        grade_number = int(input("Which grade number should be updated? "))
        if not 1 <= grade_number <= len(grades):
            print("Error: Invalid grade number.")
            return

        new_grade = float(input("Enter the replacement grade (0-100): "))
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    if not 0 <= new_grade <= 100:
        print("Error: Grade must be between 0 and 100.")
        return

    grades[grade_number - 1] = new_grade
    print("Grade updated successfully.")


def calculate_average(students):
    """Display the average grade for one student."""
    student_id = input("Enter student ID: ").strip()

    if student_id not in students:
        print("Error: Student ID not found.")
        return

    grades = students[student_id]
    if not grades:
        print("No grades recorded for this student.")
        return

    average = sum(grades) / len(grades)
    print(f"Average grade for {student_id}: {average:.2f}")


def display_records(students):
    """Display every student, their grades, and their average."""
    if not students:
        print("No student records available.")
        return

    print("\n========== STUDENT RECORDS ==========")
    for student_id, grades in students.items():
        print(f"Student ID: {student_id}")
        if grades:
            average = sum(grades) / len(grades)
            print(f"Grades: {grades}")
            print(f"Average: {average:.2f}")
        else:
            print("Grades: No grades recorded")
            print("Average: N/A")
        print("-------------------------------------")


def main():
    """Run the menu until the user chooses to exit."""
    students = {}

    while True:
        print("\n====== STUDENT GRADE MANAGER ======")
        print("1. Add student")
        print("2. Add grade")
        print("3. Update grade")
        print("4. Calculate student average")
        print("5. Display all records")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            add_grade(students)
        elif choice == "3":
            update_grade(students)
        elif choice == "4":
            calculate_average(students)
        elif choice == "5":
            display_records(students)
        elif choice == "6":
            print("Thank you for using Student Grade Manager!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
