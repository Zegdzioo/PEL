from common import *
import numpy as np
from matplotlib.patches import Rectangle, Circle


def W(d, *pts):
    for p, q in zip(pts[:-1], pts[1:]):
        d.add(elm.Line().at(p).to(q))


def dot(d, p):
    d.add(elm.Dot().at(p))


def gate(d, kind, x, y, n=2):
    g = getattr(logic, kind)(inputs=n) if n != 2 else getattr(logic, kind)()
    return d.add(g.right().at((x, y)))


def tied(d, kind, x, y, src):
    """Gate used as inverter: both inputs tied together, fed from point src (same y)."""
    g = gate(d, kind, x, y)
    W(d, (x - 0.4, y + 0.25), (x, y + 0.25))
    W(d, (x - 0.4, y - 0.25), (x, y - 0.25))
    W(d, (x - 0.4, y - 0.25), (x - 0.4, y + 0.25))
    dot(d, (x - 0.4, y))
    W(d, src, (x - 0.4, y))
    return g


def lab(d, p, text, loc="left", **kw):
    d.add(elm.Label().at(p).label(text, **kw))


def xor_net(d, kind):
    out_x = 1.85 if kind == "Nand" else 1.9
    lab(d, (-0.35, 1.5), "A"); lab(d, (-0.35, -1.5), "B")
    gate(d, kind, 2.5, 0); gate(d, kind, 6, 1.25); gate(d, kind, 6, -1.25); gate(d, kind, 9.5, 0)
    W(d, (0, 1.5), (6, 1.5)); dot(d, (1.5, 1.5)); W(d, (1.5, 1.5), (1.5, 0.25), (2.5, 0.25))
    W(d, (0, -1.5), (6, -1.5)); dot(d, (1.5, -1.5)); W(d, (1.5, -1.5), (1.5, -0.25), (2.5, -0.25))
    W(d, (2.5 + out_x, 0), (5, 0)); dot(d, (5, 0))
    W(d, (5, 0), (5, 1.0), (6, 1.0)); W(d, (5, 0), (5, -1.0), (6, -1.0))
    W(d, (6 + out_x, 1.25), (8.6, 1.25), (8.6, 0.25), (9.5, 0.25))
    W(d, (6 + out_x, -1.25), (8.6, -1.25), (8.6, -0.25), (9.5, -0.25))
    W(d, (9.5 + out_x, 0), (12.3, 0))
    lab(d, (12.6, 0), "Y")
    for nm, p in (("$N_1$", (3.4, 0.75)), ("$N_2$", (6.9, 2.0)), ("$N_3$", (6.9, -0.5)), ("$N_4$", (10.4, 0.75))):
        lab(d, p, nm, color=GRY)


def inv_net(d, kind):
    """NAND from NORs (kind='Nor') or NOR from NANDs (kind='Nand')."""
    out_x = 1.85 if kind == "Nand" else 1.9
    lab(d, (-0.35, 1.2), "A"); lab(d, (-0.35, -1.2), "B")
    tied(d, kind, 1.6, 1.2, (0, 1.2)); tied(d, kind, 1.6, -1.2, (0, -1.2))
    gate(d, kind, 5, 0)
    W(d, (1.6 + out_x, 1.2), (4.3, 1.2), (4.3, 0.25), (5, 0.25))
    W(d, (1.6 + out_x, -1.2), (4.3, -1.2), (4.3, -0.25), (5, -0.25))
    tied(d, kind, 8.0, 0, (5 + out_x, 0))
    W(d, (8 + out_x, 0), (10.6, 0)); lab(d, (10.9, 0), "Y")
    na, nb = ("$\\overline{A}$", "$\\overline{B}$")
    lab(d, (3.9, 1.5), na, color=ACC); lab(d, (3.9, -0.9), nb, color=ACC)
    mid = "$AB$" if kind == "Nor" else "$A+B$"
    fin = "$\\overline{AB}$" if kind == "Nor" else "$\\overline{A+B}$"
    lab(d, (7.1, 0.35), mid, color=ACC); lab(d, (10.3, 0.4), fin, color=ACC)


