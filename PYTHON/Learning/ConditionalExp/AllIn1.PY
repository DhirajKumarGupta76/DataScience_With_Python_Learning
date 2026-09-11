# ==========================================================
#            CONDITIONAL EXPRESSIONS IN PYTHON
#          (Complete Notes with Examples)
# ==========================================================

# ----------------------------------------------------------
# 1. Comparison Operators
# ----------------------------------------------------------
# ==  Equal To
# !=  Not Equal To
# >   Greater Than
# <   Less Than
# >=  Greater Than or Equal To
# <=  Less Than or Equal To

a = 10
b = 20

print("========== Comparison Operators ==========")

print("a == b :", a == b)
print("a != b :", a != b)
print("a > b  :", a > b)
print("a < b  :", a < b)
print("a >= b :", a >= b)
print("a <= b :", a <= b)


# ----------------------------------------------------------
# 2. Simple if Statement
# ----------------------------------------------------------
print("\n========== Simple if ==========")

age = 20

if age >= 18:
    print("Eligible to Vote")


# ----------------------------------------------------------
# 3. if-else Statement
# ----------------------------------------------------------
print("\n========== if-else ==========")

number = 9

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# ----------------------------------------------------------
# 4. if-elif-else Statement
# ----------------------------------------------------------
print("\n========== if-elif-else ==========")

marks = 82

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")


# ----------------------------------------------------------
# 5. Nested if
# ----------------------------------------------------------
print("\n========== Nested if ==========")

age = 21
citizen = True

if age >= 18:
    if citizen:
        print("Eligible to Vote")
    else:
        print("Not a Citizen")
else:
    print("Too Young")


# ----------------------------------------------------------
# 6. Logical Operators
# ----------------------------------------------------------
print("\n========== Logical Operators ==========")

x = 25
has_id = True

# AND Operator
if x >= 18 and has_id:
    print("AND -> Entry Allowed")

# OR Operator
score = 35
sports = True

if score >= 40 or sports:
    print("OR -> Eligible")

# NOT Operator
logged_in = False

if not logged_in:
    print("NOT -> Please Login")


# ----------------------------------------------------------
# 7. Membership Operators
# ----------------------------------------------------------
print("\n========== Membership Operators ==========")

fruits = ["Apple", "Banana", "Orange"]

if "Apple" in fruits:
    print("Apple Found")

if "Mango" not in fruits:
    print("Mango Not Found")


# ----------------------------------------------------------
# 8. Identity Operators
# ----------------------------------------------------------
print("\n========== Identity Operators ==========")

list1 = [1,2,3]
list2 = list1
list3 = [1,2,3]

print("list1 is list2 :", list1 is list2)
print("list1 is list3 :", list1 is list3)
print("list1 == list3 :", list1 == list3)

# is -> Same Object
# == -> Same Value


# ----------------------------------------------------------
# 9. Truthy and Falsy Values
# ----------------------------------------------------------
print("\n========== Truthy & Falsy ==========")

name = ""

if name:
    print("Name Exists")
else:
    print("Empty String")

numbers = []

if numbers:
    print("List has Data")
else:
    print("Empty List")


# ----------------------------------------------------------
# 10. Chained Comparison
# ----------------------------------------------------------
print("\n========== Chained Comparison ==========")

age = 30

if 18 <= age <= 60:
    print("Working Age")


# ----------------------------------------------------------
# 11. Ternary Operator
# ----------------------------------------------------------
print("\n========== Ternary Operator ==========")

age = 17

status = "Adult" if age >= 18 else "Minor"

print(status)


# ----------------------------------------------------------
# 12. Multiple Ternary Operator
# ----------------------------------------------------------
print("\n========== Multiple Ternary ==========")

marks = 91

grade = (
    "A"
    if marks >= 90
    else "B"
    if marks >= 75
    else "C"
)

print("Grade :", grade)


# ----------------------------------------------------------
# 13. pass Statement
# ----------------------------------------------------------
print("\n========== pass Statement ==========")

x = 10

if x > 5:
    pass

print("Program Continued...")


# ----------------------------------------------------------
# 14. Conditional Expression inside List Comprehension
# ----------------------------------------------------------
print("\n========== List Comprehension ==========")

numbers = [1,2,3,4,5,6]

result = ["Even" if i % 2 == 0 else "Odd" for i in numbers]

print(result)


# ----------------------------------------------------------
# 15. Largest of Two Numbers
# ----------------------------------------------------------
print("\n========== Largest of Two ==========")

a = 15
b = 25

if a > b:
    print(a, "is Greater")
else:
    print(b, "is Greater")


# ----------------------------------------------------------
# 16. Largest of Three Numbers
# ----------------------------------------------------------
print("\n========== Largest of Three ==========")

a = 12
b = 35
c = 18

if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)


# ----------------------------------------------------------
# 17. Positive, Negative or Zero
# ----------------------------------------------------------
print("\n========== Positive Negative Zero ==========")

num = -5

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# ----------------------------------------------------------
# 18. Leap Year
# ----------------------------------------------------------
print("\n========== Leap Year ==========")

year = 2024

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is Leap Year")
else:
    print(year, "is Not Leap Year")


# ----------------------------------------------------------
# 19. One-Line if
# ----------------------------------------------------------
print("\n========== One-Line if ==========")

salary = 50000

if salary > 30000: print("High Salary")


# ----------------------------------------------------------
# 20. Using Boolean Variables
# ----------------------------------------------------------
print("\n========== Boolean Variables ==========")

is_student = True

if is_student:
    print("Student Discount Applied")


# ----------------------------------------------------------
# 21. Input Example
# ----------------------------------------------------------
print("\n========== Input Example ==========")

# Uncomment to use

# age = int(input("Enter Age : "))
#
# if age >= 18:
#     print("Adult")
# else:
#     print("Minor")


# ----------------------------------------------------------
# 22. Indentation Example
# ----------------------------------------------------------
print("\n========== Indentation ==========")

value = 100

if value == 100:
    print("Correct Indentation")
    print("Python uses spaces instead of {}")


# ----------------------------------------------------------
# 23. Common Mistakes
# ----------------------------------------------------------

# Wrong
# if a = 5:
#     print("Hello")

# Correct
if a == 12:
    print("\nUse == for Comparison")

# Wrong
#
# if age > 18
#     print(age)

# Correct
#
# if age > 18:
#     print(age)


# ----------------------------------------------------------
# 24. Combining Multiple Conditions
# ----------------------------------------------------------
print("\n========== Multiple Conditions ==========")

age = 25
salary = 60000
experience = 3

if age >= 18 and salary >= 50000 and experience >= 2:
    print("Eligible for Loan")


# ----------------------------------------------------------
# 25. Short-Circuit Evaluation
# ----------------------------------------------------------
print("\n========== Short Circuit ==========")

x = 5

if x > 0 and x < 10:
    print("Between 1 and 9")


# ----------------------------------------------------------
# END
# ----------------------------------------------------------

print("\n===================================")
print("All Conditional Expression Concepts Completed")
print("===================================")