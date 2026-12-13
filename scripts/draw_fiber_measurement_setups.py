"""Draw the two dissertation fiber setups using the SPIE device primitives."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "EXP&simu/SPIE_conf_fig"))
from draw_interference_cases import BLUE, GREEN, INK, arrow, box, line, text
from draw_detailed_slide_setups import circulator
import matplotlib.pyplot as plt
from matplotlib.patches import Circle


def draw(sva):
    fig, ax = plt.subplots(figsize=(9, 3.2))
    fig.subplots_adjust(left=.015, right=.985, bottom=.03, top=.97)
    ax.set(xlim=(84, 698), ylim=(551, 339), aspect="equal")
    ax.axis("off")
    box(ax, 91, 375, 94, 47, "Source\nlaser", BLUE, "white", 13)
    if sva:
        line(ax, [(185, 398.5), (201, 398.5)])
        line(ax, [(277, 398.5), (300, 398.5), (300, 456)])
    else:
        line(ax, [(185, 398.5), (300, 398.5), (300, 456)])
    arrow(ax, 300, 450, "down")
    if sva:
        box(ax, 201, 378, 76, 41, "EOM", "#D9D9D9", size=13)
        text(ax, 239, 360, "Unmodulated / Modulated", 11, weight="bold")
    ax.add_patch(Circle((300, 429), 8, facecolor="white", edgecolor=INK))
    arrow(ax, 307, 422, "up", INK, 6)
    line(ax, [(294, 435), (306, 423)], INK, 1.4)
    text(ax, 319, 428, "VOA", 11, ha="left")
    circulator(ax)
    box(ax, 91, 456, 94, 48, "Injected\nlaser", GREEN, "white", 13)
    line(ax, [(185, 480), (276, 480)])
    arrow(ax, 213, 480, "left")
    arrow(ax, 257, 480)
    if sva:
        line(ax, [(324, 480), (454, 480)])
        arrow(ax, 441, 480)
        box(ax, 454, 462, 62, 36, "PD", "#EFEFEF")
        line(ax, [(516, 480), (572, 480)], INK)
        arrow(ax, 560, 480, color=INK)
        box(ax, 572, 456, 117, 48, "SVA", "#EFEFEF", size=14)
    else:
        line(ax, [(324, 480), (490, 480)])
        arrow(ax, 478, 480)
        box(ax, 490, 456, 199, 48, "WaveAnalyzer", "#EFEFEF", size=14)
    stem = "fiber_sva_setup" if sva else "fiber_waveanalyzer_setup"
    for ext in ("png", "svg"):
        fig.savefig(ROOT / "images/experiment" / f"{stem}.{ext}", dpi=300,
                    facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw(False)
    draw(True)
