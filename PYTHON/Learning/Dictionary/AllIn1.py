# ==============================
# DICTIONARY IN PYTHON (FULL DEMO)
# ==============================

# 1. Creating dictionary
student = {
    "name": "Dhiru",
    "age": 20,
    "branch": "CSE"
}

print("Initial Dictionary:", student)

# 2. Accessing values
print("\nAccessing values:")
print("Name:", student["name"])        # direct access
print("Age:", student.get("age"))      # safe access

# 3. Adding new key-value pair
student["college"] = "ABC College"
print("\nAfter Adding:", student)

# 4. Updating existing value
student["age"] = 21
print("\nAfter Updating Age:", student)

# 5. Removing elements
student.pop("branch")   # remove using pop
print("\nAfter pop():", student)

# del keyword remove
del student["college"]
print("After del:", student)

# 6. Looping through dictionary
print("\nLooping through dictionary:")
for key, value in student.items():
    print(key, ":", value)

# 7. Dictionary methods
print("\nDictionary Methods:")
print("Keys:", student.keys())       # all keys
print("Values:", student.values())   # all values
print("Items:", student.items())     # key-value pairs

# 8. Copying dictionary
new_dict = student.copy()
print("\nCopied Dictionary:", new_dict)

# 9. Clearing dictionary
new_dict.clear()
print("After clear():", new_dict)

# 10. Nested dictionary (dictionary inside dictionary)
students = {
    "student1": {"name": "Aman", "marks": 85},
    "student2": {"name": "Riya", "marks": 92}
}

print("\nNested Dictionary:")
print(students)
print("Student1 Marks:", students["student1"]["marks"])