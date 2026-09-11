# Creating a class named Employee
# A class is a blueprint for creating objects.
class Employee:

    # Class Variable
    # Shared by all objects (instances) of this class unless overridden.
    language = "Python"      # Default programming language
    salary = 12000           # Default salary
    natives = "Indian"       # Default nationality

# -----------------------------------------------------

# Creating the first object (instance) of the Employee class
harry = Employee()

# Creating an instance variable (high priority than default attribute)
# This variable belongs only to the 'harry' object.
harry.name = "Dhiraj Kumar Gupta"
harry.language = "Javascript"

# Printing the object's data
# harry.name      -> Instance Variable
# harry.language  -> Class Variable
# harry.salary    -> Class Variable
print(harry.name, harry.language, harry.salary)

# -----------------------------------------------------

# Creating another object of the Employee class
rohan = Employee()

# Assigning a different name to the second object
rohan.name = "Rohan Sharma"

# Printing rohan's name
# language and salary are accessed from the class
print(rohan.name, rohan.language, rohan.salary)

# -----------------------------------------------------



# ================================================================
#           OBJECT ORIENTED PROGRAMMING (OOP) IN PYTHON
#                  Complete Revision Code
# ================================================================

# ----------------------------------------------------------------
# 1. CLASS
# ----------------------------------------------------------------
# A Class is a blueprint/template for creating objects.

class Employee:

    # ------------------------------------------------------------
    # CLASS VARIABLES
    # Shared among all objects
    # ------------------------------------------------------------
    company = "OpenAI"
    language = "Python"
    salary = 50000

    # ------------------------------------------------------------
    # CONSTRUCTOR
    # __init__() automatically executes when an object is created.
    # self represents the current object.
    # ------------------------------------------------------------
    def __init__(self, name, age):

        # Instance Variables
        self.name = name
        self.age = age

        # Protected Variable (Convention only)
        self._department = "Developer"

        # Private Variable (Name Mangling)
        self.__password = "12345"

    # ------------------------------------------------------------
    # INSTANCE METHOD
    # Can access instance variables and class variables.
    # ------------------------------------------------------------
    def display(self):

        print("\n----- Employee Information -----")
        print("Name :", self.name)
        print("Age :", self.age)
        print("Company :", Employee.company)
        print("Language :", Employee.language)
        print("Salary :", Employee.salary)

    # ------------------------------------------------------------
    # METHOD
    # ------------------------------------------------------------
    def work(self):
        print(self.name, "is writing", Employee.language)

    # ------------------------------------------------------------
    # GETTER
    # Access private variable safely.
    # ------------------------------------------------------------
    def getPassword(self):
        return self.__password

    # ------------------------------------------------------------
    # SETTER
    # Modify private variable safely.
    # ------------------------------------------------------------
    def setPassword(self, newPassword):
        self.__password = newPassword

    # ------------------------------------------------------------
    # CLASS METHOD
    # Works on class variables.
    # cls refers to the class itself.
    # ------------------------------------------------------------
    @classmethod
    def changeCompany(cls, newCompany):
        cls.company = newCompany

    # ------------------------------------------------------------
    # STATIC METHOD
    # Independent utility function.
    # Doesn't use self or cls.
    # ------------------------------------------------------------
    @staticmethod
    def greet():
        print("\nWelcome to the Employee Management System")

    # ------------------------------------------------------------
    # MAGIC METHOD
    # Controls how the object is displayed.
    # ------------------------------------------------------------
    def __str__(self):
        return f"{self.name} ({self.age})"

# =================================================================
# OBJECT CREATION
# =================================================================

emp1 = Employee("Dhiraj",21)
emp2 = Employee("Rahul",22)

Employee.greet()

emp1.display()
emp2.display()

print(emp1)

# =================================================================
# INSTANCE VARIABLES
# =================================================================

print("\nInstance Variable")
print(emp1.name)
print(emp2.name)

# =================================================================
# CLASS VARIABLES
# =================================================================

print("\nClass Variables")

print(Employee.company)
print(emp1.company)
print(emp2.company)

# =================================================================
# CHANGING CLASS VARIABLE
# =================================================================

Employee.changeCompany("Google")

print("\nAfter Changing Company")

print(emp1.company)
print(emp2.company)

# =================================================================
# PRIVATE VARIABLE
# =================================================================

print("\nPrivate Variable")

print(emp1.getPassword())

emp1.setPassword("987654")

print(emp1.getPassword())

# =================================================================
# INHERITANCE
# =================================================================

# Parent Class

class Animal:

    def speak(self):
        print("\nAnimal makes sound")


# Child Class

class Dog(Animal):

    def bark(self):
        print("Dog Barks")


dog = Dog()

dog.speak()

dog.bark()

# =================================================================
# METHOD OVERRIDING
# =================================================================

class Bird:

    def sound(self):
        print("\nBird Sound")


