import numpy as np

# Seed ensures the random numbers are the same
# every time the program runs.
np.random.seed(42)

# Generate 10 random integers between 1 and 99
arr = np.random.randint(1, 100, 10)

print(arr)
