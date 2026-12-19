
# ==============================================================
#                  MATPLOTLIB - PIE CHART
# ==============================================================

# Import Matplotlib
import matplotlib.pyplot as plt
import numpy as np


# ==============================================================
# 1. CREATE DATA
# ==============================================================

# Categories
subjects = ["Python", "Mathematics", "SQL", "Statistics"]

# Numerical values
values = [40, 25, 20, 15]


# ==============================================================
# 2. CREATE FIGURE
# ==============================================================

plt.figure(
    num="My Pie Chart",        # Figure name
    figsize=(9, 7),            # Width and height
    dpi=100,                   # Resolution
    facecolor="white",         # Figure background
    edgecolor="black",         # Figure border
    linewidth=1,
    frameon=True
)


# ==============================================================
# 3. CREATE PIE CHART
# ==============================================================

plt.pie(
    values,                    # Numerical data

    # LABELS
    labels=subjects,           # Category names

    # COLORS
    colors=[
        "skyblue",
        "orange",
        "lightgreen",
        "pink"
    ],

    # PERCENTAGE
    autopct="%1.1f%%",          # Display percentage

    # ROTATION
    startangle=90,             # Starting angle

    # SLICE DIRECTION
    counterclock=True,         # Counterclockwise direction

    # SLICE SEPARATION
    explode=(0.1, 0, 0, 0),    # Separate first slice

    # SHADOW
    shadow=False,              # Enable or disable shadow

    # RADIUS
    radius=1,                  # Pie chart size

    # LABEL DISTANCE
    labeldistance=1.1,         # Distance of labels from center

    # PERCENTAGE DISTANCE
    pctdistance=0.65,          # Distance of percentages

    # WEDGE BORDER
    wedgeprops={
        "edgecolor": "black",
        "linewidth": 1.5
    },

    # TEXT PROPERTIES
    textprops={
        "fontsize": 11,
        "color": "black",
        "fontweight": "bold"
    },

    # NORMALIZATION
    normalize=True             # Normalize values to a full circle
)


# ==============================================================
# 4. CHART TITLE
# ==============================================================

plt.title(
    "Study Time Distribution",
    fontsize=18,
    fontweight="bold",
    color="darkblue",
    loc="center",
    pad=20
)


# ==============================================================
# 5. ADD LEGEND
# ==============================================================

plt.legend(
    subjects,
    title="Subjects",
    loc="upper right",
    bbox_to_anchor=(1.25, 1),
    fontsize=10,
    title_fontsize=11,
    frameon=True,
    shadow=False,
    fancybox=True,
    edgecolor="black"
)


# ==============================================================
# 6. EQUAL ASPECT RATIO
# ==============================================================

# Ensures that the pie chart remains circular.

plt.axis("equal")


# ==============================================================
# 7. ADD TEXT
# ==============================================================

plt.text(
    -0.2,
    -1.3,
    "Total Study Time = 100%",
    fontsize=11,
    color="purple",
    ha="center"
)


# ==============================================================
# 8. LAYOUT ADJUSTMENT
# ==============================================================

plt.tight_layout()


# ==============================================================
# 9. SAVE PIE CHART
# ==============================================================

plt.savefig(
    "pie_chart.png",
    dpi=300,
    format="png",
    bbox_inches="tight",
    facecolor="white",
    transparent=False
)


# ==============================================================
# 10. DISPLAY PIE CHART
# ==============================================================

plt.show()


# ==============================================================
# 11. CLOSE CHART
# ==============================================================

plt.close()
