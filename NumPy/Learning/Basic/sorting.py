# ==========================================================
#              NUMPY SORTING - COMPLETE GUIDE
# ==========================================================

# Import NumPy
import numpy as np

# ==========================================================
# 1. Sorting a 1D Array
# ==========================================================

arr = np.array([50, 20, 80, 10, 40, 30])

print("Original Array:")
print(arr)

# Sort in ascending order
ascending = np.sort(arr)

print("\nAscending Order:")
print(ascending)

# ==========================================================
# 2. Descending Order
# ==========================================================

descending = np.sort(arr)[::-1]

print("\nDescending Order:")
print(descending)

# ==========================================================
# 3. Original Array is Unchanged
# ==========================================================

print("\nOriginal Array After Sorting:")
print(arr)

# ==========================================================
# 4. Sorting Strings
# ==========================================================

fruits = np.array(["Mango", "Apple", "Orange", "Banana"])

print("\nOriginal Fruits:")
print(fruits)

print("\nSorted Fruits:")
print(np.sort(fruits))

# ==========================================================
# 5. Sorting Floating Numbers
# ==========================================================

floats = np.array([2.5, 0.8, 9.6, 1.2, 4.3])

print("\nOriginal Float Array:")
print(floats)

print("\nSorted Float Array:")
print(np.sort(floats))

# ==========================================================
# 6. Sorting Boolean Array
# ==========================================================

bool_arr = np.array([True, False, True, False])

print("\nOriginal Boolean Array:")
print(bool_arr)

print("\nSorted Boolean Array:")
print(np.sort(bool_arr))

# ==========================================================
# 7. Sorting a 2D Array (Row-wise)
# ==========================================================

matrix = np.array([
    [30, 10, 20],
    [90, 60, 80],
    [50, 70, 40]
])

print("\nOriginal Matrix:")
print(matrix)

print("\nRow-wise Sorting (axis=1):")
print(np.sort(matrix, axis=1))

# ==========================================================
# 8. Sorting a 2D Array (Column-wise)
# ==========================================================

print("\nColumn-wise Sorting (axis=0):")
print(np.sort(matrix, axis=0))

# ==========================================================
# 9. Sorting Along Last Axis (Default)
# ==========================================================

print("\nDefault Sorting:")
print(np.sort(matrix))

# ==========================================================
# 10. Sorting Using Different Algorithms
# ==========================================================

print("\nQuicksort:")
print(np.sort(arr, kind="quicksort"))

print("\nMergesort:")
print(np.sort(arr, kind="mergesort"))

print("\nHeapsort:")
print(np.sort(arr, kind="heapsort"))

# ==========================================================
# 11. argsort()
# ==========================================================

print("\nIndices of Sorted Elements:")
print(np.argsort(arr))

# ==========================================================
# 12. Using argsort()
# ==========================================================

print("\nSorted Using argsort:")
print(arr[np.argsort(arr)])

# ==========================================================
# 13. Reverse Sorted Array
# ==========================================================

print("\nReverse Sorted:")
print(np.sort(arr)[::-1])

# ==========================================================
# 14. Unique + Sort
# ==========================================================

duplicate = np.array([4, 2, 1, 2, 5, 4, 3, 1])

print("\nDuplicate Array:")
print(duplicate)

print("\nSorted Unique Values:")
print(np.unique(duplicate))

# ==========================================================
# 15. Complex Numbers
# ==========================================================

complex_arr = np.array([3+2j, 1+1j, 2+5j])

print("\nSorted Complex Numbers:")
print(np.sort(complex_arr))

# ==========================================================
# 16. Character Array
# ==========================================================

letters = np.array(['D', 'A', 'Z', 'M', 'B'])

print("\nLetters:")
print(letters)

print("\nSorted Letters:")
print(np.sort(letters))

# ==========================================================
# 17. Summary
# ==========================================================

print("\n==============================")
print("Sorting Completed Successfully")
print("==============================")