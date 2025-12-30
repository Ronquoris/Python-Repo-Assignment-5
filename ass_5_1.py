students_marks = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "David": 88,
    "Eva": 95,
    "Ching":99,
    "Kapil":100
}

student_name = input("Enter the student's name: ")

if student_name in students_marks:
    print(f"{student_name}'s marks: {students_marks[student_name]}")
else:
    print("Student not found!")
