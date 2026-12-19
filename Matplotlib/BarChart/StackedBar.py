import matplotlib.pyplot as plt

subjects = ["Python", "Java", "C++", "SQL"]

boys = [40, 35, 45, 30]
girls = [45, 40, 35, 50]

# First bars
plt.bar(
    subjects,
    boys,
    label="Boys",
    color="blue"
)

# Second bars stacked on first bars
plt.bar(
    subjects,
    girls,
    bottom=boys,
    label="Girls",
    color="orange"
)

plt.title("Stacked Bar Chart")
plt.xlabel("Subjects")
plt.ylabel("Total Marks")

plt.legend()
plt.show()