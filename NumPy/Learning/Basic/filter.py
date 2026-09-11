# ==========================================================
#             NUMPY FILTERING (BOOLEAN INDEXING)
# ==========================================================

# Import NumPy
import numpy as np

# Create an array
arr = np.array([10, 25, 30, 45, 50, 60, 75, 80])

print("Original Array:")
print(arr)

# ==========================================================
# 1. Elements Greater Than 40
# ==========================================================

print("\nElements Greater Than 40:")
print(arr[arr > 40])

# ==========================================================
# 2. Elements Less Than 40
# ==========================================================

print("\nElements Less Than 40:")
print(arr[arr < 40])

# ==========================================================
# 3. Elements Equal To 50
# ==========================================================

print("\nElements Equal To 50:")
print(arr[arr == 50])

# ==========================================================
# 4. Elements Not Equal To 50
# ==========================================================

print("\nElements Not Equal To 50:")
print(arr[arr != 50])

# ==========================================================
# 5. Even Numbers
# ==========================================================

print("\nEven Numbers:")
print(arr[arr % 2 == 0])

# ==========================================================
# 6. Odd Numbers
# ==========================================================

print("\nOdd Numbers:")
print(arr[arr % 2 != 0])

# ==========================================================
# 7. Numbers Between 30 and 70
# ==========================================================

print("\nNumbers Between 30 and 70:")

print(arr[(arr >= 30) & (arr <= 70)])

# ==========================================================
# 8. Numbers Less Than 30 OR Greater Than 70
# ==========================================================

print("\nNumbers Less Than 30 OR Greater Than 70")

print(arr[(arr < 30) | (arr > 70)])

# ==========================================================
# 9. Boolean Mask
# ==========================================================

print("\nBoolean Mask")

mask = arr > 40

print(mask)

print("\nFiltered Values")

print(arr[mask])

# ==========================================================
# 10. Filtering Negative Numbers
# ==========================================================

numbers = np.array([-10, 20, -30, 40, 50, -60])

print("\nNegative Numbers")

print(numbers[numbers < 0])

print("\nPositive Numbers")

print(numbers[numbers > 0])

# ==========================================================
# 11. Filtering Strings
# ==========================================================

fruits = np.array(["Apple", "Banana", "Mango", "Orange"])

print("\nStrings Equal To Mango")

print(fruits[fruits == "Mango"])

# ==========================================================
# 12. Filtering 2D Arrays
# ==========================================================

matrix = np.array([[10,20,30],
                   [40,50,60],
                   [70,80,90]])

print("\nOriginal Matrix")

print(matrix)

print("\nElements Greater Than 50")

print(matrix[matrix > 50])

# ==========================================================
# 13. Replace Filtered Values
# ==========================================================

arr2 = np.array([5,10,15,20,25])

print("\nOriginal Array")

print(arr2)

# Replace values greater than 15 with 100
arr2[arr2 > 15] = 100

print("\nModified Array")

print(arr2)

# ==========================================================
# 14. Count Filtered Values
# ==========================================================

print("\nCount of Elements Greater Than 40")

print(np.sum(arr > 40))

# ==========================================================
# 15. Filter Using np.where()
# ==========================================================

print("\nIndices of Elements Greater Than 40")

print(np.where(arr > 40))

print("\nElements Greater Than 40")

print(arr[np.where(arr > 40)])

# ==========================================================
# Program End
# ==========================================================

print("\nFiltering Completed Successfully")