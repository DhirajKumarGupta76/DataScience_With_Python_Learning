
# ============================================================
# MATPLOTLIB - BASIC INTRODUCTION
# ============================================================

# 1. Import Matplotlib library
import matplotlib.pyplot as plt


# 2. Create sample data
x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 45, 30]


# ============================================================
# 3. LINE CHART
# ============================================================

# plot() is used to create a line chart
plt.plot(x, y)

# Display the chart
plt.show()


# ============================================================
# 4. LINE CHART WITH TITLE AND LABELS
# ============================================================

plt.plot(x, y)

# Set chart title
plt.title("Basic Line Chart")

# Set X-axis label
plt.xlabel("Time")

# Set Y-axis label
plt.ylabel("Temperature")

# Display chart
plt.show()


# ============================================================
# 5. LINE CHART WITH COLOR AND MARKERS
# ============================================================

plt.plot(
    x, y,
    color="red",          # Line color
    linewidth=2,          # Line thickness
    linestyle="--",       # Dashed line
    marker="o",           # Circular markers
    markersize=8,         # Marker size
    label="Sales Data"    # Legend name
)

plt.title("Sales Graph")
plt.xlabel("Days")
plt.ylabel("Sales")

# Display legend
plt.legend()

# Display grid
plt.grid(True)

plt.show()


# ============================================================
# 6. MULTIPLE LINES IN ONE CHART
# ============================================================

y1 = [10, 20, 30, 40, 50]
y2 = [15, 25, 20, 35, 45]

# First line
plt.plot(x, y1, color="blue", marker="o", label="Product A")

# Second line
plt.plot(x, y2, color="green", marker="s", label="Product B")

plt.title("Multiple Line Chart")
plt.xlabel("Days")
plt.ylabel("Sales")

plt.legend()
plt.grid(True)

plt.show()


# ============================================================
# 7. BAR CHART
# ============================================================

plt.bar(x, y, color="skyblue")

plt.title("Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Values")

plt.show()


# ============================================================
# 8. HORIZONTAL BAR CHART
# ============================================================

plt.barh(x, y, color="orange")

plt.title("Horizontal Bar Chart")
plt.xlabel("Values")
plt.ylabel("Categories")

plt.show()


# ============================================================
# 9. SCATTER PLOT
# ============================================================

# scatter() displays individual data points
plt.scatter(x, y, color="red", marker="o", s=100)

plt.title("Scatter Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.grid(True)

plt.show()


# ============================================================
# 10. HISTOGRAM
# ============================================================

marks = [45, 55, 60, 65, 70, 75, 80, 85, 90, 95, 55, 65]

# Histogram represents frequency distribution
plt.hist(marks, bins=5, color="purple", edgecolor="black")

plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")

plt.show()


# ============================================================
# 11. PIE CHART
# ============================================================

subjects = ["Python", "Java", "C++", "SQL"]
values = [40, 25, 20, 15]

plt.pie(
    values,
    labels=subjects,
    autopct="%1.1f%%",  # Display percentage
    startangle=90       # Starting angle
)

plt.title("Subject Distribution")

plt.show()


# ============================================================
# 12. ADD GRID AND CUSTOMIZE AXES
# ============================================================

plt.plot(x, y, marker="o")

# Set chart limits
plt.xlim(0, 6)
plt.ylim(0, 50)

# Set custom tick positions
plt.xticks([1, 2, 3, 4, 5])
plt.yticks([0, 10, 20, 30, 40, 50])

plt.title("Customized Chart")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.grid(True, linestyle="--", alpha=0.5)

plt.show()


# ============================================================
# 13. SAVE CHART AS IMAGE
# ============================================================

plt.plot(x, y, marker="o")

plt.title("Saved Chart")
plt.xlabel("X Values")
plt.ylabel("Y Values")

# Save chart as PNG file
plt.savefig("my_chart.png", dpi=300, bbox_inches="tight")

# Show chart
plt.show()


# ============================================================
# 14. FIGURE SIZE
# ============================================================

# figsize=(width, height) in inches
plt.figure(figsize=(10, 5))

plt.plot(x, y, marker="o", color="blue")

plt.title("Figure Size Example")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.show()


# ============================================================
# 15. SUBPLOTS - MULTIPLE CHARTS IN ONE FIGURE
# ============================================================

# Create 1 row and 2 columns of charts
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# First chart
axes[0].plot(x, y, color="blue", marker="o")
axes[0].set_title("Line Chart")
axes[0].set_xlabel("X")
axes[0].set_ylabel("Y")

# Second chart
axes[1].bar(x, y, color="orange")
axes[1].set_title("Bar Chart")
axes[1].set_xlabel("X")
axes[1].set_ylabel("Y")

# Adjust spacing
plt.tight_layout()

plt.show()
