
# ==============================================================
#                 MATPLOTLIB - BAR CHART
# ==============================================================

# Import Matplotlib
import matplotlib.pyplot as plt
import numpy as np


# ==============================================================
# 1. CREATE DATA
# ==============================================================

# Categories (X-axis)
subjects = ["Python", "Java", "C++", "SQL", "HTML"]

# Numerical values (Y-axis)
marks = [85, 75, 90, 80, 95]


# ==============================================================
# 2. CREATE FIGURE
# ==============================================================

plt.figure(
    num="My Bar Chart",        # Figure name
    figsize=(10, 6),           # Figure width and height
    dpi=100,                   # Resolution
    facecolor="white",         # Figure background
    edgecolor="black",         # Figure border
    linewidth=1,
    frameon=True
)


# ==============================================================
# 3. CREATE BAR CHART
# ==============================================================

plt.bar(
    subjects,                  # X-axis categories
    marks,                     # Y-axis values

    # BAR APPEARANCE
    width=0.6,                 # Width of each bar
    color="skyblue",           # Bar color
    edgecolor="black",         # Border color
    linewidth=1.5,             # Border thickness
    alpha=0.9,                 # Transparency

    # LABEL
    label="Student Marks",     # Legend label

    # BAR POSITION
    align="center",            # center or edge

    # DRAWING ORDER
    zorder=2
)


# ==============================================================
# 4. CHART TITLE
# ==============================================================

plt.title(
    "Student Performance",
    fontsize=18,
    fontweight="bold",
    color="darkblue",
    loc="center",
    pad=15
)


# ==============================================================
# 5. X-AXIS LABEL
# ==============================================================

plt.xlabel(
    "Subjects",
    fontsize=12,
    fontweight="bold",
    color="black",
    labelpad=10
)


# ==============================================================
# 6. Y-AXIS LABEL
# ==============================================================

plt.ylabel(
    "Marks",
    fontsize=12,
    fontweight="bold",
    color="black",
    labelpad=10
)


# ==============================================================
# 7. SET AXIS LIMITS
# ==============================================================

plt.xlim(-0.5, 4.5)
plt.ylim(0, 110)


# ==============================================================
# 8. CUSTOMIZE TICKS
# ==============================================================

plt.xticks(
    fontsize=11,
    rotation=0,
    color="black"
)

plt.yticks(
    np.arange(0, 111, 10),
    fontsize=10,
    color="black"
)


# ==============================================================
# 9. ADD GRID
# ==============================================================

plt.grid(
    visible=True,
    axis="y",                  # Grid on Y-axis
    which="major",
    color="gray",
    linestyle="--",
    linewidth=0.7,
    alpha=0.5,
    zorder=0
)


# ==============================================================
# 10. DISPLAY LEGEND
# ==============================================================

plt.legend(
    loc="upper left",
    fontsize=10,
    title="Information",
    title_fontsize=11,
    frameon=True,
    shadow=False,
    fancybox=True,
    framealpha=0.9,
    edgecolor="black"
)


# ==============================================================
# 11. ADD VALUE LABELS ON BARS
# ==============================================================

# Display numerical values above each bar.

for i, value in enumerate(marks):

    plt.text(
        i,                       # X position
        value + 1,               # Y position
        str(value),              # Text value
        ha="center",             # Horizontal alignment
        va="bottom",             # Vertical alignment
        fontsize=11,
        fontweight="bold",
        color="black"
    )


# ==============================================================
# 12. ADD ANNOTATION
# ==============================================================

plt.annotate(
    "Highest Marks",
    xy=(4, 95),                 # Point to annotate
    xytext=(3, 105),            # Text position
    fontsize=10,
    color="red",
    arrowprops=dict(
        arrowstyle="->",
        color="red",
        linewidth=1.5
    )
)


# ==============================================================
# 13. GET CURRENT AXES
# ==============================================================

ax = plt.gca()


# Change chart background
ax.set_facecolor("whitesmoke")


# ==============================================================
# 14. CUSTOMIZE SPINES (BORDERS)
# ==============================================================

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.spines["left"].set_color("black")
ax.spines["bottom"].set_color("black")

ax.spines["left"].set_linewidth(1.5)
ax.spines["bottom"].set_linewidth(1.5)


# ==============================================================
# 15. TICK PARAMETERS
# ==============================================================

plt.tick_params(
    axis="both",
    which="major",
    direction="out",
    length=6,
    width=1,
    colors="black",
    labelsize=10
)


# ==============================================================
# 16. LAYOUT ADJUSTMENT
# ==============================================================

plt.tight_layout()


# ==============================================================
# 17. SAVE CHART
# ==============================================================

plt.savefig(
    "bar_chart.png",
    dpi=300,
    format="png",
    bbox_inches="tight",
    facecolor="white",
    transparent=False
)


# ==============================================================
# 18. DISPLAY CHART
# ==============================================================

plt.show()


# ==============================================================
# 19. CLOSE CHART
# ==============================================================

plt.close()
