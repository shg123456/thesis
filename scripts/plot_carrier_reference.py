"""Compare the use of a recovered carrier for communication and computation.

Pass the SPIE_conf_fig directory as the first argument if it is not adjacent
to the thesis project under EXP&simu. The inputs are schematic, not spectra.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
library = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "EXP&simu" / "SPIE_conf_fig"
sys.path.insert(0, str(library))
from draw_interference_cases import BLUE, GREEN, INK, arrow, box, curve, line, text, plt


def path(ax, left, right, y, color):
    line(ax, [(left, y), (right, y)], color, 2.2)
    arrow(ax, right - 3, y, color=color, size=10)


def receiver(ax, y, computing):
    heading = "(b)  Coherent multiplication" if computing else "(a)  Carrier-assisted OFDM"
    text(ax, 4, y - 33, heading, 15, weight="bold", ha="left")
    text(ax, 4, y, "Input symbols" if computing else "Data + tone", 14, BLUE, "bold", "left")
    path(ax, 134, 527, y, BLUE)
    text(ax, 371, y - 16, "Received field", 13, BLUE)
    curve(ax, [(157, y), (195, y), (167, y + 58), (214, y + 58)], BLUE, 2.2)
    arrow(ax, 211, y + 58, color=BLUE, size=10)
    text(ax, 149, y + 48, "Tap", 13, BLUE)
    box(ax, 215, y + 35, 130, 46, "Injection-locked\nlaser", GREEN, "white", 13)
    if computing:
        path(ax, 345, 388, y + 58, GREEN)
        box(ax, 388, y + 37, 99, 42, "Weight\nmodulator", "#E4F2EC", size=13)
        path(ax, 487, 527, y + 58, GREEN)
    else:
        path(ax, 345, 527, y + 58, GREEN)
        text(ax, 434, y + 40, "Local oscillator", 13, GREEN)
    label = "Coupler +\nbalanced\ndetector" if computing else "Coherent\nreceiver"
    box(ax, 527, y - 12, 112, 82, label, "#F1F1F1", size=14)
    path(ax, 639, 681, y + 29, INK)
    text(ax, 689, y + 29, "Product\nsamples" if computing else "Data for\ndecoding",
         14, weight="bold", ha="left")


if __name__ == "__main__":
    fig, ax = plt.subplots(figsize=(11, 3.9))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=(0, 786), ylim=(274, 0), aspect="equal")
    ax.axis("off")
    receiver(ax, 47, False)
    receiver(ax, 186, True)
    for ext in ("pdf", "svg", "png"):
        fig.savefig(ROOT / "images" / f"carrier-reference.{ext}", dpi=400)