def iec_box(ax, x, y, sym, bubble):
    ax.add_patch(Rectangle((x, y - 0.75), 1.3, 1.5, fc="white", ec="k", lw=1.4))
    ax.text(x + 0.65, y + 0.45, sym, ha="center", va="center", fontsize=12)
    for yy in (y + 0.4, y - 0.4):
        ax.plot([x - 0.6, x], [yy, yy], "k", lw=1.4)
    ax.text(x - 0.75, y + 0.4, "A", ha="right", va="center"); ax.text(x - 0.75, y - 0.4, "B", ha="right", va="center")
    xo = x + 1.3
    if bubble:
        ax.add_patch(Circle((xo + 0.12, y), 0.12, fc="white", ec="k", lw=1.4)); xo += 0.24
    ax.plot([xo, xo + 0.6], [y, y], "k", lw=1.4); ax.text(xo + 0.75, y, "Y", va="center")


def symbols_fig(name, ansi, iec_sym, bubble, net_kind, net_fn, title_b):
    fig = plt.figure(figsize=(12, 3.4))
    ax = fig.add_axes([0.0, 0.05, 0.27, 0.75])

    def b(d):
        g = d.add(getattr(logic, ansi)().right().at((0, 0)))
        W(d, (-0.6, 0.25), (0, 0.25)); W(d, (-0.6, -0.25), (0, -0.25))
        W(d, g.out, (g.out[0] + 0.6, 0))
        lab(d, (-0.85, 0.25), "A"); lab(d, (-0.85, -0.25), "B"); lab(d, (g.out[0] + 0.85, 0), "Y")
        lab(d, (0.9, -1.1), "ANSI/IEEE", color=GRY)
        lab(d, (5.0, -1.1), "IEC", color=GRY)
        W(d, (4.0, 1.0), (4.0001, 1.0))
    schem_panel(ax, b, "(a) symbole")
    iec_box(ax, 4.4, 0, iec_sym, bubble)
    ax.set_xlim(-1.3, 7.6); ax.set_ylim(-1.4, 1.2)
    ax2 = fig.add_axes([0.31, 0.02, 0.68, 0.8])
    schem_panel(ax2, net_fn, title_b)
    save(fig, name)


def r7_5():
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.axis("off"); ax.set_xlim(-1.2, 10); ax.set_ylim(-0.6, 5.8)
    def col(x, lo_top, hi_bot, title, right=False):
        ax.add_patch(Rectangle((x, 0), 1.4, lo_top, fc="#9fd3a8", ec="k"))
        ax.add_patch(Rectangle((x, lo_top), 1.4, hi_bot - lo_top, fc="#eeeeee", ec="k", hatch="///"))
        ax.add_patch(Rectangle((x, hi_bot), 1.4, 5 - hi_bot, fc="#f4a6a0", ec="k"))
        ax.text(x + 0.7, lo_top / 2, "L", ha="center", va="center", fontsize=13, fontweight="bold")
        ax.text(x + 0.7, (lo_top + hi_bot) / 2, "?", ha="center", va="center", fontsize=13, fontweight="bold")
        ax.text(x + 0.7, (hi_bot + 5) / 2, "H", ha="center", va="center", fontsize=13, fontweight="bold")
        ax.text(x + 0.7, 5.25, title, ha="center", fontsize=11, fontweight="bold")
        for v in (0, lo_top, hi_bot, 5):
            if right:
                ax.text(x + 1.5, v, f"{v:.1f} V".replace(".", ","), ha="left", va="center", fontsize=9)
            else:
                ax.text(x - 0.1, v, f"{v:.1f} V".replace(".", ","), ha="right", va="center", fontsize=9)
    col(0.6, 0.4, 2.4, "wyjście")
    col(4.6, 0.8, 2.0, "wejście", right=True)
    for y0, y1, ytxt in ((0.4, 0.8, 0.6), (2.0, 2.4, 2.2)):
        ax.plot([2.0, 4.6], [y0, y0], ":", color="#555"); ax.plot([2.0, 4.6], [y1, y1], ":", color="#555")
        ax.annotate("", xy=(2.3, y0), xytext=(2.3, y1), arrowprops=dict(arrowstyle="<->", color=RED, shrinkA=0, shrinkB=0))
        ax.text(2.42, ytxt, "margines 0,4 V", fontsize=8.5, color=RED, va="center")
    ax.text(7.0, 4.1, "H – stan wysoki\n? – stan nieokreślony\nL – stan niski", fontsize=9.5, va="top")
    ax.text(7.0, 1.2, "zasilanie\n+5 V ± 5%", fontsize=9.5)
    save(fig, "r7_5")


