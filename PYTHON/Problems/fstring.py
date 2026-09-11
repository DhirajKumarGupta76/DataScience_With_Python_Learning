# ============================================================
#          PYTHON F-STRING COMPLETE DEMO (WITH COMMENTS)
# ============================================================
# f-string (Formatted String Literal)
#
# Introduced in Python 3.6
# Syntax:
# f"Text {variable}"
#
# Advantages:
# 1. Easy to read
# 2. Faster than format()
# 3. Can evaluate expressions
# 4. Can call functions and methods
# ============================================================


# -------------------------------
# Basic Variables
# -------------------------------

name = "Birendra"
age = 20
branch = "CSE(AIML)"
cgpa = 8.45
salary = 35000.75

print("========== BASIC EXAMPLES ==========")

# Display variables
print(f"My name is {name}")
print(f"My age is {age}")
print(f"My branch is {branch}")
print(f"My CGPA is {cgpa}")
print(f"My salary is ₹{salary}")



# -------------------------------
# Multiple Variables
# -------------------------------

print("\n========== MULTIPLE VARIABLES ==========")

print(f"Name : {name}")
print(f"Age  : {age}")
print(f"Branch : {branch}")
print(f"CGPA : {cgpa}")



# -------------------------------
# Mathematical Operations
# -------------------------------

a = 20
b = 7

print("\n========== MATHEMATICAL OPERATIONS ==========")

print(f"{a} + {b} = {a+b}")
print(f"{a} - {b} = {a-b}")
print(f"{a} * {b} = {a*b}")
print(f"{a} / {b} = {a/b}")
print(f"{a} // {b} = {a//b}")
print(f"{a} % {b} = {a%b}")
print(f"{a} ** {b} = {a**b}")



# -------------------------------
# Expressions
# -------------------------------

num = 9

print("\n========== EXPRESSIONS ==========")

print(f"Square of {num} = {num**2}")
print(f"Cube of {num} = {num**3}")
print(f"Half of {num} = {num/2}")



# -------------------------------
# Boolean Expressions
# -------------------------------

print("\n========== BOOLEAN EXPRESSIONS ==========")

print(f"{a} > {b} = {a>b}")
print(f"{a} < {b} = {a<b}")
print(f"{a} == {b} = {a==b}")
print(f"{a} != {b} = {a!=b}")



# -------------------------------
# Conditional Expression
# -------------------------------

marks = 85

print("\n========== IF ELSE INSIDE F-STRING ==========")

print(f"Result : {'Pass' if marks >= 33 else 'Fail'}")



# -------------------------------
# Calling Functions
# -------------------------------

text = "python programming"

print("\n========== FUNCTION CALLS ==========")

print(f"Upper Case : {text.upper()}")
print(f"Lower Case : {text.lower()}")
print(f"Title Case : {text.title()}")
print(f"Length : {len(text)}")



# -------------------------------
# Number Formatting
# -------------------------------

pi = 3.1415926535

print("\n========== NUMBER FORMATTING ==========")

print(f"Original : {pi}")
print(f"2 Decimal : {pi:.2f}")
print(f"3 Decimal : {pi:.3f}")
print(f"5 Decimal : {pi:.5f}")



# -------------------------------
# Percentage
# -------------------------------

marks = 456
total = 500
percentage = marks / total * 100

print("\n========== PERCENTAGE ==========")

print(f"Percentage = {percentage:.2f}%")



# -------------------------------
# Scientific Notation
# -------------------------------

number = 1234567

print("\n========== SCIENTIFIC NOTATION ==========")

print(f"{number:e}")
print(f"{number:.2e}")



# -------------------------------
# Comma Separator
# -------------------------------

salary = 1250000

print("\n========== COMMA SEPARATOR ==========")

print(f"Salary = ₹{salary:,}")



# -------------------------------
# Alignment
# -------------------------------

print("\n========== ALIGNMENT ==========")

word = "Python"

# Left Align
print(f"|{word:<20}|")

# Right Align
print(f"|{word:>20}|")

# Center Align
print(f"|{word:^20}|")



# -------------------------------
# Fill Character
# -------------------------------

print("\n========== FILL CHARACTER ==========")

print(f"|{word:*<20}|")
print(f"|{word:*>20}|")
print(f"|{word:*^20}|")



# -------------------------------
# Access List
# -------------------------------

fruits = ["Apple", "Banana", "Mango"]

print("\n========== LIST ==========")

print(f"First Fruit : {fruits[0]}")
print(f"Second Fruit : {fruits[1]}")
print(f"Third Fruit : {fruits[2]}")



# -------------------------------
# Access Dictionary
# -------------------------------

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE"
}

print("\n========== DICTIONARY ==========")

print(f"Name : {student['name']}")
print(f"Age : {student['age']}")
print(f"Branch : {student['branch']}")



# -------------------------------
# Method Chaining
# -------------------------------

name = "birendra"

print("\n========== METHOD CHAINING ==========")

print(f"{name.upper()}")
print(f"{name.capitalize()}")
print(f"{name.title()}")



# -------------------------------
# String Length
# -------------------------------

print("\n========== STRING LENGTH ==========")

print(f"Length of '{name}' is {len(name)}")



# -------------------------------
# Escape Characters
# -------------------------------

print("\n========== ESCAPE CHARACTERS ==========")

print(f"Hello\n{name}")
print(f"Python\tProgramming")



# -------------------------------
# Input Example
# -------------------------------

print("\n========== INPUT EXAMPLE ==========")

user_name = input("Enter Name : ")
user_age = int(input("Enter Age : "))

print(f"Hello {user_name}, you are {user_age} years old.")



# -------------------------------
# Student Report
# -------------------------------

print("\n========== STUDENT REPORT ==========")

student_name = "Amit"
roll = 101
branch = "CSE"
cgpa = 8.75

print(f"""
Name   : {student_name}
Roll   : {roll}
Branch : {branch}
CGPA   : {cgpa}
Result : {'Pass' if cgpa >= 6 else 'Fail'}
""")



# -------------------------------
# Invoice
# -------------------------------

print("\n========== SHOPPING BILL ==========")

item = "Laptop"
price = 55000
quantity = 2
total = price * quantity

print(f"""
Item       : {item}
Price      : ₹{price:,}
Quantity   : {quantity}
--------------------------
Total Bill : ₹{total:,}
""")



# -------------------------------
# Table Formatting
# -------------------------------

print("\n========== TABLE ==========")

print(f"{'Name':<15}{'Age':<10}{'Branch':<15}")

print("-"*40)

print(f"{'Rahul':<15}{20:<10}{'CSE':<15}")
print(f"{'Aman':<15}{21:<10}{'ECE':<15}")
print(f"{'Rohit':<15}{22:<10}{'IT':<15}")



# -------------------------------
# Nested Expressions
# -------------------------------

x = 10
y = 5

print("\n========== NESTED EXPRESSIONS ==========")

print(f"Maximum = {x if x>y else y}")
print(f"Minimum = {x if x<y else y}")



# -------------------------------
# Date Example
# -------------------------------

day = 27
month = 6
year = 2026

print("\n========== DATE ==========")

print(f"Today's Date : {day:02}/{month:02}/{year}")



# -------------------------------
# Time Example
# -------------------------------

hour = 9
minute = 5
second = 8

print("\n========== TIME ==========")

print(f"Current Time : {hour:02}:{minute:02}:{second:02}")



# -------------------------------
# Final Message
# -------------------------------

print("\n========== END OF F-STRING DEMO ==========")
print(f"Congratulations {user_name}! You have learned Python f-Strings successfully.")