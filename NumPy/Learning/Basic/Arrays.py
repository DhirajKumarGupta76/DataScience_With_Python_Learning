import numpy as np
 

zeros=np.zeros((3,5))
print("printing zeros matixes:: \n",zeros)

ones=np.ones((3,5))
print("printing ones matixes:: \n",ones)

full=np.full((2,5),8)
print("printing constant matixes:: \n",full)


random=np.random.random((4,3));

print("printing constant matixes:: \n",random)

seq=np.arange(0,10,2)
print("printing constant matixes:: \n",seq)


# ============================================================
#                NUMPY RANDOM MODULE - COMPLETE GUIDE
# ============================================================

# Import NumPy
import numpy as np

print("=" * 60)
print("NUMPY RANDOM MODULE DEMONSTRATION")
print("=" * 60)

# ------------------------------------------------------------
# 1. Setting Seed
# ------------------------------------------------------------
# Seed ensures that the random numbers generated are the same
# every time the program runs.
np.random.seed(42)
# print fix ten same digit 
arr=np.random.randint(1,100,10);
print(arr);
print("\n1. Random Seed")
print("Seed Value = 42")

# ------------------------------------------------------------
# 2. Random Float (0 to 1)
# ------------------------------------------------------------
print("\n2. Random Float (0 to 1)")

# Generate one random float
print("Single Random Float:")
print(np.random.rand())

# Generate five random floats
print("\nFive Random Floats:")
print(np.random.rand(5))

# Generate a 2x3 matrix of random floats
print("\n2 x 3 Random Matrix:")
print(np.random.rand(2, 3))

# ------------------------------------------------------------
# 3. Random Integer
# ------------------------------------------------------------
print("\n3. Random Integer")

# One random integer between 1 and 99
print("Single Integer:")
print(np.random.randint(1, 100))

# Five random integers
print("\nFive Random Integers:")
print(np.random.randint(1, 100, size=5))

# 3x4 random integer matrix
print("\n3 x 4 Integer Matrix:")
print(np.random.randint(1, 100, size=(3, 4)))

# ------------------------------------------------------------
# 4. Random Numbers from Standard Normal Distribution
# ------------------------------------------------------------
print("\n4. Standard Normal Distribution")

# Five normally distributed random numbers
print(np.random.randn(5))

# ------------------------------------------------------------
# 5. Random() Function
# ------------------------------------------------------------
print("\n5. random() Function")

# Another way to generate random floats
print(np.random.random(5))

# ------------------------------------------------------------
# 6. Choice()
# ------------------------------------------------------------
print("\n6. choice() Function")

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

# Select one random fruit
print("Single Choice:")
print(np.random.choice(fruits))

# Select three random fruits
print("\nThree Choices:")
print(np.random.choice(fruits, size=3))

# ------------------------------------------------------------
# 7. Shuffle()
# ------------------------------------------------------------
print("\n7. shuffle() Function")

arr = np.array([1, 2, 3, 4, 5])

print("Original Array:")
print(arr)

# Shuffle changes the original array
np.random.shuffle(arr)

print("After Shuffle:")
print(arr)

# ------------------------------------------------------------
# 8. permutation()
# ------------------------------------------------------------
print("\n8. permutation() Function")

arr = np.array([10, 20, 30, 40, 50])

print("Original Array:")
print(arr)

# permutation returns a shuffled copy
new_arr = np.random.permutation(arr)

print("Permuted Array:")
print(new_arr)

print("Original Array After permutation():")
print(arr)

# ------------------------------------------------------------
# 9. Uniform Distribution
# ------------------------------------------------------------
print("\n9. Uniform Distribution")

# Random floating numbers between 10 and 20
print(np.random.uniform(10, 20, size=5))

# ------------------------------------------------------------
# 10. Normal Distribution
# ------------------------------------------------------------
print("\n10. Normal Distribution")

# Mean = 50
# Standard Deviation = 10
print(np.random.normal(loc=50, scale=10, size=5))

# ------------------------------------------------------------
# 11. Binomial Distribution
# ------------------------------------------------------------
print("\n11. Binomial Distribution")

# n = Number of Trials
# p = Probability of Success
print(np.random.binomial(n=10, p=0.5, size=10))

# ------------------------------------------------------------
# 12. Poisson Distribution
# ------------------------------------------------------------
print("\n12. Poisson Distribution")

# lam = Average Number of Events
print(np.random.poisson(lam=5, size=10))

# ------------------------------------------------------------
# 13. Random Boolean Values
# ------------------------------------------------------------
print("\n13. Random Boolean Values")

print(np.random.choice([True, False], size=10))

# ------------------------------------------------------------
# 14. Random Decimal Matrix
# ------------------------------------------------------------
print("\n14. Random Decimal Matrix")

print(np.random.random((4, 4)))

# ------------------------------------------------------------
# 15. Random Integer Matrix
# ------------------------------------------------------------
print("\n15. Random Integer Matrix")

print(np.random.randint(0, 100, size=(5, 5)))

# ------------------------------------------------------------
# 16. Simulating Dice Roll
# ------------------------------------------------------------
print("\n16. Dice Roll Simulation")

# Dice values range from 1 to 6
dice = np.random.randint(1, 7, size=10)

print("10 Dice Rolls:")
print(dice)

# ------------------------------------------------------------
# 17. Simulating Coin Toss
# ------------------------------------------------------------
print("\n17. Coin Toss Simulation")

coin = np.random.choice(["Head", "Tail"], size=10)

print(coin)

# ------------------------------------------------------------
# 18. Lottery Numbers
# ------------------------------------------------------------
print("\n18. Lottery Numbers")

# Random unique numbers between 1 and 49
lottery = np.random.choice(np.arange(1, 50), size=6, replace=False)

print(lottery)

# ------------------------------------------------------------
# 19. Random RGB Color
# ------------------------------------------------------------
print("\n19. Random RGB Color")

rgb = np.random.randint(0, 256, size=3)

print("RGB =", rgb)
