class Student:

    def __init__(self, name, marks):

        if  marks<0  or marks > 100:
            raise ValueError("Invalid marks! Enter 0 to 100")

        self.name = name
        self.marks = marks

    def calculate_grade(self):

        if self.marks >= 90:
            return "A"

        elif self.marks >= 75:
            return "B"

        elif self.marks >= 50:
            return "C"

        else:
            return "Needs improvement"


students = []

try:
    s1 = Student("Pavithra", 95)
    s2 = Student("Vishnu", 82)
    s3 = Student("Bala", 45)

    students.append(s1)
    students.append(s2)
    students.append(s3)

    for student in students:

        print("\nStudent Name:", student.name)
        print("Marks:", student.marks)
        print("Grade:", student.calculate_grade())

except ValueError as e:
    print(e)