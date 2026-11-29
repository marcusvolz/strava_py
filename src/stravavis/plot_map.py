from __future__ import annotations

from math import pi

import matplotlib.pyplot as plt
import numpy as np
from rich.progress import track

# Dummy units
MAP_WIDTH = 1
MAP_HEIGHT = 1


def convert_x(lon):
    # Get x value
    x = (lon + 180) * (MAP_WIDTH / 360)
    return x


def convert_y(lat):
    # Convert from degrees to radians
    lat_rad = lat * pi / 180

    # Get y value
    mercator_n = np.log(np.tan((pi / 4) + (lat_rad / 2)))
    y = (MAP_HEIGHT / 2) + (MAP_WIDTH * mercator_n / (2 * pi))
    return y


def plot_map(
    df,
    lon_min=None,
    lon_max=None,
    lat_min=None,
    lat_max=None,
    alpha=0.3,
    linewidth=0.3,
    output_file="map.png",
):
    # Create a new figure
    fig, ax = plt.subplots()

    # Remove data outside the input ranges for lon / lat
    if lon_min is not None:
        df = df[df["lon"] >= lon_min]

    if lon_max is not None:
        df = df[df["lon"] <= lon_max]

    if lat_min is not None:
        df = df[df["lat"] >= lat_min]

    if lat_max is not None:
        df = df[df["lat"] <= lat_max]

    # Plot activities one by one
    activities = df.groupby("name", sort=False)
    for _, activity in track(activities, "Plotting activities", total=len(activities)):
        # Transform to Mercator projection so maps aren't squashed away from equator
        x = convert_x(activity["lon"].to_numpy())
        y = convert_y(activity["lat"].to_numpy())

        ax.plot(x, y, color="black", alpha=alpha, linewidth=linewidth)

    # Update plot aesthetics
    ax.axis("off")
    ax.axis("equal")
    ax.margins(0)
    fig.subplots_adjust(left=0.05, right=0.95, bottom=0.05, top=0.95)
    fig.savefig(output_file, dpi=600)

    # Free the figure: pyplot keeps it alive otherwise
    plt.close(fig)
