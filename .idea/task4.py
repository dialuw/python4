# task4_association.py
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def show_engine(self):
        return f"{self.horsepower} HP"

class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine

    def display(self):
        return f"{self.brand} has engine power: {self.engine.show_engine()}"

# Demonstration
engine = Engine(300)
car = Car("BMW", engine)
print(car.display())