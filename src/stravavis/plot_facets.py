from __future__ import annotations

from ._facet_grid import plot_facet_grid


def plot_facets(df, output_file="plot.png"):
    plot_facet_grid(df, "lon", "lat", output_file, spacing=0.4)
