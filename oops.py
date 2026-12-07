# Anatomy of a class

class Student:
    def __init__(self, name):
        self.name = name
    def show(self):
        print("Hiii,", self.name)

s1 = Student("Keshav")
s1.show()

# your first class and objects

class car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def describe(self):
        print("self.color", "self.brand")
car1 = car("Toyota", "Red")
car2 = car("Honda", "Blue")
car1.describe()
car2.describe()
print(car1.brand, car1.color)
print(car2.brand, car2.color)



