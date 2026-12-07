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


# object & class attributes

# CREATE OBJECT "TAEZAN " OF HUMAN CLASS AND DISPLAY IT'S INFORMATION USING DISPLAY_INFO()FUNCTION

class Human:
    def __init__(self , name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
h1 = Human("TAEZAN", 21, "Male")
h1.display_info()

print(hasattr(h1, "name"))

# lets create a class the proprties - model,brand,fuel_type, and price .And also add two mathods: one to display the car's detail and another to calculate the price after calculate after applying a discount.

class Car:
    def __init__(self, model, brand, fuel_type, price):
        self.model = model
        self.brand = brand
        self.fuel_type = fuel_type
        self.price = price
    def display_details(self):
        print("Car Details:")
        print("Model:", self.model)
        print("Brand:", self.brand)
        print("Fuel Type:", self.fuel_type)
        print("Price: $", self.price)
    def calculate_discount(self, discount):
        discount_amount = self.price * discount / 100
        final_price = self.price - discount_amount
        print("Price after", discount, "% discount: $", final_price)

car1 = Car("Model S", "Tesla", "Electric", 79999)
car1.display_details()
car1.calculate_discount(10)


# INHERITANCE

# Single Inheritance
class Animal:
    def speak(self):
        print("Animal speaks")
class Dog(Animal):
    def speak(self):
        print("Dog barks")
    def bark(self):
        print("Woof!")
d = Dog()
d.speak()
d.bark()

# Multiple Inheritance
class Flyer:
    def fly(self):
        print("Flying")
class Swimmer:
    def swim(self):
        print("Swimming")
class Duck(Flyer, Swimmer):
    pass
d = Duck()
d.fly()
d.swim()

# Multilevel Inheritance

class Animal:
    def speak(self):
        print("Animal can sleep")
class Mammal(Animal):
    def speak(self):
        print("Mammal can walk")
class Dog(Mammal):
    def speak(self):
        print("Dog can bark")
    def bark(self):
        print("Woof!")
class Cat(Mammal):
    def speak(self):
        print("Cat can meow")
    def meow(self):
        print("Meow!")
dog = Dog()
cat = Cat() 
dog.speak()
cat.speak()
dog.bark()
cat.meow()

