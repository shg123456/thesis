"""Illustrate storage and streaming for two three-by-three photonic arrays."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
library = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "EXP&simu" / "SPIE_conf_fig"
sys.path.insert(0, str(library))
from draw_interference_cases import BLUE, GREEN, INK, arrow, line, text, plt
from matplotlib.patches import Rectangle


def array(ax, x, y, weight):
    color = GREEN if weight else BLUE
    for i in range(3):
        for j in range(3):
            left, top = x + 51*j, y + 31*i
            fill = "#E4F2EC" if weight else "#E5F2FA"
            ax.add_patch(Rectangle((left, top), 51, 31, fc=fill, ec=color, lw=1.1))
            text(ax, left+25.5, top+15.5,
                 rf"$w_{{{i+1}{j+1}}}$" if weight else rf"$c_{{{i+1}{j+1}}}$", 14)


def stream(ax, x, y, label, color):
    text(ax, x - 59, y, label, 14, color)
    line(ax, [(x-33, y), (x-4, y)], color, 1.8)
    arrow(ax, x-2, y, "right", color, 8)


def plot():
    fig, ax = plt.subplots(figsize=(11, 3.55))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=(0, 792), ylim=(255, 0), aspect="equal")
    ax.axis("off")
    line(ax, [(393, 6), (393, 249)], "#C8CED1", 1)
    for x, title in [(9, "(a)  Weight-stationary"), (416, "(b)  Output-stationary")]:
        text(ax, x, 15, title, 17, INK, "bold", "left")
    array(ax, 119, 102, True)
    array(ax, 547, 102, False)
    text(ax, 623, 46, "Column streams", 13, GREEN, "bold")
    for j in range(3):
        x, y = 144.5+51*j, 117.5+31*j
        text(ax, x, 49, rf"$x_{j+1}$", 15, BLUE)
        line(ax, [(x, 61), (x, 96)], BLUE, 1.6)
        arrow(ax, x, 100, "down", BLUE, 8)
        text(ax, x+428, 70, rf"$b_{{k{j+1}}}$", 14, GREEN)
        line(ax, [(x+428, 82), (x+428, 96)], GREEN, 1.6)
        arrow(ax, x+428, 100, "down", GREEN, 8)
        stream(ax, 547, y, rf"$a_{{{j+1}k}}$", BLUE)
        line(ax, [(276, y), (302, y)], INK, 1.6)
        arrow(ax, 305, y, "right", INK, 8)
        text(ax, 327, y, rf"$y_{j+1}$", 15)
    text(ax, 70, 49, "Input", 13, BLUE, "bold")
    text(ax, 327, 88, "Output", 13, INK, "bold")
    text(ax, 479, 88, "Row streams", 13, BLUE, "bold")
    text(ax, 195, 215, "Stored weights", 14, GREEN, "bold")
    text(ax, 623, 215, "Local sums", 14, BLUE, "bold")
    text(ax, 195, 241, r"$y_i=\sum_j w_{ij}x_j$", 15)
    text(ax, 623, 241, r"$c_{ij}\leftarrow c_{ij}+a_{ik}b_{kj}$", 15)
    for ext in ("pdf", "svg", "png"):
        fig.savefig(ROOT / "images" / f"dataflow-comparison.{ext}", dpi=400)
    plt.close(fig)


if __name__ == "__main__":
    plot()
