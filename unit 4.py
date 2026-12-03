class Student:
    def __init__(self, roll, name):
        self.roll = roll
        self.name = name
    def display(self):
        print(self.roll, self.name)
s1 = Student(1, "Asha")
s1.display()

class Student:
    def __init__(self, marks):
        self.__marks = marks
    def get_marks(self):
        return self.__marks
s = Student(85)
print(s.get_marks())

class Person:
    def __init__(self, name):
        self.name = name
class Student(Person):
    def show(self):
        print("Student:", self.name)
s = Student("Asha")
s.show()

class Student:
    def role(self):
        print("I am a student")
class Teacher:
    def role(self):
        print("I am a teacher")
for obj in (Student(), Teacher()):
    obj.role()

from abc import ABC, abstractmethod
class Report(ABC):
    @abstractmethod
    def display(self):
        pass
class StudentReport(Report):
    def display(self):
        print("Student academic report")
StudentReport().display()

students = {}
def add_student():
    roll = input("Roll number: ")
    name = input("Name: ")
    students[roll] = name
    print("Student added")
def search_student():
    roll = input("Enter roll number: ")
    print(students.get(roll, "Student not found"))
add_student()
search_student()

marks = [int(input("Enter marks: ")) for _ in range(3)]
average = sum(marks) / len(marks)
if average >= 75:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 40:
    grade = "C"
else:
    grade = "Fail"
print("Average:", average)
print("Grade:", grade)

present = int(input("Days present: "))
total = int(input("Total working days: "))
if total > 0:
    percentage = present / total * 100
    print("Attendance:", percentage, "%")
else:
    print("Invalid total days")

try:
    marks = int(input("Enter marks (0-100): "))
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be 0 to 100")
    print("Marks:", marks)
except ValueError as e:
    print("Error:", e)

# Save a student record
with open("students.txt", "a") as file:
    file.write("1, Asha, Computer\n")
# Read student records
with open("students.txt", "r") as file:
    print(file.read())

import csv
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Roll", "Name", "Department"])
    writer.writerow([1, "Asha", "Computer"])
with open("students.csv", "r") as file:
    for row in csv.reader(file):
        print(row)

students = {"1": "Asha", "2": "Ravi"}
students["1"] = "Asha Patil"  # Update
students.pop("2", None)       # Delete
print(students)

class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks
    def report(self):
        avg = sum(self.marks) / len(self.marks)
        print("Roll:", self.roll)
        print("Name:", self.name)
        print("Average:", avg)
s = Student(1, "Asha", [80, 75, 90])
s.report()

def calculate_average(marks):
    return sum(marks) / len(marks)
# Test
assert calculate_average([60, 80]) == 70
print("Test passed"

