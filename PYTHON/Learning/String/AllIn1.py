# ============================================================
#               PYTHON STRING - COMPLETE DEMO
# ============================================================
# A string is a sequence of characters.
# Strings are enclosed in:
# 1. Single Quotes     -> 'Python'
# 2. Double Quotes     -> "Python"
# 3. Triple Quotes     -> """Python"""
#
# Strings are IMMUTABLE.
# Immutable means once created, characters cannot be modified.
# ============================================================


# -------------------------------
# Creating Strings
# -------------------------------

str1 = 'Python'
str2 = "Programming"

# Triple quote string (Multi-line String)
str3 = """Welcome
to
Python"""

print("Single Quote :", str1)
print("Double Quote :", str2)
print("Triple Quote :")
print(str3)


# -------------------------------
# Type of String
# -------------------------------

print("\nType :", type(str1))


# -------------------------------
# Length of String
# -------------------------------

print("\nLength :", len(str1))


# -------------------------------
# Indexing
# Positive Index
# -------------------------------

print("\nPositive Indexing")
print(str1[0])      # P
print(str1[1])      # y
print(str1[2])      # t
print(str1[3])      # h
print(str1[4])      # o
print(str1[5])      # n


# -------------------------------
# Negative Indexing
# -------------------------------

print("\nNegative Indexing")
print(str1[-1])     # n
print(str1[-2])     # o
print(str1[-3])     # h
print(str1[-4])     # t
print(str1[-5])     # y
print(str1[-6])     # P


# -------------------------------
# String Slicing
# Syntax
# string[start:stop:step]
# -------------------------------

print("\nSlicing")

print(str1[0:3])      # Pyt from 0  to 2 index
print(str1[1:5])      # ytho
print(str1[:4])       # Pyth from 0 to 3 index
print(str1[2:])       # thon
print(str1[:])        # Entire String

print(str1[::2])      # Pto
print(str1[1::2])     # yhn

print(str1[::-1])     # Reverse String


# -------------------------------
# String Concatenation
# -------------------------------

first = "Hello"
second = "World"

print("\nConcatenation")
print(first + " " + second)


# -------------------------------
# String Repetition
# -------------------------------

print("\nRepetition")
print("Python " * 3)


# -------------------------------
# Membership Operators
# -------------------------------

print("\nMembership")

print("Py" in str1)
print("Java" in str1)
print("Java" not in str1)


# -------------------------------
# Traversing String
# -------------------------------

print("\nTraversing")

for ch in str1:
    print(ch)


# -------------------------------
# String Comparison
# -------------------------------

print("\nComparison")

print("apple" == "apple")
print("apple" != "banana")
print("apple" < "banana")
print("dog" > "cat")


# -------------------------------
# Upper Lower Title
# -------------------------------

text = "python programming"

print("\nUpper :", text.upper())
print("Lower :", text.lower())
print("Title :", text.title())
print("Capitalize :", text.capitalize())
print("Swapcase :", text.swapcase())


# -------------------------------
# Strip Functions
# -------------------------------

text = "     Python     "

print("\nStrip :", text.strip())
print("Left Strip :", text.lstrip())
print("Right Strip :", text.rstrip())


# -------------------------------
# Replace
# -------------------------------

text = "Python Programming"

print("\nReplace")
print(text.replace("Python", "Java"))


# -------------------------------
# Find
# -------------------------------

print("\nFind")

print(text.find("Pro"))
print(text.find("Java"))


# -------------------------------
# Index
# -------------------------------

print("\nIndex")

print(text.index("Programming"))

# Uncomment below line to see error
# print(text.index("Java"))


# -------------------------------
# Count
# -------------------------------

word = "banana"

print("\nCount")
print(word.count("a"))
print(word.count("na"))


# -------------------------------
# Startswith Endswith
# -------------------------------

print("\nStartswith / Endswith")

print(str1.startswith("Py"))
print(str1.endswith("on"))


# -------------------------------
# Split
# -------------------------------

sentence = "Python Java C++ SQL"

print("\nSplit")
print(sentence.split())


# -------------------------------
# Join
# -------------------------------

languages = ["Python", "Java", "C++", "SQL"]

print("\nJoin")
print("-".join(languages))


# -------------------------------
# Checking Functions
# -------------------------------

print("\nChecking Functions")

print("Python".isalpha())
print("12345".isdigit())
print("Python123".isalnum())
print("python".islower())
print("PYTHON".isupper())
print("     ".isspace())


# -------------------------------
# Escape Characters
# -------------------------------

print("\nEscape Characters")

print("Hello\nWorld")
print("Python\tProgramming")
print("He said \"Hello\"")
print('It\'s Python')
print("C:\\Users\\Admin")


# -------------------------------
# Raw String
# -------------------------------

path = r"C:\Users\Admin\Desktop"

print("\nRaw String")
print(path)


# -------------------------------
# String Formatting
# -------------------------------

name = "Rahul"
age = 22
salary = 50000

print("\nFormatting")

# Using +
print("Name : " + name)

# Using format()
print("Name : {} Age : {}".format(name, age))

# Using f-string (Recommended)
print(f"Name : {name} Age : {age} Salary : {salary}")


# -------------------------------
# Built-in Functions
# -------------------------------

print("\nBuilt-in Functions")

print(len(str1))
print(max(str1))
print(min(str1))
print(sorted(str1))


# -------------------------------
# ord() and chr()
# -------------------------------

print("\nASCII / Unicode")

print(ord('A'))
print(chr(65))


# -------------------------------
# String Immutability
# -------------------------------

print("\nImmutability")

name = "Python"

# Uncomment below line to see error

# name[0] = 'J'

name = "Jython"

print(name)


# -------------------------------
# Reverse String
# -------------------------------

print("\nReverse")

text = "Programming"

print(text[::-1])


# -------------------------------
# Palindrome
# -------------------------------

print("\nPalindrome")

text = "madam"

if text == text[::-1]:
    print(text, "is Palindrome")
else:
    print(text, "is Not Palindrome")


# -------------------------------
# Count Vowels
# -------------------------------

print("\nCount Vowels")

text = "Programming"

count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Total Vowels :", count)


# -------------------------------
# Remove Spaces
# -------------------------------

print("\nRemove Spaces")

text = "Python Programming Language"

print(text.replace(" ", ""))


# -------------------------------
# Reverse Words
# -------------------------------

print("\nReverse Words")

sentence = "Python is Awesome"

words = sentence.split()

words.reverse()

print(" ".join(words))


# -------------------------------
# Convert String into List
# -------------------------------

print("\nString to List")

text = "Python"

print(list(text))


# -------------------------------
# Character Frequency
# -------------------------------

print("\nCharacter Frequency")

text = "banana"

for ch in set(text):
    print(ch, ":", text.count(ch))


# -------------------------------
# String Traversal using Index
# -------------------------------

print("\nTraversal using Index")

for i in range(len(str1)):
    print(i, "=", str1[i])


# -------------------------------
# Ends
# -------------------------------

print("\n===== End of Python String Demonstration =====")