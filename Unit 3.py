import json
import os
DATA_FILE = "students.json"
def load_data():
    """Load student records from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read the data file. Starting with empty records.")
        return []
def save_data(students):
    """Save all student records permanently."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
        print("Records saved successfully.")
    except OSError as error:
        print("Error saving records:", error)
def find_student(students, roll_no):
    """Return the student record matching a roll number."""
    for student in students:
        if student["roll_no"] == roll_no:
            return student
    return None
def get_marks():
    """Read three valid subject marks from the user."""
    marks = []
    for subject_number in range(1, 4):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {subject_number} (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")
    return marks
def calculate_average(marks)
  """Calculate the average using the built-in sum() and len()."""
    return sum(marks) / len(marks) if marks else 0
def calculate_grade(average):
    """Return a grade based on the average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"
def add_student(students):
    roll_no = input("Enter roll number: ").strip()
    if not roll_no:
        print("Roll number cannot be empty.")
        return
    if find_student(students, roll_no):
        print("A student with this roll number already exists.")
        return
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    marks = get_marks()
    while True:
        try:
            attendance = float(input("Enter attendance percentage (0-100): "))
            if 0 <= attendance <= 100:
                break
            print("Attendance must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")
    students.append({
        "roll_no": roll_no,
        "name": name,
        "marks": marks,
        "attendance": attendance
    })
    save_data(students)
    print("Student added successfully."
def search_student(students):
    roll_no = input("Enter roll number to search: ").strip()
    student = find_student(students, roll_no)
    if student:
        display_student(student)
    else:
        print("Student record not found.")
def update_student(students):
    roll_no = input("Enter roll number to update: ").strip()
    student = find_student(students, roll_no)
    if not student:
        print("Student record not found.")
        return
    print("Enter updated details:")
    name = input(f"Name [{student['name']}]: ").strip()
    if name:
        student["name"] = name
    student["marks"] = get_marks()
    while True:
        try:
            attendance = float(input("Enter attendance percentage (0-100): "))
            if 0 <= attendance <= 100:
                student["attendance"] = attendance
                break
            print("Attendance must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")
    save_data(students)
    print("Student record updated.")
def delete_student(students):
    roll_no = input("Enter roll number to delete: ").strip()
    student = find_student(students, roll_no)
    if not student:
        print("Student record not found.")
        return
    students.remove(student)
    save_data(students)
    print("Student record deleted.")
def display_student(student):
    average = calculate_average(student["marks"])
    grade = calculate_grade(average)
    print("\n----- STUDENT DETAILS -----")
    print("Roll number :", student["roll_no"])
    print("Name        :", student["name"])
    print("Marks       :", student["marks"])
    print(f"Average     : {average:.2f}")
    print("Grade       :", grade)
    print(f"Attendance  : {student['attendance']:.2f}%"
     print("---------------------------")
def generate_report(students):
    if not students:
        print("No student records available.")
        return
    print("\n========== STUDENT REPORT ==========")
    for student in sorted(students, key=lambda item: item["name"].lower()):
        display_student(student)
    averages = [calculate_average(student["marks"]) for student in students]
    print("Total students :", len(students))
    print(f"Class average  : {sum(averages) / len(averages):.2f}")
    print(f"Highest average: {max(averages):.2f}")
    print(f"Lowest average : {min(averages):.2f}")
def main():
    students = load_data()
    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. Search student")
        print("3. Update student")
        print("4. Delete student")
        print("5. Generate report")
        print("6. Save records")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            search_student(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            generate_report(students)
        elif choice == "6":
            save_data(students)
        elif choice == "7":
            save_data(students)
            print("Thank you for using the system.")
            break
        else:
            print("Invalid menu choice. Please select 1 to 7."
        if __name__ == "__main__":
    main()                  