from __future__ import annotations

from ._facet_grid import plot_facet_grid


def plot_elevations(df, output_file="elevations.png"):
    plot_facet_grid(df, "dist", "ele", output_file, spacing=0.2, same_ylim=True)