class Sparrow(Bird):

    def sound(self):
        print("Chirp Chirp")


b = Sparrow()

b.sound()

# =================================================================
# SUPER()
# =================================================================

class Vehicle:

    def __init__(self):
        print("\nVehicle Constructor")

    def start(self):
        print("Vehicle Started")


class Car(Vehicle):

    def __init__(self):

        # Calling Parent Constructor
        super().__init__()

        print("Car Constructor")

    def start(self):

        # Calling Parent Method
        super().start()

        print("Car Started")


car = Car()

car.start()

# =================================================================
# POLYMORPHISM
# =================================================================

class Cat:

    def sound(self):
        print("\nMeow")


class Cow:

    def sound(self):
        print("Moo")


animals = [Dog(), Cat(), Cow()]

print("\nPolymorphism")

for animal in animals:

    # Same method behaves differently
    if hasattr(animal, "sound"):
        animal.sound()

# =================================================================
# DUCK TYPING
# =================================================================

class Laptop:

    def run(self):
        print("\nLaptop Running")


class Mobile:

    def run(self):
        print("Mobile Running")


def start(device):
    device.run()


start(Laptop())
start(Mobile())

# =================================================================
# ABSTRACTION
# =================================================================

from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):

    def __init__(self, l, b):

        self.length = l
        self.breadth = b

    def area(self):

        return self.length * self.breadth


rect = Rectangle(10,5)

print("\nRectangle Area =", rect.area())

# =================================================================
# ENCAPSULATION
# =================================================================

class Bank:

    def __init__(self):

        self.__balance = 0

    def deposit(self, amount):

        self.__balance += amount

    def withdraw(self, amount):

        if amount <= self.__balance:

            self.__balance -= amount

        else:

            print("Insufficient Balance")

    def showBalance(self):

        print("\nCurrent Balance =", self.__balance)


account = Bank()

account.deposit(5000)

account.withdraw(1000)

account.showBalance()

# =================================================================
# COMPOSITION (HAS-A Relationship)
# =================================================================

class Engine:

    def start(self):
        print("\nEngine Started")


class Car2:

    def __init__(self):

        # Car HAS-A Engine
        self.engine = Engine()

    def drive(self):

        self.engine.start()

        print("Car is Moving")


c = Car2()

c.drive()

# =================================================================
# AGGREGATION (USES-A Relationship)
# =================================================================

class Teacher:

    def __init__(self, name):
        self.name = name


class Department:

    def __init__(self, teacher):
        self.teacher = teacher


teacher = Teacher("Mr. Sharma")

dept = Department(teacher)

print("\nTeacher Name :", dept.teacher.name)

# =================================================================
# PROPERTY DECORATOR
# =================================================================

class Student:

    def __init__(self):

        self.__marks = 90

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):

        if value >= 0:
            self.__marks = value


student = Student()

print("\nMarks :", student.marks)

student.marks = 100

print("Updated Marks :", student.marks)

# =================================================================
# MAGIC METHODS
# =================================================================

class Book:

    def __init__(self, pages):
        self.pages = pages

    # +
    def __add__(self, other):
        return self.pages + other.pages

    # print(object)
    def __str__(self):
        return f"Book({self.pages} pages)"


b1 = Book(200)
b2 = Book(300)

print("\nMagic Methods")

print(b1)

print("Total Pages =", b1 + b2)

# =================================================================
# MULTIPLE INHERITANCE
# =================================================================

class Father:

    def money(self):
        print("\nFather's Money")


class Mother:

    def love(self):
        print("Mother's Love")


class Child(Father, Mother):
    pass


child = Child()

child.money()

child.love()

# =================================================================
# MULTILEVEL INHERITANCE
# =================================================================

class A:

    def show(self):
        print("\nClass A")


class B(A):
    pass


class C(B):
    pass


obj = C()

obj.show()

# =================================================================
# HIERARCHICAL INHERITANCE
# =================================================================

class Parent:

    def home(self):
        print("\nParent's Home")


class Son(Parent):
    pass


class Daughter(Parent):
    pass


Son().home()
Daughter().home()

# =================================================================
# METHOD RESOLUTION ORDER (MRO)
# =================================================================

print("\nMRO")

print(Child.mro())

# =================================================================
# isinstance() and issubclass()
# =================================================================

print("\nType Checking")

print(isinstance(emp1, Employee))      # True

print(isinstance(emp1, object))        # True

print(issubclass(Dog, Animal))         # True

# =================================================================
# DESTRUCTOR
# =================================================================

class Demo:

    def __init__(self):
        print("\nObject Created")

    def __del__(self):
        print("Object Destroyed")


demo = Demo()

# =================================================================
# END OF COMPLETE OOP REVISION
# =================================================================

print("\n==============================")
print("OOP Concepts Completed")
print("==============================")


