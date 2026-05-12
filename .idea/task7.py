# task7_school_system.py
class Person:
    def __init__(self, name):
        self.name = name

    def get_role(self):
        pass  # Polymorphic method

class Teacher(Person):
    def get_role(self):
        return f"{self.name} is a Teacher"

class Student(Person):
    def get_role(self):
        return f"{self.name} is a Student"

class School:
    def __init__(self):
        self.people = []

    def add_person(self, person):
        self.people.append(person)

    def show_roles(self):
        for person in self.people:
            print(person.get_role())

