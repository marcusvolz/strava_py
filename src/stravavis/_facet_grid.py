from __future__ import annotations

import math

import matplotlib.pyplot as plt
from rich.progress import track


def plot_facet_grid(df, x, y, output_file, spacing, same_ylim=False):
    """Plot column y against column x, with one facet per activity."""
    # Compute activity start times (for facet ordering)
    start_times = (
        df.groupby("name").agg({"time": "min"}).reset_index().sort_values("time")
    )
    ncol = math.ceil(math.sqrt(len(start_times)))
    nrow = math.ceil(len(start_times) / ncol)

    # Create a new figure, with a 3x3 inch facet per activity
    fig = plt.figure(figsize=(ncol * 3, nrow * 3))
    fig.subplots_adjust(
        left=0.05, bottom=0.05, right=0.95, top=0.95, wspace=spacing, hspace=spacing
    )

    positions = {name: i for i, name in enumerate(start_times["name"], start=1)}
    df = df[["name", x, y]].dropna()

    # Use the same y-axis limits for all facets so activities are comparable.
    # If all y values are equal, the default limits are already the same
    ylim = None
    if same_ylim:
        y_min, y_max = df[y].min(), df[y].max()
        if y_min < y_max:
            margin = (y_max - y_min) * plt.rcParams["axes.ymargin"]
            ylim = (y_min - margin, y_max + margin)

    # Add activities
    activities = df.groupby("name", sort=False)
    for name, activity in track(
        activities, "Plotting activities", total=len(activities)
    ):
        ax = fig.add_subplot(nrow, ncol, positions[name])
        ax.axis("off")
        ax.plot(activity[x], activity[y], color="black", linewidth=4)
        if ylim:
            ax.set_ylim(ylim)

    fig.savefig(output_file)

    # Free the figure: these are large, and pyplot keeps them alive otherwise
    plt.close(fig)
