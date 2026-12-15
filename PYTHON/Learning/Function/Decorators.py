 # A Decorator in Python is a function that allows us to modify or extend the functionality of another function without changing its original source code.


# ============================================================
# PYTHON DECORATORS - COMPLETE NOTES WITH CODE
# ============================================================

from functools import wraps
import time


# ------------------------------------------------------------
# 1. FUNCTIONS ARE FIRST-CLASS OBJECTS
# ------------------------------------------------------------

def greet():
    print("Hello Dhiraj!")


# Assigning a function to another variable
message = greet
message()


# ------------------------------------------------------------
# 2. PASSING A FUNCTION AS AN ARGUMENT
# ------------------------------------------------------------

def execute(func):
    func()


def welcome():
    print("Welcome to Python!")


execute(welcome)


# ------------------------------------------------------------
# 3. RETURNING A FUNCTION FROM ANOTHER FUNCTION
# ------------------------------------------------------------

def outer():

    def inner():
        print("Inside inner function")

    return inner


result = outer()
result()


# ------------------------------------------------------------
# 4. BASIC DECORATOR
# ------------------------------------------------------------

def my_decorator(func):

    def wrapper():

        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def say_hello():
    print("Hello Dhiraj!")


say_hello()


# ------------------------------------------------------------
# 5. DECORATOR WITHOUT @ SYMBOL
# ------------------------------------------------------------

def simple_decorator(func):

    def wrapper():
        print("Function started")
        func()
        print("Function ended")

    return wrapper


def display():
    print("Learning Python Decorators")


display = simple_decorator(display)

display()


# ------------------------------------------------------------
# 6. DECORATOR WITH FUNCTION ARGUMENTS
# ------------------------------------------------------------

def argument_decorator(func):

    def wrapper(*args, **kwargs):

        print("Function is executing")

        func(*args, **kwargs)

    return wrapper


@argument_decorator
def student(name, age):
    print("Name:", name)
    print("Age:", age)


student("Dhiraj", 22)


# ------------------------------------------------------------
# 7. DECORATOR WITH RETURN VALUE
# ------------------------------------------------------------

def return_decorator(func):

    def wrapper(*args, **kwargs):

        print("Calculating result...")

        result = func(*args, **kwargs)

        print("Calculation completed")

        return result

    return wrapper


@return_decorator
def add(a, b):
    return a + b


print("Addition:", add(10, 20))


# ------------------------------------------------------------
# 8. FUNCTOOLS WRAPS
# ------------------------------------------------------------

def metadata_decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@metadata_decorator
def information():
    """This function displays information."""
    print("Python Decorators")


information()

print("Function Name:", information.__name__)
print("Documentation:", information.__doc__)


# ------------------------------------------------------------
# 9. DECORATOR WITH ARGUMENTS
# ------------------------------------------------------------

def repeat(n):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            for i in range(n):
                print("Execution:", i + 1)
                func(*args, **kwargs)

        return wrapper

    return decorator


@repeat(3)
def greeting():
    print("Hello Dhiraj!")


greeting()


# ------------------------------------------------------------
# 10. MULTIPLE DECORATORS
# ------------------------------------------------------------

def decorator_one(func):

    @wraps(func)
    def wrapper():
        print("Decorator One - Before")
        func()
        print("Decorator One - After")

    return wrapper


def decorator_two(func):

    @wraps(func)
    def wrapper():
        print("Decorator Two - Before")
        func()
        print("Decorator Two - After")

    return wrapper


@decorator_one
@decorator_two
def message_function():
    print("Original Function")


message_function()


# ------------------------------------------------------------
# 11. CLASS DECORATOR
# ------------------------------------------------------------

def add_method(cls):

    def welcome(self):
        print("Welcome to Python!")

    cls.welcome = welcome

    return cls


@add_method
class Student:
    pass


s = Student()
s.welcome()


# ------------------------------------------------------------
# 12. STATICMETHOD DECORATOR
# ------------------------------------------------------------

class College:

    @staticmethod
    def college_name():
        print("ABC College")


College.college_name()


# ------------------------------------------------------------
# 13. CLASSMETHOD DECORATOR
# ------------------------------------------------------------

class School:

    school_name = "ABC School"

    @classmethod
    def show_school(cls):
        print("School:", cls.school_name)


School.show_school()


# ------------------------------------------------------------
# 14. PROPERTY DECORATOR
# ------------------------------------------------------------

class Person:

    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name


person = Person("Dhiraj")

print("Person Name:", person.name)


# ------------------------------------------------------------
# 15. EXECUTION TIME DECORATOR
# ------------------------------------------------------------

def calculate_time(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        print("Execution Time:", end - start, "seconds")

        return result

    return wrapper


@calculate_time
def process_data():

    time.sleep(2)

    print("Processing completed")


process_data()


# ------------------------------------------------------------
# 16. LOGGING DECORATOR
# ------------------------------------------------------------

def logging_decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        print("Function Name:", func.__name__)
        print("Arguments:", args)
        print("Keyword Arguments:", kwargs)

        result = func(*args, **kwargs)

        print("Return Value:", result)

        return result

    return wrapper


@logging_decorator
def multiply(a, b):
    return a * b


multiply(10, 20)


# ------------------------------------------------------------
# 17. EXCEPTION HANDLING DECORATOR
# ------------------------------------------------------------

def exception_handler(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        try:
            return func(*args, **kwargs)

        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")

        except Exception as e:
            print("Error:", e)

    return wrapper


@exception_handler
def divide(a, b):
    return a / b


print("Division:", divide(10, 2))
divide(10, 0)


# ------------------------------------------------------------
# 18. AUTHENTICATION DECORATOR
# ------------------------------------------------------------

def login_required(func):

    @wraps(func)
    def wrapper(is_logged_in, *args, **kwargs):

        if not is_logged_in:
            print("Access denied! Please login first.")
            return None

        print("Authentication successful!")

        return func(*args, **kwargs)

    return wrapper


@login_required
def dashboard():
    print("Welcome to your dashboard!")


dashboard(False)
dashboard(True)


# ------------------------------------------------------------
# 19. CACHING DECORATOR - BUILT-IN
# ------------------------------------------------------------

from functools import lru_cache


@lru_cache(maxsize=128)
def square(n):
    print("Calculating square...")
    return n * n


print("Square:", square(5))
print("Square:", square(5))  # Uses cached result


# ------------------------------------------------------------
# 20. DECORATOR WITH A CLASS METHOD
# ------------------------------------------------------------

class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def description(cls):
        print("Class:", cls.__name__)


print("Result:", Calculator.add(10, 20))
Calculator.description()


