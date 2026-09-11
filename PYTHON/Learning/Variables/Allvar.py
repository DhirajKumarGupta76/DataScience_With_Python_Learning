"""
Python Data Types Demo
Author: Dhiru
Description:
This program demonstrates the most common built-in data types in Python.
"""

# ==========================
# 1. Integer (int)
# ==========================
age = 21
print("Integer:", age)
print("Type:", type(age))
print()

# ==========================
# 2. Float (float)
# ==========================
price = 99.99
print("Float:", price)
print("Type:", type(price))
print()

# ==========================
# 3. String (str)
# ==========================
name = "Dhiru"
print("String:", name)
print("Type:", type(name))
print()

# ==========================
# 4. Boolean (bool)
# ==========================
is_student = True
print("Boolean:", is_student)
print("Type:", type(is_student))
print()

# ==========================
# 5. Complex Number (complex)
# ==========================
complex_num = 3 + 4j
print("Complex Number:", complex_num)
print("Real Part:", complex_num.real)
print("Imaginary Part:", complex_num.imag)
print("Type:", type(complex_num))
print()

# ==========================
# 6. List (Mutable)
# ==========================
fruits = ["Apple", "Banana", "Mango"]
print("List:", fruits)

# Modify list
fruits.append("Orange")
print("After Append:", fruits)
print("Type:", type(fruits))
print()

# ==========================
# 7. Tuple (Immutable)
# ==========================
colors = ("Red", "Green", "Blue")
print("Tuple:", colors)
print("Type:", type(colors))
print()

# ==========================
# 8. Set (Unique Values)
# ==========================
numbers = {1, 2, 3, 4, 5, 5, 5}
print("Set:", numbers)     # Duplicate values removed automatically
print("Type:", type(numbers))
print()

# ==========================
# 9. Dictionary (Key-Value Pair)
# ==========================
student = {
    "Name": "Dhiru",
    "Age": 21,
    "Course": "B.Tech"
}

print("Dictionary:", student)
print("Student Name:", student["Name"])
print("Type:", type(student))
print()

# ==========================
# 10. Range
# ==========================
numbers = range(1, 6)

print("Range:", list(numbers))
print("Type:", type(numbers))
print()

# ==========================
# 11. Bytes (Immutable Binary)
# ==========================
data = b"Python"

print("Bytes:", data)
print("Type:", type(data))
print()

# ==========================
# 12. Bytearray (Mutable Binary)
# ==========================
data = bytearray(b"Hello")

print("Before:", data)

# Change first character (H -> Y)
data[0] = ord("Y")

print("After:", data)
print("Type:", type(data))
print()

# ==========================
# 13. Memoryview
# ==========================
memory = memoryview(bytes(5))

print("Memoryview:", memory)
print("Type:", type(memory))
print()

# ==========================
# 14. NoneType
# ==========================
x = None

print("None Value:", x)
print("Type:", type(x))
print()

# ==========================
# Multiple Variable Assignment
# ==========================
a = b = c = 100

print("Multiple Assignment:")
print(a, b, c)
print()

# ==========================
# Multiple Values
# ==========================
x, y, z = 10, 20, 30

print("x =", x)
print("y =", y)
print("z =", z)
print()

# ==========================
# Variable Swapping
# ==========================
x = 5
y = 10

print("Before Swap:", x, y)

x, y = y, x

print("After Swap :", x, y)
print()

# ==========================
# Type Conversion
# ==========================
num = "100"

print("Original:", num, type(num))

print("Convert to int:", int(num))
print("Convert to float:", float(num))
print("Convert to bool:", bool(num))
print("Convert to str:", str(500))
print()

# ==========================
# Check Type
# ==========================
value = 50

print("Value:", value)
print("Type:", type(value))
print()

# ==========================
# Variable Naming Examples
# ==========================
student_name = "Rahul"
_marks = 95
PI = 3.14159

print(student_name)
print(_marks)
print(PI)
print()

# ==========================
# End of Program
# ==========================
print("🎉 Congratulations! You learned the most common Python data types.")