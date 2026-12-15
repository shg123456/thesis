"""Original teaching diagrams for Chapter 2 (Liu and Slavik, JLT 2020).

Pass the SPIE_conf_fig directory if it is not in the adjacent EXP&simu tree.
The spectra are schematic; the gain curve uses the ideal quadrature model.
"""
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
library = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "EXP&simu" / "SPIE_conf_fig"
sys.path.insert(0, str(library))
from draw_interference_cases import BLUE, GREEN, INK, arrow, box, curve, line, text, plt

RED = "#BE472F"
PURPLE = "#7750A3"


def canvas(height):
    fig, ax = plt.subplots(figsize=(10, height / 72))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=(0, 720), ylim=(height, 0), aspect="equal")
    ax.axis("off")
    return fig, ax


def save(fig, name):
    for ext in ("pdf", "svg", "png"):
        fig.savefig(ROOT / "images" / f"{name}.{ext}", dpi=360)
    plt.close(fig)


def connect(ax, start, end, y, color=BLUE):
    line(ax, [(start, y), (end-2, y)], color, 2)
    arrow(ax, end-1, y, color=color, size=9)


def comb():
    fig, ax = canvas(220)
    colors = (BLUE, GREEN, RED)
    text(ax, 68, 49, "Optical comb", 15, INK, "bold")
    line(ax, [(9, 116), (125, 116)], INK, 1.2)
    arrow(ax, 129, 116, color=INK)
    for j, color in enumerate(colors):
        x = 27 + j*36
        line(ax, [(x, 115), (x, 76)], color, 3)
        text(ax, x, 133, rf"$f_{j+1}$", 15, color)
    text(ax, 65, 163, "Frequency", 13)
    connect(ax, 127, 161, 110)
    box(ax, 161, 31, 34, 158, "", "#E6F2F8")
    ax.text(178, 110, "Splitter", fontsize=15, rotation=90, ha="center", va="center")
    box(ax, 547, 31, 34, 158, "", "#E6F2F8")
    ax.text(564, 110, "Multiplexer", fontsize=15, rotation=90, ha="center", va="center")
    text(ax, 291, 13, "Select one tone", 14, INK, "bold")
    text(ax, 459, 13, "Encode data", 14, INK, "bold")
    for j, color in enumerate(colors):
        y = 48 + 62*j
        connect(ax, 195, 231, y)
        box(ax, 231, y-17, 120, 34, f"Laser {j+1}", color, "white", 14)
        connect(ax, 351, 411, y, color)
        text(ax, 380, y-15, rf"$f_{j+1}$", 14, color)
        box(ax, 411, y-17, 97, 34, f"I/Q {j+1}", "#F1F1F1", size=14)
        connect(ax, 508, 547, y, color)
        x = 616 + j*35
        ax.fill_between([x-14, x-10, x+10, x+14], [116, 76, 76, 116], 116, color=color)
        text(ax, x, 133, rf"$f_{j+1}$", 15, color)
    line(ax, [(592, 116), (708, 116)], INK, 1.2)
    arrow(ax, 712, 116, color=INK)
    text(ax, 651, 49, "WDM output", 15, INK, "bold")
    text(ax, 651, 163, "Frequency", 13)
    text(ax, 179, 206, "All tones", 13)
    text(ax, 564, 206, "All channels", 13)
    save(fig, "oil-comb-transmitter")


def quadratures():
    fig = plt.figure(figsize=(10, 3.3))
    ax = fig.add_axes([.07, .22, .39, .61])
    theta = np.linspace(0, 2*np.pi, 401)
    gain = 4*np.cos(theta)**2 + .25*np.sin(theta)**2
    ax.axhline(1, color="#777777", lw=1.2, ls="--")
    ax.plot(theta, gain, color=BLUE, lw=2.5)
    ax.set(xticks=np.arange(5)*np.pi/2, xticklabels=["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"],
           yticks=[.25, 1, 2, 3, 4], yticklabels=["0.25", "1", "2", "3", "4"],
           xlim=(0, 2*np.pi), ylim=(0, 4.3))
    ax.set_xlabel(r"Signal phase $\theta$", fontsize=14)
    ax.set_ylabel("Power gain", fontsize=14)
    ax.set_title("(a)  Phase-dependent gain", fontsize=15, weight="bold", pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    ax = fig.add_axes([.51, .17, .48, .71])
    ax.set(xlim=(-2.75, 2.75), ylim=(-1.35, 1.35), aspect="equal")
    ax.axis("off")
    ax.set_title("(b)  Binary phase regeneration", fontsize=15, weight="bold", pad=4)
    # Trace equal angular deviations about the two antipodal input symbols.
    for center, scale, label in [(-1.45, 1, "Input"), (1.45, 2, "Output")]:
        ax.plot([center-1.18, center+1.18], [0, 0], color="#999999", lw=1)
        ax.plot([center, center], [-.78, .78], color="#999999", lw=1)
        ax.text(center, -1.03, label, fontsize=14, ha="center")
        ax.text(center+1.08, .16, "X", fontsize=12)
        ax.text(center+.06, .75, "Y", fontsize=12)
        for sign, color in [(1, BLUE), (-1, RED)]:
            phi = np.linspace(-.48, .48, 9)
            ax.scatter(center + sign*.5*scale*np.cos(phi), .5/scale*np.sin(phi),
                       s=20, color=color, edgecolors="none")
    ax.annotate("", xy=(.24, 0), xytext=(-.24, 0),
                arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.6})
    save(fig, "oil-psa-gain")


def pumps():
    fig, ax = canvas(235)
    text(ax, 6, 14, "1   Generate an idler", 15, INK, "bold", "left")
    text(ax, 294, 14, "2   Lock pump 2", 15, INK, "bold", "left")
    text(ax, 500, 14, "3   Regenerate the signal", 15, INK, "bold", "left")
    box(ax, 6, 44, 112, 38, "BPSK input", BLUE, "white", 14)
    box(ax, 6, 110, 112, 38, "Pump 1", PURPLE, "white", 14)
    connect(ax, 118, 175, 63)
    connect(ax, 118, 175, 129, PURPLE)
    box(ax, 175, 37, 93, 121, "HNLF 1\n\nFWM", "#F1F1F1", size=14)
    connect(ax, 268, 536, 63)
    connect(ax, 268, 536, 129, PURPLE)
    text(ax, 404, 48, "Signal", 14, BLUE, "bold")
    text(ax, 404, 113, "Pump 1", 14, PURPLE, "bold")
    curve(ax, [(220,158), (220,193), (224,197), (259,197)], RED, 2)
    connect(ax, 258, 328, 197, RED)
    text(ax, 286, 181, "Idler", 14, RED, "bold")
    box(ax, 328, 172, 127, 50, "Injection-locked\nlaser", GREEN, "white", 14)
    connect(ax, 455, 536, 197, GREEN)
    text(ax, 495, 179, "Pump 2", 13, GREEN, "bold")
    box(ax, 536, 37, 87, 185, "HNLF 2\n\nPSA", "#F1F1F1", size=14)
    connect(ax, 623, 710, 129)
    text(ax, 670, 111, "Output", 14, BLUE, "bold")
    save(fig, "oil-psa-pumps")


if __name__ == "__main__":
    comb()
    quadratures()
    pumps()
