# Activity 2: Polymorphism Challenge

class Animal:
    def move(self):
        pass  # abstract behavior

class Dog(Animal):
    def move(self):
        return "Running 🐕"

class Fish(Animal):
    def move(self):
        return "Swimming 🐟"

class Bird(Animal):
    def move(self):
        return "Flying 🐦"


# Another example with vehicles
class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"



# Test polymorphism
animals = [Dog(), Fish(), Bird()]
vehicles = [Car(), Plane()]

print("Animals moving:")
for a in animals:
    print(a.move())

print("\nVehicles moving:")
for v in vehicles:
    print(v.move())