def r7_6():
    def b(d):
        for i, y in enumerate((2.4, 0.0, -2.4)):
            gate(d, "Nand", 0, y)
            W(d, (-0.5, y + 0.25), (0, y + 0.25)); W(d, (-0.5, y - 0.25), (0, y - 0.25))
            lab(d, (-0.85, y + 0.25), f"$A_{i+1}$"); lab(d, (-0.85, y - 0.25), f"$B_{i+1}$")
            W(d, (1.85, y), (3.2, y)); dot(d, (3.2, y))
            lab(d, (2.15, y + 0.35), "*", color=RED)
        W(d, (3.2, -2.4), (3.2, 3.2))
        d.add(elm.Resistor().at((3.2, 3.2)).up(1.8).label("1–5 kΩ", loc="bot"))
        d.add(elm.Vdd().label("$+U_{CC}$"))
        W(d, (3.2, 0.9), (5.0, 0.9)); dot(d, (3.2, 0.9))
        d.add(elm.Dot(open=True).at((5.0, 0.9)).label("Y", loc="right"))
        lab(d, (0.9, -3.6), "* wyjścia typu otwarty kolektor", color=RED)
    fig = plt.figure(figsize=(11, 4.2))
    ax = fig.add_axes([0.0, 0.0, 0.45, 0.9]); schem_panel(ax, b, "(a) iloczyn na przewodzie")
    ax2 = fig.add_axes([0.52, 0.05, 0.46, 0.8])

    def b2(d):
        for i, y in enumerate((2.0, 0.0, -2.0)):
            gate(d, "Nand", 0, y)
            W(d, (-0.5, y + 0.25), (0, y + 0.25)); W(d, (-0.5, y - 0.25), (0, y - 0.25))
        d.add(logic.And(inputs=3).right().at((4.0, 0)))
        W(d, (1.85, 2.0), (3.3, 2.0), (3.3, 0.33), (4.0, 0.33))
        W(d, (1.85, 0.0), (4.0, 0.0))
        W(d, (1.85, -2.0), (3.3, -2.0), (3.3, -0.33), (4.0, -0.33))
        W(d, (5.85, 0), (6.6, 0)); lab(d, (6.9, 0), "Y")
        lab(d, (2.6, -3.1), "$Y = \\overline{A_1B_1}\\cdot\\overline{A_2B_2}\\cdot\\overline{A_3B_3}$")
    schem_panel(ax2, b2, "(b) odpowiednik z bramek standardowych")
    save(fig, "r7_6")


def r7_7():
    from matplotlib.patches import FancyBboxPatch
    fig, ax = plt.subplots(figsize=(5, 4.6))
    ax.set_xlim(-1.3, 4.3); ax.set_ylim(-1.0, 5.0); ax.set_aspect("equal"); ax.axis("off")
    gray = ["00", "01", "11", "10"]
    ones = {0, 1, 4, 5, 7, 13, 15}
    for r, ab in enumerate(gray):
        for c, cd in enumerate(gray):
            v = int(ab + cd, 2)
            x, y = c, 3 - r
            ax.add_patch(Rectangle((x, y), 1, 1, fc="white", ec="k", lw=1))
            ax.text(x + 0.5, y + 0.5, "1" if v in ones else "0", ha="center", va="center", fontsize=14,
                    fontweight="bold" if v in ones else "normal")
            ax.text(x + 0.85, y + 0.12, str(v), ha="center", va="center", fontsize=7, color=GRY)
        ax.text(-0.15, 3 - r + 0.5, ab, ha="right", va="center", fontsize=11)
    for c, cd in enumerate(gray):
        ax.text(c + 0.5, 4.15, cd, ha="center", va="bottom", fontsize=11)
    ax.plot([-0.9, 0], [4.9, 4.0], "k", lw=1)
    ax.text(-0.95, 4.35, "AB", fontsize=11, ha="center"); ax.text(-0.2, 4.75, "CD", fontsize=11)
    ax.add_patch(FancyBboxPatch((0.08, 2.08), 1.84, 1.84, boxstyle="round,pad=0,rounding_size=0.25",
                                fc=ACC, alpha=0.15, ec=ACC, lw=2.2))
    ax.add_patch(FancyBboxPatch((1.14, 1.14), 1.72, 1.72, boxstyle="round,pad=0,rounding_size=0.25",
                                fc="none", ec=RED, lw=2.2, ls="--"))
    ax.text(-1.25, -0.55, "niebieska: $\\overline{A}\\,\\overline{C}$ (komórki 0, 1, 4, 5)", fontsize=10, color=ACC)
    ax.text(-1.25, -0.95, "czerwona: $BD$ (komórki 5, 7, 13, 15)", fontsize=10, color=RED)
    save(fig, "r7_7")


