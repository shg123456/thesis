"""Small-signal checks for Chapter 2 using the Chapter 3 laser parameters."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial import Polynomial

ROOT = Path(__file__).resolve().parents[1]
# Time in ps; intensities are intracavity photon numbers.
G0, SAT, N0, TN, TS, KAPPA = 1e-8, 5e-7, 2.1e8, 2000., 3.2, 1/7
RTH = (N0 + 1/(TS*G0))/TN
RP = 1.15*RTH
SFR = (RP-RTH)*TS/(1+SAT/(G0*TN))
FREQ = np.linspace(.1, 10., 1981)


def locked(alpha, ratio_db, detuning_ghz):
    delta = 2*np.pi*detuning_ghz/1000
    drive = KAPPA * 10**(ratio_db/20)
    # Eliminate N via the steady carrier equation. Solve for u = S/Sfr.
    u = Polynomial([0., 1.])
    den = 1 + (SAT + G0*TN)*SFR*u
    net = G0*(RP*TN-N0) - den/TS
    poly = u*((net/2)**2 + (alpha*net/2-delta*den)**2) - (drive*den)**2
    states = []
    for root in poly.roots():
        if abs(root.imag) > 1e-8 or root.real <= 0:
            continue
        s = root.real*SFR
        g = G0*(RP*TN-N0)/den(root.real)
        gn, gs = G0/(1+SAT*s), -SAT*g/(1+SAT*s)
        c = -(g-1/TS)/2
        d = -alpha*c-delta
        # Coordinates: fractional field amplitude, phase, carrier number.
        jac = np.array([[s*gs-c, -d, gn/2],
                        [alpha*s*gs+d, -c, alpha*gn/2],
                        [-2*s*(g+s*gs), 0, -1/TN-gn*s]])
        if np.max(np.linalg.eigvals(jac).real) < 0:
            states.append((jac, np.array([c, -d, 0.]), s))
    if len(states) != 1:
        raise ValueError(f"Expected one stable state: {alpha}, {ratio_db}, {detuning_ghz}")
    return states[0]


def response(alpha, ratio_db, detuning_ghz):
    jac, forcing, _ = locked(alpha, ratio_db, detuning_ghz)
    iw = 2j*np.pi*FREQ[:, None, None]/1000
    sol = np.linalg.solve(iw*np.eye(3) - jac, forcing)
    return 20*np.log10(abs(sol[:, 0]))


def save(fig, name):
    for ext in ("pdf", "svg", "png"):
        fig.savefig(ROOT / "images" / f"{name}.{ext}", dpi=360, bbox_inches="tight")
    plt.close(fig)


def sweeps():
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.85), sharey=True, layout="constrained")
    for ax, title in zip(axes, (r"(a)  Injection sweep, $\Delta\nu=0$",
                                r"(b)  Detuning sweep, $R_{\rm inj}=-20$ dB")):
        ax.set_title(title, fontsize=14, weight="bold", pad=10)
        ax.set(xlim=(0, 10), ylim=(-68, 21), xlabel="Modulation frequency (GHz)")
        ax.grid(alpha=.22)
        ax.axhline(0, color="#666666", lw=.9, ls="--")
    axes[0].set_ylabel("AM depth transfer (dB)")
    for ax, settings in zip(axes, [[(-50, 0), (-30, 0), (-20, 0)],
                                   [(-20, -4), (-20, 0), (-20, .5)]]):
        for ratio, det in settings:
            y = response(5, ratio, det)
            i = y.argmax()
            print(f"{ratio:3} dB {det:+4} GHz: {FREQ[i]:.3f} GHz, {y[i]:.2f} dB")
            label = f"{ratio} dB" if ax is axes[0] else f"{det:+g} GHz" if det else "0 GHz"
            color = "#0072B2" if (ratio, det) == (-20, 0) else (
                "#009E73" if ratio == -50 or det < 0 else "#CC5500")
            ax.plot(FREQ, y, label=label, lw=2, color=color)
            ax.scatter(FREQ[i], y[i], s=30, color=color, zorder=4)
        ax.legend(loc="upper right" if ax is axes[0] else "lower right",
                  frameon=False, fontsize=11)
    save(fig, "ro-optical-sweeps")


def resonance_picture():
    # A frequency diagram, not digitized response curves from the review.
    fig, ax = plt.subplots(figsize=(10, 2.7))
    ax.set(xlim=(0, 10), ylim=(0, 2.7))
    ax.axis("off")
    ax.annotate("", (9.85, .57), (.3, .57), arrowprops=dict(arrowstyle="->", lw=1.5))
    ax.text(9.85, .80, "Optical frequency", ha="right")
    for x, color, label in [(1.4, "#BE472F", r"Shifted cavity $\omega_{\rm cav}$"),
                            (4.4, "#666666", r"Free-running $\omega_0$"),
                            (7.4, "#0072B2", r"Locked emission $\omega_{\rm inj}$")]:
        ax.vlines(x, .57, 2.2, color=color, ls="--" if x == 4.4 else "-", lw=2)
        ax.text(x, .30, label, color=color, ha="center", fontsize=12)
    for x1, x2, y, label in [(1.4, 4.4, 1.35, "Cavity redshift"),
                              (4.4, 7.4, 1.35, r"Detuning $\Delta\omega$"),
                              (1.4, 7.4, 2.12, r"Separation $\omega_{\rm inj}-\omega_{\rm cav}$")]:
        ax.annotate("", (x1, y), (x2, y), arrowprops=dict(arrowstyle="<->", lw=1.5))
        ax.text((x1+x2)/2, y+.10, label, ha="center", va="bottom", weight="bold")
    save(fig, "ro-cavity-separation")


if __name__ == "__main__":
    plt.rcParams.update({"font.family": "Arial", "font.size": 12, "pdf.fonttype": 42,
                         "svg.fonttype": "none", "axes.labelweight": "bold"})
    resonance_picture()
    sweeps()
