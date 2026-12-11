import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm
import schemdraw.logic as logic
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "build", "img")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "svg.fonttype": "path",
    "axes.spines.top": False,
    "axes.spines.right": False,
})
schemdraw.config(fontsize=12, lw=1.4, font="DejaVu Sans")

ACC = "#1f5fbf"   # accent (blue)
RED = "#c0392b"
GRN = "#2e8b57"
GRY = "#777777"


def schem_panel(ax, build, label=None):
    """Draw a schemdraw circuit (built by build(d)) into a matplotlib axis."""
    d = schemdraw.Drawing(canvas=ax, show=False)
    build(d)
    d.draw(show=False)
    ax.set_aspect("equal")
    ax.axis("off")
    if label:
        ax.set_title(label, loc="left", fontsize=12, fontweight="bold", pad=14)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".svg"), bbox_inches="tight", pad_inches=0.08)
    fig.savefig(os.path.join(OUT, "..", "png_" + name + ".png"), bbox_inches="tight", dpi=70)
    plt.close(fig)


def single(build, name, w=6, h=3.2):
    fig, ax = plt.subplots(figsize=(w, h))
    schem_panel(ax, build)
    save(fig, name)


def plot_axes(ax, xlabel, ylabel):
    """Axes through origin with arrows, physics-style."""
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False, ms=5)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False, ms=5)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(1.0, -0.02, xlabel, transform=ax.get_yaxis_transform(), ha="right", va="top")
    ax.text(0.01, 1.0, ylabel, transform=ax.get_xaxis_transform(), ha="left", va="top")
