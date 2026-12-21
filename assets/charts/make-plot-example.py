"""Example figure in the deck's matplotlib style.

Regenerate from the repository root (uv keeps matplotlib out of system Python):

    uv run --no-project --with matplotlib python assets/charts/make-plot-example.py

The numbers are illustrative. Replace them with your own.
"""
from pathlib import Path

from matplotlib import font_manager, pyplot as plt

ASSETS = Path(__file__).resolve().parent.parent
for weight in ("Regular", "SemiBold"):
    font_manager.fontManager.addfont(ASSETS / "fonts" / f"IBMPlexSans-{weight}.ttf")
plt.style.use(ASSETS / "deck.mplstyle")

cores = [1, 2, 4, 8, 16, 32, 64, 128]
measured = [1.0, 1.95, 3.8, 7.2, 13.1, 21.5, 27.8, 30.1]

fig, ax = plt.subplots()
ax.plot(cores, cores, color="#8a9498", linewidth=1.6, linestyle=(0, (4, 3)))
ax.plot(cores, measured, marker="o")

ax.set_xscale("log", base=2)
ax.set_yscale("log", base=2)
ax.set_xticks(cores, [str(c) for c in cores])
ax.set_yticks([1, 2, 4, 8, 16, 32, 64, 128], ["1", "2", "4", "8", "16", "32", "64", "128"])
ax.minorticks_off()
ax.set_xlabel("Cores")
ax.set_ylabel("Speedup over one core")

# Direct labels instead of a legend.
ax.annotate("ideal", (64, 64), xytext=(-10, 8), textcoords="offset points",
            ha="right", va="bottom", color="#666666")
ax.annotate("measured", (128, 30.1), xytext=(-6, -12), textcoords="offset points",
            ha="right", va="top", color="#1C6D72", fontweight=600)
# The one number the slide title is about.
ax.annotate("27.8× at 64 cores,\n30.1× at 128", (64, 27.8), xytext=(-95, -80),
            textcoords="offset points", ha="center", va="top",
            arrowprops={"arrowstyle": "-", "color": "#666666", "linewidth": 1,
                        "shrinkA": 2, "shrinkB": 6})

fig.savefig(Path(__file__).with_name("scaling.svg"))
