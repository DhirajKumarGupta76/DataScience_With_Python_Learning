# ==========================================================
# PYTHON LIST - COMPLETE GUIDE
'''
Python Lists (Detailed Guide)

A List in Python is one of the most commonly used data structures. It is used to store multiple items in a single variable.

Features of Lists
Ordered (maintains insertion order)
Mutable (can be changed after creation)
Allows duplicate values
Can store different data types
Supports indexing and slicing
Dynamic size (can grow or shrink)'''
# ==========================================================

# -------------------------------
# 1. Creating Lists
# -------------------------------

empty_list = []                    # Empty list

numbers = [10, 20, 30, 40, 50]     # Integer list

fruits = ["Apple", "Banana", "Mango"]   # String list

mixed = [10, "Python", 3.14, True]      # Mixed datatype list

nested = [1, 2, [3, 4], [5, 6]]         # Nested list

print(empty_list)
print(numbers)
print(fruits)
print(mixed)
print(nested)

print("="*50)

# -------------------------------
# 2. Accessing Elements
# -------------------------------

print(numbers[0])      # First element
print(numbers[2])      # Third element
print(numbers[-1])     # Last element
print(numbers[-2])     # Second last

print("="*50)

# -------------------------------
# 3. Slicing
# -------------------------------

print(numbers[1:4])    # Index 1 to 3
print(numbers[:3])     # Beginning to index 2
print(numbers[2:])     # Index 2 to end
print(numbers[:])      # Entire list
print(numbers[::-1])   # Reverse list

print("="*50)

# -------------------------------
# 4. Updating Elements
# -------------------------------

numbers[0] = 100
print(numbers)

numbers[2] = 999
print(numbers)

print("="*50)

# -------------------------------
# 5. Adding Elements
# -------------------------------

numbers.append(60)         # Add at end
print(numbers)

numbers.insert(1, 500)     # Insert at index
print(numbers)

numbers.extend([70, 80])   # Add multiple elements
print(numbers)

print("="*50)

# -------------------------------
# 6. Removing Elements
# -------------------------------

numbers.remove(500)     # Remove by value
print(numbers)

numbers.pop()           # Remove last element
print(numbers)

numbers.pop(2)          # Remove by index
print(numbers)

del numbers[0]          # Delete element
print(numbers)

print("="*50)

# -------------------------------
# 7. Useful Functions
# -------------------------------

marks = [40, 80, 90, 65, 100]

print(len(marks))       # Length
print(max(marks))       # Maximum
print(min(marks))       # Minimum
print(sum(marks))       # Sum

print("="*50)

# -------------------------------
# 8. Sorting
# -------------------------------

marks.sort()            # Ascending
print(marks)

marks.sort(reverse=True)
print(marks)

print("="*50)

# -------------------------------
# 9. Reverse
# -------------------------------

marks.reverse()
print(marks)

print("="*50)

# -------------------------------
# 10. Count and Index
# -------------------------------

nums = [1,2,3,2,5,2,7]

print(nums.count(2))    # Count occurrences

print(nums.index(5))    # Index of value

print("="*50)

# -------------------------------
# 11. Copying Lists
# -------------------------------

list1 = [1,2,3]

list2 = list1.copy()

print(list1)
print(list2)

print("="*50)

# -------------------------------
# 12. Clearing List
# -------------------------------

temp = [1,2,3]

temp.clear()

print(temp)

print("="*50)

# -------------------------------
# 13. Membership Operator
# -------------------------------

fruits = ["Apple", "Banana", "Mango"]

print("Apple" in fruits)

print("Orange" not in fruits)

print("="*50)

# -------------------------------
# 14. Iterating Through List
# -------------------------------

for fruit in fruits:
    print(fruit)

print()

for index, value in enumerate(fruits):
    print(index, value)

print("="*50)

# -------------------------------
# 15. List Concatenation
# -------------------------------

a = [1,2,3]

b = [4,5,6]

c = a + b

print(c)

print("="*50)

# -------------------------------
# 16. Repetition
# -------------------------------

print([1,2] * 3)

print("="*50)

# -------------------------------
# 17. Nested List
# -------------------------------

matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

print(matrix)

print(matrix[0])

print(matrix[1][2])

print("="*50)

# -------------------------------
# 18. List Comprehension
# -------------------------------

square = [x*x for x in range(10)]

print(square)

even = [x for x in range(20) if x % 2 == 0]

print(even)

odd = [x for x in range(20) if x % 2 != 0]

print(odd)

print("="*50)

# -------------------------------
# 19. Input from User
# -------------------------------

# Take list input
numbers = list(map(int, input("Enter numbers: ").split()))

print(numbers)

print("="*50)

# -------------------------------
# 20. Common Operations
# -------------------------------

nums = [4,8,2,9,1]

print(sorted(nums))     # Returns sorted list

print(nums)             # Original remains same

print(any(nums))        # True if any element is non-zero

print(all(nums))        # True if all elements are True

print("="*50)

# -------------------------------
# 21. Deleting Entire List
# -------------------------------

temp = [1,2,3]

del temp

# print(temp)  # Error because list is deleted

print("="*50)

# -------------------------------
# 22. List Packing and Unpacking
# -------------------------------

values = [10,20,30]

a,b,c = values

print(a)
print(b)
print(c)

print("="*50)

# -------------------------------
# 23. Aliasing vs Copy
# -------------------------------

list1 = [1,2,3]

list2 = list1      # Same object

list3 = list1.copy()   # New object

list1.append(100)

print(list1)
print(list2)
print(list3)

print("="*50)

# -------------------------------
# 24. List of Strings
# -------------------------------

languages = ["Python","Java","C++","JavaScript"]

for language in languages:
    print(language)

print("="*50)

# -------------------------------
# 25. Practice Examples
# -------------------------------

numbers = [5,3,8,6,1]

print("Largest:", max(numbers))

print("Smallest:", min(numbers))

print("Sum:", sum(numbers))

print("Average:", sum(numbers)/len(numbers))

numbers.sort()

print("Sorted:", numbers)

numbers.reverse()

print("Reverse:", numbers)

print("="*50)

print("End of Python List Tutorial")