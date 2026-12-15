"""Plot the unscaled LF port difference from the two acquisition exports."""
from pathlib import Path
import argparse

import matplotlib.pyplot as plt
import numpy as np


def plot(folder):
    plt.rcParams.update({"font.family": "Arial", "font.size": 10, "pdf.fonttype": 42,
                         "axes.labelweight": "bold", "path.simplify": False})
    fig, axes = plt.subplots(1, 2, sharex=True, sharey=True, figsize=(6.6, 2.15),
                             layout="constrained")
    for ax, state, color in zip(axes, ("OFF", "ON"), ("#0072B2", "#D55E00")):
        data = np.genfromtxt(folder / f"PID_{state}.csv", names=True, delimiter=",")
        time = data["time_ms"]
        diff = data["measured_LF1_mV"] - data["measured_LF2_mV"]
        if not (np.isfinite(diff).all() and np.all(np.diff(time) > 0)):
            raise ValueError(state)
        print(state, time[-1], np.min(diff), np.max(diff), np.ptp(diff))
        ax.plot(time, diff, lw=.45, color=color)
        ax.set_title(f"PID {state.lower()}  |  {np.ptp(diff):.1f} mV p-p",
                     fontsize=10, fontweight="bold")
        ax.set(xlabel="Time (ms)", xticks=np.arange(0, 21, 5))
        ax.margins(x=.01, y=.09)
        ax.grid(alpha=.25)
    axes[0].set_ylabel("LF1 - LF2 (mV)")
    out = Path(__file__).resolve().parents[1] / "images" / "chip"
    fig.savefig(out / "lf_difference_measured.pdf", metadata={"CreationDate": None})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    plot(parser.parse_args().folder)
