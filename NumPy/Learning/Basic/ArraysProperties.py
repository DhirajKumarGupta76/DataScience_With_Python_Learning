# ==========================================================
#            NUMPY ARRAY PROPERTIES (ATTRIBUTES)
# ==========================================================

# Import NumPy
import numpy as np

# Create a 2D NumPy array
arr = np.array([[10, 20, 30],
                [40, 50, 60]])

# Print the original array
print("Original Array:")
print(arr)

# ----------------------------------------------------------
# 1. ndim (Number of Dimensions)
# ----------------------------------------------------------
# Returns the number of dimensions of the array.
print("\n1. Number of Dimensions (ndim)")
print(arr.ndim)

# ----------------------------------------------------------
# 2. shape
# ----------------------------------------------------------
# Returns (rows, columns)
print("\n2. Shape")
print(arr.shape)

# ----------------------------------------------------------
# 3. size
# ----------------------------------------------------------
# Returns the total number of elements.
print("\n3. Size")
print(arr.size)

# ----------------------------------------------------------
# 4. dtype
# ----------------------------------------------------------
# Returns the data type of array elements.
print("\n4. Data Type (dtype)")
print(arr.dtype)

# ----------------------------------------------------------
# 5. itemsize
# ----------------------------------------------------------
# Returns the size (in bytes) of one element.
print("\n5. Item Size")
print(arr.itemsize, "bytes")

# ----------------------------------------------------------
# 6. nbytes
# ----------------------------------------------------------
# Returns the total memory used by the array.
print("\n6. Total Bytes")
print(arr.nbytes, "bytes")

# ----------------------------------------------------------
# 7. T (Transpose)
# ----------------------------------------------------------
# Converts rows into columns and columns into rows.
print("\n7. Transpose")
print(arr.T)

# ----------------------------------------------------------
# 8. flat
# ----------------------------------------------------------
# Returns an iterator over all elements.
print("\n8. Flat Iterator")

for i in arr.flat:
    print(i, end=" ")

print()

# ----------------------------------------------------------
# 9. real
# ----------------------------------------------------------
# Returns the real part of the array.
print("\n9. Real Part")
print(arr.real)

# ----------------------------------------------------------
# 10. imag
# ----------------------------------------------------------
# Returns the imaginary part.
print("\n10. Imaginary Part")
print(arr.imag)

# ----------------------------------------------------------
# 11. flags
# ----------------------------------------------------------
# Shows memory layout information.
print("\n11. Flags")
print(arr.flags)

# ----------------------------------------------------------
# 12. strides
# ----------------------------------------------------------
# Number of bytes to move in memory to the next element.
print("\n12. Strides")
print(arr.strides)

# ----------------------------------------------------------
# 13. reshape()
# ----------------------------------------------------------
# Change the shape of the array.
print("\n13. Reshape (3 x 2)")
print(arr.reshape(3,2))

# ----------------------------------------------------------
# 14. flatten()
# ----------------------------------------------------------
# Converts array into a 1D copy.
print("\n14. Flatten")
print(arr.flatten())

# ----------------------------------------------------------
# 15. ravel()
# ----------------------------------------------------------
# Converts array into a 1D view (if possible).
print("\n15. Ravel")
print(arr.ravel())

# ----------------------------------------------------------
# 16. astype()
# ----------------------------------------------------------
# Convert data type.
print("\n16. Convert Data Type")
print(arr.astype(float))

# ----------------------------------------------------------
# 17. max()
# ----------------------------------------------------------
print("\n17. Maximum Value")
print(arr.max())

# ----------------------------------------------------------
# 18. min()
# ----------------------------------------------------------
print("\n18. Minimum Value")
print(arr.min())

# ----------------------------------------------------------
# 19. sum()
# ----------------------------------------------------------
print("\n19. Sum")
print(arr.sum())

# ----------------------------------------------------------
# 20. mean()
# ----------------------------------------------------------
print("\n20. Mean")
print(arr.mean())

