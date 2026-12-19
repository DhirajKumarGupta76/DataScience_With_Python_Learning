

import matplotlib.pyplot as plt
import numpy as np


# X-axis values
x = [1, 2, 3, 4, 5, 6, 7]

# Y-axis values
y = [10, 20, 30, 45, 30, 50, 60]

# Another dataset for multiple lines
y2 = [15, 25, 35, 40, 45, 55, 65]



# plt.figure() creates a new figure (chart window).

plt.figure(
    num="My Line Chart",       # Figure window name
    figsize=(10, 6),           # Width and height in inches
    dpi=100,                   # Dots per inch (resolution)
    facecolor="white",         # Figure background color
    edgecolor="black",         # Figure border color
    linewidth=1,               # Figure border thickness
    frameon=True               # Show figure frame
)


# ==============================================================
# 4. CREATE LINE PLOT
# ==============================================================

plt.plot(
    x, y,                      # X and Y data

    # LINE APPEARANCE
    color="blue",              # Line color
    linewidth=2,               # Line thickness
    linestyle="-",             # Line style

    # MARKER APPEARANCE
    marker="o",                # Marker shape
    markersize=8,              # Marker size
    markerfacecolor="red",     # Marker inside color
    markeredgecolor="black",   # Marker border color
    markeredgewidth=1.5,       # Marker border thickness

    # LABEL
    label="Sales Data",        # Name shown in legend

    # TRANSPARENCY
    alpha=0.9,                 # Transparency (0 to 1)

    # LINE DRAWING
    drawstyle="default",       # How points are connected
    zorder=2                   # Drawing order (higher = in front)
)


# ==============================================================
# 5. ADD MULTIPLE LINES
# ==============================================================

# Another line can be added to the same chart.

plt.plot(
    x, y2,
    color="green",
    linewidth=2,
    linestyle="--",
    marker="s",
    markersize=7,
    label="Second Dataset"
)


# ==============================================================
# 6. CHART TITLE
# ==============================================================

plt.title(
    "Sales Performance",       # Chart title
    fontsize=18,               # Font size
    fontweight="bold",         # Font weight
    fontstyle="normal",        # Font style
    color="darkblue",          # Text color
    loc="center",              # left, center, right
    pad=15                     # Space below title
)


# ==============================================================
# 7. X-AXIS LABEL
# ==============================================================

plt.xlabel(
    "Days",
    fontsize=12,
    fontweight="bold",
    color="black",
    labelpad=10                # Distance from axis
)


# ==============================================================
# 8. Y-AXIS LABEL
# ==============================================================

plt.ylabel(
    "Sales",
    fontsize=12,
    fontweight="bold",
    color="black",
    labelpad=10
)


# ==============================================================
# 9. X-AXIS LIMITS
# ==============================================================

# Set minimum and maximum values of X-axis.

plt.xlim(
    0,                         # Minimum X value
    8                          # Maximum X value
)


# ==============================================================
# 10. Y-AXIS LIMITS
# ==============================================================

plt.ylim(
    0,                         # Minimum Y value
    70                         # Maximum Y value
)


# ==============================================================
# 11. CUSTOMIZE X-AXIS TICKS
# ==============================================================

# Set the positions of X-axis ticks.

plt.xticks(
    [1, 2, 3, 4, 5, 6, 7],
    labels=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    fontsize=10,
    rotation=0,
    color="black"
)


# ==============================================================
# 12. CUSTOMIZE Y-AXIS TICKS
# ==============================================================

plt.yticks(
    np.arange(0, 71, 10),      # Tick positions
    fontsize=10,
    color="black"
)


# ==============================================================
# 13. GRID
# ==============================================================

plt.grid(
    visible=True,              # Show or hide grid
    which="major",             # major, minor, both
    axis="both",               # x, y, both
    color="gray",              # Grid color
    linestyle="--",            # Grid line style
    linewidth=0.7,             # Grid thickness
    alpha=0.5                  # Grid transparency
)


# ==============================================================
# 14. LEGEND
# ==============================================================

plt.legend(
    loc="upper left",          # Legend position
    fontsize=10,               # Text size
    title="Datasets",          # Legend heading
    title_fontsize=11,
    frameon=True,              # Legend border
    shadow=False,              # Legend shadow
    fancybox=True,             # Rounded corners
    framealpha=0.9,            # Background transparency
    edgecolor="black"
)


# ==============================================================
# 15. BACKGROUND COLOR
# ==============================================================

# Change the plotting area background.

ax = plt.gca()

ax.set_facecolor("whitesmoke")


# ==============================================================
# 16. SPINES (CHART BORDERS)
# ==============================================================

# Spines are the four borders surrounding the plotting area.

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.spines["left"].set_color("black")
ax.spines["bottom"].set_color("black")

ax.spines["left"].set_linewidth(1.5)
ax.spines["bottom"].set_linewidth(1.5)


# ==============================================================
# 17. TICK PARAMETERS
# ==============================================================

plt.tick_params(
    axis="both",               # Which axis
    which="major",             # Major or minor ticks
    direction="out",           # in, out, inout
    length=6,                  # Tick length
    width=1,                   # Tick thickness
    colors="black",            # Tick color
    labelsize=10,              # Tick label size
    labelrotation=0            # Tick label rotation
)


# ==============================================================
# 18. ANNOTATION
# ==============================================================

# Add text and an arrow pointing to a particular data point.

plt.annotate(
    "Highest Sales",
    xy=(7, 60),                # Point to annotate
    xytext=(5, 65),            # Text position
    fontsize=10,
    color="red",
    arrowprops=dict(
        facecolor="red",
        arrowstyle="->",
        linewidth=1.5
    )
)


# ==============================================================
# 19. TEXT INSIDE CHART
# ==============================================================

plt.text(
    1,                         # X position
    65,                        # Y position
    "Weekly Sales Report",
    fontsize=10,
    color="purple"
)


# ==============================================================
# 20. LAYOUT ADJUSTMENT
# ==============================================================

# Automatically adjust spacing around the chart.

plt.tight_layout()


# ==============================================================
# 21. SAVE CHART
# ==============================================================

plt.savefig(
    "line_chart.png",          # File name
    dpi=300,                   # Image resolution
    format="png",              # Image format
    bbox_inches="tight",       # Remove extra white space
    facecolor="white",         # Saved background
    transparent=False          # Transparent background
)


# ==============================================================
# 22. DISPLAY CHART
# ==============================================================

plt.show()


# ==============================================================
# 23. CLOSE FIGURE
# ==============================================================

# Close the current figure after displaying it.

plt.close()
