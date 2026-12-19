import matplotlib.pyplot as plt
import numpy as np

subjects = ["Python", "Java", "C++", "SQL"]

boys = [85, 75, 90, 80]
girls = [90, 85, 80, 95]

# Positions of bars
x = np.arange(len(subjects))

# Width of each bar
width = 0.35

# First dataset
plt.bar(
    x - width/2,
    boys,
    width,
    label="Boys",
    color="blue"
)

# Second dataset
plt.bar(
    x + width/2,
    girls,
    width,
    label="Girls",
    color="pink"
)

plt.xticks(x, subjects)

plt.title("Marks Comparison")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.legend()
plt.show()