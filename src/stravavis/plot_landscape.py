from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
from rich.progress import track


def plot_landscape(df, output_file="landscape.png"):
    # Create a new figure
    fig, ax = plt.subplots()

    # Convert ele to numeric and normalise dist using vectorised groupby
    df = df.assign(
        ele=pd.to_numeric(df["ele"]),
        dist_norm=df.groupby("name")["dist"].transform(
            lambda x: (x - x.min()) / (x.max() - x.min())
        ),
    )

    # Process and plot activities
    activities = df.groupby("name", sort=False)
    for _, activity_data in track(
        activities, "Plotting activities", total=len(activities)
    ):
        x = activity_data["dist_norm"]
        y = activity_data["ele"]
        ax.fill_between(x, y, color="black", alpha=0.03, linewidth=0)
        ax.plot(x, y, color="black", alpha=0.125, linewidth=0.25)

    # Update plot aesthetics
    ax.axis("off")
    ax.margins(0)
    fig.subplots_adjust(left=0.05, right=0.95, bottom=0.05, top=0.95)
    fig.savefig(output_file, dpi=600)

    # Free the figure: pyplot keeps it alive otherwise
    plt.close(fig)