def r7_8():
    def b(d):
        lab(d, (-0.35, 3.0), "A"); lab(d, (-0.35, 1.5), "C"); lab(d, (-0.35, 0.0), "B"); lab(d, (-0.35, -0.5), "D")
        tied(d, "Nand", 1.8, 3.0, (0, 3.0))
        tied(d, "Nand", 1.8, 1.5, (0, 1.5))
        gate(d, "Nand", 5.2, 2.25)
        gate(d, "Nand", 5.2, -0.25)
        gate(d, "Nand", 9.0, 0.8, n=3)
        W(d, (1.8 + 1.85, 3.0), (4.6, 3.0), (4.6, 2.5), (5.2, 2.5))
        W(d, (1.8 + 1.85, 1.5), (4.2, 1.5)); dot(d, (4.2, 1.5))
        W(d, (4.2, 1.5), (4.2, 2.0), (5.2, 2.0))
        W(d, (4.2, 1.5), (4.2, 0.8), (9.0, 0.8))
        W(d, (0, 0.0), (5.2, 0.0)); W(d, (0, -0.5), (5.2, -0.5))
        W(d, (5.2 + 1.85, 2.25), (8.0, 2.25), (8.0, 1.13), (9.0, 1.13))
        W(d, (5.2 + 1.85, -0.25), (8.4, -0.25), (8.4, 0.47), (9.0, 0.47))
        W(d, (9.0 + 1.85, 0.8), (11.8, 0.8)); lab(d, (12.1, 0.8), "Y")
        for t, p in (("$G_1$", (2.7, 3.75)), ("$G_2$", (2.7, 0.75)), ("$G_3$", (6.1, 3.0)), ("$G_4$", (6.1, -1.0)), ("$G_5$", (9.9, 1.75))):
            lab(d, p, t, color=GRY)
        lab(d, (4.0, 3.3), "$\\overline{A}$", color=ACC)
        lab(d, (3.85, 1.15), "$\\overline{C}$", color=ACC)
        lab(d, (7.4, 2.65), "$\\overline{\\overline{A}\\,\\overline{C}}$", color=ACC)
        lab(d, (7.5, -0.65), "$\\overline{BD}$", color=ACC)
    fig, ax = plt.subplots(figsize=(9.5, 4))
    schem_panel(ax, b)
    save(fig, "r7_8")


if __name__ == "__main__":
    symbols_fig("r7_1", "Xor", "=1", False, "Nand", lambda d: xor_net(d, "Nand"), "(b) EXOR z 4 bramek NAND")
    symbols_fig("r7_2", "Xnor", "=1", True, "Nor", lambda d: xor_net(d, "Nor"), "(b) EXNOR z 4 bramek NOR")
    symbols_fig("r7_3", "Nand", "&", True, "Nor", lambda d: inv_net(d, "Nor"), "(b) NAND z 4 bramek NOR")
    symbols_fig("r7_4", "Nor", "≥1", True, "Nand", lambda d: inv_net(d, "Nand"), "(b) NOR z 4 bramek NAND")
    r7_5(); r7_6(); r7_7(); r7_8()
