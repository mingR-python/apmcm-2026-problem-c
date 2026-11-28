# -*- coding: utf-8 -*-
"""Technical-route block diagram for the APMCM C paper."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import pathlib

OUT = pathlib.Path("figs")
OUT.mkdir(exist_ok=True)

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8})
fig, ax = plt.subplots(figsize=(7.0, 3.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 5.0); ax.axis("off")

C_DATA = "#E8EEF5"; C_DATA_E = "#9DB2C7"
C_MODEL = "#DCE9F7"; C_MODEL_E = "#5B8CBF"
C_Q4 = "#DDEEDF"; C_Q4_E = "#5E9C6B"
C_OUT = "#F6EEE0"; C_OUT_E = "#C0955A"
C_TXT = "#1F2733"
EN = "–"          # en dash


def box(x, y, w, h, title, body, fc, ec, tsize=8.0, bsize=7.2):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.06,rounding_size=0.10",
                                fc=fc, ec=ec, lw=0.9))
    ax.text(x, y + h / 2 - 0.22, title, ha="center", va="center",
            fontsize=tsize, fontweight="bold", color=C_TXT)
    if body:
        ax.text(x, y - 0.10, body, ha="center", va="center",
                fontsize=bsize, color="#33414f", linespacing=1.35)


def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=9, color="#6B7C90", lw=0.9,
                                 shrinkA=2, shrinkB=2))


# --- data layer
box(1.62, 4.28, 2.95, 0.94, "Data01  acoustics",
    "108 calls: 44 flat / 40 mod / 24 tv\n6 shared features + $F_{02}$, pulse rate",
    C_DATA, C_DATA_E)
box(5.00, 4.28, 2.95, 0.94, "Data03" + EN + "11  propagation",
    "3 metrics $\\times$ 3 call types\n7 distances, 4" + EN + "256 m",
    C_DATA, C_DATA_E)
box(8.38, 4.28, 2.95, 0.94, "Data02  playback",
    "278 rows = 139 paired\nexperiments, 5" + EN + "200 m",
    C_DATA, C_DATA_E)

# --- model layer
box(1.62, 2.83, 2.95, 1.00, "Q1  signal structure",
    "Kruskal" + EN + "Wallis + Mann" + EN + "Whitney\nclassifier, macro-$F_1$\n"
    "$\\Rightarrow$ F01, Fpeak, Q50",
    C_MODEL, C_MODEL_E)
box(5.00, 2.83, 2.95, 1.00, "Q2  propagation",
    "fidelity $F_t(d)$ from 3 metrics\nthresholds 0.5 / 0.6 / 0.7\n"
    "$\\Rightarrow$ 3$\\times$2 effective ranges",
    C_MODEL, C_MODEL_E)
box(8.38, 2.83, 2.95, 1.00, "Q3  behaviour",
    "paired McNemar + GEE\n8 combinations, censored AFT\n"
    "$\\Rightarrow$ $P_{\\mathrm{recruit}}(d)$, latency",
    C_MODEL, C_MODEL_E)

arrow(1.62, 3.81, 1.62, 3.33)
arrow(5.00, 3.81, 5.00, 3.33)
arrow(8.38, 3.81, 8.38, 3.33)

# --- index layer
box(5.00, 1.42, 6.55, 0.88, "Q4  communication effectiveness index",
    "$\\mathrm{CEI}(d)=F_t(d)\\times P_{\\mathrm{recruit}}(d\\mid c,t)$"
    "  $\\Rightarrow$  behaviour-limited radius, expected responders, scenarios",
    C_Q4, C_Q4_E, tsize=8.2, bsize=7.2)

arrow(1.62, 2.33, 3.20, 1.86)
arrow(5.00, 2.33, 5.00, 1.86)
arrow(8.38, 2.33, 6.80, 1.86)

# --- advice layer
box(5.00, 0.52, 6.55, 0.62, "Conservation advice",
    "200 m buffer  |  3 dB limit in 0.5" + EN + "2 kHz  |  monitoring metric  |  stated limitations",
    C_OUT, C_OUT_E, tsize=8.0, bsize=7.1)
arrow(5.00, 0.98, 5.00, 0.83)

fig.tight_layout(pad=0.1)
fig.savefig(OUT / "fig0_route.png", dpi=300, bbox_inches="tight")
print("saved", (OUT / "fig0_route.png").stat().st_size // 1024, "KB")
