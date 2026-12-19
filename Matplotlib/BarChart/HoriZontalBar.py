import matplotlib.pyplot as plt

subjects = ["Python", "Java", "C++", "SQL"]
marks = [85, 75, 90, 80]

# Create horizontal bar chart
plt.barh(
    subjects,
    marks,
    color="orange",
    edgecolor="black",
    height=0.6
)

plt.title("Student Marks")
plt.xlabel("Marks")
plt.ylabel("Subjects")

plt.grid(axis="x", linestyle="--", alpha=0.5)

plt.show()