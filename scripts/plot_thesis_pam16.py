"""Build thesis-sized PAM16 plots without modifying manuscript assets."""
from pathlib import Path
import runpy

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "coherent-pam16-paper"
OUT = ROOT / "images/pam16"
plt.rcParams.update({
    "font.family": "Arial", "font.size": 11, "font.weight": "bold",
    "axes.labelweight": "bold", "axes.titleweight": "bold",
    "pdf.fonttype": 42, "svg.fonttype": "none",
})


def read(name):
    return np.genfromtxt(PAPER / "data" / name, names=True, delimiter=",")


def temporal():
    data = read("fixed-vector-points.csv")
    fig, axes = plt.subplots(2, 2, figsize=(6.5, 4.6), sharex=True,
                             sharey="col", layout="constrained")
    for row, (suffix, title) in enumerate([
        ("ideal", "Ideal products"), ("fit", "Fixed multiplication fit")
    ]):
        for col, (time, value, label, color) in enumerate([
            ("center_us", "error", "Symbol error (%)", "#0072B2"),
            ("end_us", "cumulative", "Cumulative error (%)", "#9A5110"),
        ]):
            ax = axes[row, col]
            ax.plot(data[time], data[f"{value}_{suffix}_pct"], lw=1, color=color)
            ax.axhline(0, color="#666666", lw=.65)
            ax.set_ylabel(label)
            ax.set_title(title, loc="left", fontsize=11)
            ax.grid(alpha=.22)
            ax.yaxis.set_major_locator(MaxNLocator(5))
            if row == 1:
                ax.set_xlabel("Time (µs)")
    fig.savefig(OUT / "thesis-set0-errors.pdf")
    plt.close(fig)


def random_pairs():
    source = runpy.run_path(str(PAPER / "analysis/source_plot_multiply_mac.py"))
    draw = source["draw"]
    draw.__globals__.update({
        "LEGEND_FONT_SIZE": 10, "NRMSE_FONT_SIZE": 12,
        "HISTOGRAM_POSITION": [.60, .14, .36, .27],
        "HISTOGRAM_TITLE": "", "HISTOGRAM_X_LABEL": "Residual / fit (%)",
        "HISTOGRAM_Y_LABEL": "Count", "HISTOGRAM_FONT_SIZE": 8,
        "HISTOGRAM_OUTSIDE_FONT_SIZE": 8,
        "FIT_LEGEND": "Fit: {slope:.3f}x {intercept:+.3f}",
        "Y_LABELS": {"Multiplication": "Measured product", "MAC": "Measured MAC"},
        "X_LABELS": {"Multiplication": "Ideal product", "MAC": "Ideal MAC"},
    })
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.6), layout="constrained")
    for ax, name, expected in zip(axes, ("Multiplication", "MAC"), (3.066, 4.853)):
        data = read(f"{name}_Points.csv")
        stats = draw(ax, name, data["ideal"], data["derived_result"], stage=2)
        assert round(stats[4], 3) == expected, stats
        ax.xaxis.set_major_locator(MaxNLocator(5))
        ax.yaxis.set_major_locator(MaxNLocator(5))
    fig.canvas.draw()
    np.testing.assert_allclose(axes[0].get_window_extent().size,
                               axes[1].get_window_extent().size, atol=1)
    fig.savefig(OUT / "thesis-random100-fit.pdf", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    temporal()
    random_pairs()
