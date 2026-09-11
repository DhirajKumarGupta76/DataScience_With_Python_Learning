# ==========================================================
# PYTHON TUPLE - COMPLETE GUIDE
# ==========================================================

# A tuple is an ordered, immutable collection of elements.

# 👉 Immutable = cannot be changed after creation
# -------------------------------
# 1. Creating Tuples
# -------------------------------

empty_tuple = ()  # Empty tuple

t1 = (10, 20, 30, 40)  # Integer tuple

t2 = ("Python", "Java", "C++")  # String tuple

t3 = (10, "Hello", 3.14, True)  # Mixed datatype tuple

t4 = 10, 20, 30  # Tuple without parentheses (packing)

single_element = (10,)  # Single element tuple (IMPORTANT comma)

print(empty_tuple)
print(t1)
print(t2)
print(t3)
print(t4)
print(single_element)

print("="*50)

# -------------------------------
# 2. Accessing Elements
# -------------------------------

print(t1[0])     # First element
print(t1[-1])    # Last element
print(t1[1:3])   # Slicing

print("="*50)

# -------------------------------
# 3. Tuple is Immutable
# -------------------------------

# t1[0] = 100   ❌ ERROR (cannot modify)

print("Tuples are immutable, so elements cannot be changed")

print("="*50)

# -------------------------------
# 4. Tuple Operations
# -------------------------------

a = (1, 2, 3)
b = (4, 5, 6)

# Concatenation
c = a + b
print(c)

# Repetition
print(a * 3)

print("="*50)

# -------------------------------
# 5. Useful Functions
# -------------------------------

numbers = (5, 2, 9, 1, 7)

print(len(numbers))   # Length
print(max(numbers))   # Maximum
print(min(numbers))   # Minimum
print(sum(numbers))   # Sum

print("="*50)

# -------------------------------
# 6. Count and Index
# -------------------------------

t = (1, 2, 3, 2, 2, 4)

print(t.count(2))   # Count occurrences
print(t.index(3))   # First index of value

print("="*50)

# -------------------------------
# 7. Membership Operator
# -------------------------------

print(3 in t)
print(10 not in t)

print("="*50)

# -------------------------------
# 8. Iterating Through Tuple
# -------------------------------

fruits = ("Apple", "Banana", "Mango")

for fruit in fruits:
    print(fruit)

print()

for index, value in enumerate(fruits):
    print(index, value)

print("="*50)

# -------------------------------
# 9. Tuple Packing & Unpacking
# -------------------------------

student = ("Dhiru", 21, "CSE")

name, age, branch = student

print(name)
print(age)
print(branch)

print("="*50)

# -------------------------------
# 10. Nested Tuple
# -------------------------------

matrix = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

print(matrix)
print(matrix[1])
print(matrix[1][2])

print("="*50)

# -------------------------------
# 11. Converting Tuple
# -------------------------------

t = (1, 2, 3)

# Tuple to List
lst = list(t)
lst.append(4)

print(lst)

# List to Tuple
new_tuple = tuple(lst)
print(new_tuple)

print("="*50)

# -------------------------------
# 12. Deleting Tuple
# -------------------------------

temp = (1, 2, 3)
del temp

# print(temp)  # ERROR (tuple deleted)

print("="*50)

# -------------------------------
# 13. Why Tuple is Faster?
# -------------------------------

print("Tuples are faster than lists because they are immutable and use less memory.")

print("="*50)

# -------------------------------
# 14. Real-world Example
# -------------------------------

# Coordinates (should not change)
location = (28.6139, 77.2090)  # Delhi latitude & longitude

print("Latitude:", location[0])
print("Longitude:", location[1])

print("="*50)

print("End of Tuple Tutorial")