"""Draws the figure for the derivatives appendix (run: python make_figures.py).

Same palette and style as the session figures.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, AMBER, TEAL = "#2165B6", "#E9A23B", "#2A9D8F"
INK, MUTED, GRID = "#2B2B2B", "#6B6B6B", "#E4E4E4"
HERE = os.path.dirname(os.path.abspath(__file__))

plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 11, "axes.edgecolor": "#BBBBBB",
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "lines.linewidth": 2.2,
    "svg.fonttype": "none", "legend.frameon": False,
})

P = lambda q: -2 * q ** 2 + 170 * q - 2600
q = np.linspace(15, 70, 300)
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.plot(q, P(q), color=BLUE, label="Profit P(q)")
t1 = np.linspace(22, 37, 50)
ax.plot(t1, P(30) + 50 * (t1 - 30), color=AMBER, linestyle="--", label="Tangent lines")
t2 = np.linspace(33, 52, 50)
ax.plot(t2, P(42.5) + 0 * t2, color=AMBER, linestyle="--")
for x, txt, dx, dy in [(30, "q = 30: slope 50\n(one more bike adds about €50)", -14, 380),
                       (42.5, "q = 42.5: slope 0\n(the maximum)", 2, 280)]:
    ax.plot([x], [P(x)], "o", ms=8, color=INK, mec="white", mew=2, zorder=5)
    ax.annotate(txt, (x, P(x)), (x + dx, P(x) + dy), color=INK)
ax.axhline(0, color=MUTED, linewidth=1)
ax.set_xlim(15, 70); ax.set_ylim(-1200, 1700)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.set_xlabel("Bikes sold per month, q"); ax.set_ylabel("Profit in euros per month")
ax.legend(loc="lower center")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "tangent.svg"), format="svg")
