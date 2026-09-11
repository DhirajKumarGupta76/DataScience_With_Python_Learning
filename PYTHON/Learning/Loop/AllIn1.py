# ==========================================================
#              LOOPS IN PYTHON (COMPLETE NOTES)
#        All Concepts + Examples + Comments in One File
# ==========================================================

# A loop executes a block of code repeatedly.
#
# Python provides two loops:
# 1. for loop   -> Used when number of iterations is known.
# 2. while loop -> Used when iterations depend on a condition.

# ==========================================================
# 1. FOR LOOP
# ==========================================================

print("========== FOR LOOP ==========")

# Syntax:
#
# for variable in iterable:
#     statements

# Example 1

for i in range(5):
    print(i)

# Output
# 0 1 2 3 4


# ==========================================================
# 2. range() Function
# ==========================================================

# range(stop)

print("\nrange(stop)")

for i in range(5):
    print(i)

# Output
# 0 1 2 3 4


# range(start, stop)

print("\nrange(start, stop)")

for i in range(2,7):
    print(i)

# Output
# 2 3 4 5 6


# range(start, stop, step)

print("\nrange(start, stop, step)")

for i in range(2,11,2):
    print(i)

# Output
# 2 4 6 8 10


# Negative Step

print("\nReverse Loop")

for i in range(10,0,-1):
    print(i)

# Output
# 10 9 8 ... 1


# ==========================================================
# 3. FOR LOOP WITH LIST
# ==========================================================

print("\n========== List ==========")

fruits = ["Apple","Banana","Mango"]

for fruit in fruits:
    print(fruit)


# ==========================================================
# 4. FOR LOOP WITH STRING
# ==========================================================

print("\n========== String ==========")

name = "Python"

for ch in name:
    print(ch)


# ==========================================================
# 5. FOR LOOP WITH TUPLE
# ==========================================================

print("\n========== Tuple ==========")

numbers = (10,20,30)

for num in numbers:
    print(num)


# ==========================================================
# 6. FOR LOOP WITH SET
# ==========================================================

print("\n========== Set ==========")

colors = {"Red","Green","Blue"}

for color in colors:
    print(color)


# ==========================================================
# 7. FOR LOOP WITH DICTIONARY
# ==========================================================

print("\n========== Dictionary ==========")

student = {
    "Name":"Rahul",
    "Age":20,
    "Marks":90
}

# Keys

print("\nDictionary Keys")

for key in student:
    print(key)

# Values

print("\nDictionary Values")

for value in student.values():
    print(value)

# Key + Value

print("\nDictionary Key & Value")

for key,value in student.items():
    print(key,"=",value)


# ==========================================================
# 8. WHILE LOOP
# ==========================================================

print("\n========== WHILE LOOP ==========")

# Syntax
#
# while condition:
#     statements

i = 1

while i <= 5:
    print(i)
    i += 1


# ==========================================================
# 9. INFINITE LOOP
# ==========================================================

# while True:
#     print("Infinite Loop")

# Stop using Ctrl + C


# ==========================================================
# 10. NESTED LOOP
# ==========================================================

print("\n========== Nested Loop ==========")

for i in range(1,4):
    for j in range(1,4):
        print(i,j)


# ==========================================================
# 11. break
# ==========================================================

print("\n========== break ==========")

for i in range(1,10):

    if i==5:
        break

    print(i)

# Stops loop immediately


# ==========================================================
# 12. continue
# ==========================================================

print("\n========== continue ==========")

for i in range(1,6):

    if i==3:
        continue

    print(i)

# Skips current iteration


# ==========================================================
# 13. pass
# ==========================================================

print("\n========== pass ==========")

for i in range(3):
    pass

print("Loop Finished")


# ==========================================================
# 14. else with Loop
# ==========================================================

print("\n========== else ==========")

for i in range(5):
    print(i)
else:
    print("Loop Completed Successfully")

# else runs only if break is NOT executed.


# ==========================================================
# 15. SUM OF NUMBERS
# ==========================================================

print("\n========== Sum ==========")

sum = 0

for i in range(1,11):
    sum += i

print(sum)


# ==========================================================
# 16. EVEN NUMBERS
# ==========================================================

print("\n========== Even Numbers ==========")

for i in range(2,21,2):
    print(i)


# ==========================================================
# 17. ODD NUMBERS
# ==========================================================

print("\n========== Odd Numbers ==========")

for i in range(1,20,2):
    print(i)


# ==========================================================
# 18. MULTIPLICATION TABLE
# ==========================================================

print("\n========== Table ==========")

num = 5

for i in range(1,11):
    print(num,"x",i,"=",num*i)


# ==========================================================
# 19. FACTORIAL
# ==========================================================

print("\n========== Factorial ==========")

n = 5
fact = 1

for i in range(1,n+1):
    fact *= i

print(fact)


# ==========================================================
# 20. REVERSE STRING
# ==========================================================

print("\n========== Reverse ==========")

text = "Python"

for ch in reversed(text):
    print(ch)


# ==========================================================
# 21. COUNT CHARACTERS
# ==========================================================

print("\n========== Count Characters ==========")

count = 0

for ch in text:
    count += 1

print(count)


# ==========================================================
# 22. FIND LARGEST NUMBER
# ==========================================================

print("\n========== Largest ==========")

numbers = [12,45,67,23,89,11]

largest = numbers[0]

for num in numbers:

    if num > largest:
        largest = num

print(largest)


# ==========================================================
# 23. FIND SMALLEST NUMBER
# ==========================================================

print("\n========== Smallest ==========")

smallest = numbers[0]

for num in numbers:

    if num < smallest:
        smallest = num

print(smallest)


# ==========================================================
# 24. PRINT PATTERN
# ==========================================================

print("\n========== Pattern ==========")

for i in range(1,6):
    print("*"*i)


# Output
#
# *
# **
# ***
# ****
# *****


# ==========================================================
# 25. LOOP WITH enumerate()
# ==========================================================

print("\n========== enumerate ==========")

fruits = ["Apple","Banana","Mango"]

for index,value in enumerate(fruits):
    print(index,value)


# ==========================================================
# 26. LOOP WITH zip()
# ==========================================================

print("\n========== zip ==========")

names = ["A","B","C"]
marks = [80,90,95]

for name,mark in zip(names,marks):
    print(name,mark)


# ==========================================================
# 27. LIST COMPREHENSION
# ==========================================================

print("\n========== List Comprehension ==========")

square = [x*x for x in range(1,6)]

print(square)


# ==========================================================
# 28. INPUT EXAMPLE
# ==========================================================

# Uncomment

# n = int(input("Enter Number : "))
#
# for i in range(1,n+1):
#     print(i)


# ==========================================================
# 29. LOOP TIME COMPLEXITY
# ==========================================================

# Single Loop      -> O(n)
#
# Nested Loop      -> O(n²)
#
# Triple Loop      -> O(n³)


# ==========================================================
# 30. COMMON MISTAKES
# ==========================================================

# 1. Infinite while loop
#
# i=1
#
# while i<=5:
#     print(i)
#
# (Forgot i+=1)


# 2. Wrong Indentation
#
# for i in range(5):
# print(i)


# Correct
#
# for i in range(5):
#     print(i)


# ==========================================================
# 31. QUICK REVISION
# ==========================================================

# for
# while
# range()
# break
# continue
# pass
# else
# nested loop
# enumerate()
# zip()
# reversed()
# list comprehension

# ==========================================================
# END
# ==========================================================

print("\n===================================")
print("All Loop Concepts Completed")
print("===================================")