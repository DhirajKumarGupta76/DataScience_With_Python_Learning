

a = 24

print(a)       # Output: 24
print("a")     # Output: a

# Difference:
# print(a)   -> prints the value stored in variable a
# print("a") -> prints the literal character a


# ==========================================
# 2. VARIABLE REASSIGNMENT
# ==========================================

a = 24
print(a)       # Output: 24

a = 23
print(a)       # Output: 23

# Python allows us to change the value of a variable.


# ==========================================
# 3. DYNAMIC TYPING
# ==========================================

x = 100
print(type(x))       # <class 'int'>

x = "Dhiraj"
print(type(x))       # <class 'str'>

x = 23.5
print(type(x))       # <class 'float'>

# Same variable can store different data types.


# ==========================================
# 4. TYPE CASTING: INT TO STRING
# ==========================================

a = 23
b = "dhiraj"

print(str(a) + b)    # Output: 23dhiraj

# int -> str
# Both values become strings, so + performs concatenation.


# ==========================================
# 5. TYPE CASTING: STRING TO INT
# ==========================================

c = 23
b = "45"

print(c + int(b))    # Output: 68

# str -> int
# Both values become integers, so + performs addition.


# ==========================================
# 6. DIFFERENCE BETWEEN + AND ,
# ==========================================

a = 23
b = "Dhiraj"

print(a, b)          # Output: 23 Dhiraj
print(str(a) + b)    # Output: 23Dhiraj

# Comma separates values in print().
# + combines compatible values.


# ==========================================
# 7. TYPE CASTING BETWEEN DATA TYPES
# ==========================================

num = 25

print(float(num))    # 25.0
print(str(num))      # 25
print(bool(num))     # True

price = 45.8

print(int(price))    # 45 (decimal part removed)


# ==========================================
# 8. BOOLEAN TYPE CASTING
# ==========================================

print(bool(0))       # False
print(bool(1))       # True
print(bool(""))      # False
print(bool("0"))     # True
print(bool("False")) # True
print(bool([]))      # False
print(bool([1, 2]))  # True


# ==========================================
# 9. MULTIPLE VARIABLE ASSIGNMENT
# ==========================================

a, b, c = 10, 20, 30

print(a)             # 10
print(b)             # 20
print(c)             # 30

# Same value to multiple variables

x = y = z = 100

print(x, y, z)       # 100 100 100


# ==========================================
# 10. SWAPPING VARIABLES
# ==========================================

a = 10
b = 20

a, b = b, a

print(a)             # 20
print(b)             # 10


# ==========================================
# 11. INPUT AND TYPE CASTING
# ==========================================

# input() always returns a string.

age = input("Enter your age: ")

print(type(age))     # <class 'str'>

age = int(age)

print(type(age))     # <class 'int'>


# ==========================================
# 12. ADDITION VS CONCATENATION
# ==========================================

print(10 + 20)             # 30
print("10" + "20")         # 1020
print(int("10") + 20)      # 30
print(str(10) + str(20))   # 1020


# ==========================================
# 13. ERROR HANDLING IN TYPE CASTING
# ==========================================

value = "Dhiraj"

try:
    result = int(value)
    print(result)
except ValueError:
    print("Cannot convert this string into an integer!")


# ==========================================
# 14. VARIABLE TYPE CHECKING
# ==========================================

a = 23
b = "Python"
c = 23.5
d = True

print(isinstance(a, int))    # True
print(isinstance(b, str))    # True
print(isinstance(c, float))  # True
print(isinstance(d, bool))   # True




