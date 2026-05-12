# task3_super.py
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, major):
        super().__init__(name, age)
        self.major = major

    def display_info(self):
        return f"Name: {self.name}\nAge: {self.age}\nMajor: {self.major}"

# Demonstration
student = Student("Alice", 20, "Computer Science")
print(student.display_info())