# Day 6: OOP basics (class, object, method, self)


class Student:
    def __init__(self, name, marks):
        self.name = name        # saved inside this object
        self.marks = marks

    def is_topper(self):
        return self.marks > 90

    def result(self):
        if self.marks >= 40:
            return "Pass"
        return "Fail"


s1 = Student("a", 90)
s2 = Student("b", 94)
print(s1.name, s1.marks)        # a 90
print(s1.is_topper())           # False
print(s2.is_topper())           # True
print(Student("x", 35).result())   # Fail
print(Student("y", 85).result())   # Pass


def top(students):
    """Return the name of the student with the highest marks."""
    best_marks = 0
    best_name = ""
    for s in students:
        if s.marks > best_marks:
            best_marks = s.marks
            best_name = s.name
    return best_name


# The list name must differ from the class name
students = [Student("a", 72), Student("b", 90), Student("c", 85)]
print(top(students))            # b
