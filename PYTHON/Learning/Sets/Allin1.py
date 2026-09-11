# ==========================
# SETS IN PYTHON (FULL DEMO)
# ==========================

# 1. Creating sets
s1 = {1, 2, 3, 4, 5}
print("Set s1:", s1)

# Duplicate values are automatically removed
s2 = {1, 2, 2, 3, 3, 4}
print("Set with duplicates removed:", s2)

# Empty set (IMPORTANT: cannot use {} because it becomes dictionary)
s3 = set()
print("Empty set:", s3)

# 2. Adding elements
s3.add(10)
s3.add(20)
print("\nAfter adding elements:", s3)

# 3. Updating set (adding multiple elements)
s3.update([30, 40, 50])
print("After update:", s3)

# 4. Removing elements
s3.remove(20)   # gives error if element not found
print("\nAfter remove():", s3)

s3.discard(100)  # no error if element not found
print("After discard():", s3)

# pop removes random element
removed = s3.pop()
print("Popped element:", removed)
print("After pop():", s3)

# 5. Clear set
temp_set = {1, 2, 3}
temp_set.clear()
print("\nAfter clear():", temp_set)

# 6. Set operations (VERY IMPORTANT)

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("\nSet A:", A)
print("Set B:", B)

# Union (all elements)
print("Union:", A | B)

# Intersection (common elements)
print("Intersection:", A & B)

# Difference (A - B)
print("Difference A-B:", A - B)

# Symmetric Difference (non-common elements)
print("Symmetric Difference:", A ^ B)

# 7. Membership test
print("\nIs 3 in A?", 3 in A)
print("Is 10 in B?", 10 in B)

# 8. Looping through set
print("\nLooping set A:")
for i in A:
    print(i)

# 9. Set methods
print("\nSet methods:")
print("A union B:", A.union(B))
print("A intersection B:", A.intersection(B))
print("A difference B:", A.difference(B))
print("A symmetric difference B:", A.symmetric_difference(B))

# 10. Converting list to set
my_list = [1, 1, 2, 3, 4, 4, 5]
my_set = set(my_list)
print("\nList to Set:", my_set)