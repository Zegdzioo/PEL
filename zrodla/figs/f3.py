from common import *
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch, Polygon


def arrow(ax, p, q, color="k", lw=1.4, ms=12):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw))


def r3_1():
    fig = plt.figure(figsize=(11, 3.8))
    ax = fig.add_axes([0.0, 0.0, 0.55, 1.0])
    ax.set_xlim(-1.5, 11); ax.set_ylim(-3.2, 4.2); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 4, 2.4, fc="#d3e2f7", ec="k"))
    ax.add_patch(Rectangle((4, 0), 1.0, 2.4, fc="#f6d5d0", ec="k"))
    ax.add_patch(Rectangle((5, 0), 4.5, 2.4, fc="#d3e2f7", ec="k"))
    ax.text(2, 1.9, "n⁺  emiter E", ha="center", fontsize=10)
    ax.text(4.5, 2.6, "p\nbaza B", ha="center", va="bottom", fontsize=10)
    ax.text(7.25, 1.9, "n  kolektor C", ha="center", fontsize=10)
    arrow(ax, (0.6, 1.0), (8.9, 1.0), ACC, lw=2.2, ms=16)
    ax.text(2.2, 0.45, "elektrony", color=ACC, fontsize=9, ha="center")
    arrow(ax, (4.3, 1.0), (4.3, 2.7), RED, lw=1.2)
    ax.text(5.3, 3.0, "rekombinacja → mały $I_B$", color=RED, fontsize=8.5, ha="left")
    # wires
    for x, lab in ((-0.0, "E"), (9.5, "C")):
        pass
    ax.plot([0, -0.8, -0.8], [1.2, 1.2, -2.2], "k", lw=1.2)
    ax.plot([9.5, 10.3, 10.3], [1.2, 1.2, -2.2], "k", lw=1.2)
    ax.plot([4.5, 4.5], [0, -1.0], "k", lw=1.2)
    # U_BE battery between B and E (bottom), U_CE across
    ax.plot([4.5, 4.5], [-1.0, -1.0], "k")
    ax.plot([-0.8, 1.6], [-1.0, -1.0], "k", lw=1.2); ax.plot([2.6, 4.5], [-1.0, -1.0], "k", lw=1.2)
    ax.plot([1.6, 1.6], [-1.35, -0.65], "k", lw=1.2); ax.plot([1.9, 1.9], [-1.2, -0.8], "k", lw=2.5)
    ax.plot([1.9, 2.6], [-1.0, -1.0], "k", lw=1.2)
    ax.text(2.1, -0.55, "$U_{BE}\\approx 0{,}7$ V", ha="center", fontsize=9)
    ax.text(1.45, -1.35, "−", fontsize=10, ha="right"); ax.text(2.05, -1.35, "+", fontsize=10)
    ax.plot([-0.8, 4.6], [-2.2, -2.2], "k", lw=1.2); ax.plot([5.6, 10.3], [-2.2, -2.2], "k", lw=1.2)
    ax.plot([4.6, 4.6], [-2.55, -1.85], "k", lw=1.2); ax.plot([4.9, 4.9], [-2.4, -2.0], "k", lw=2.5)
    ax.plot([4.9, 5.6], [-2.2, -2.2], "k", lw=1.2)
    ax.text(6.0, -2.75, "$U_{CE}$ (np. 5 V)", ha="left", fontsize=9)
    ax.text(4.45, -2.55, "−", fontsize=10, ha="right"); ax.text(5.05, -2.55, "+", fontsize=10)
    ax.text(-1.4, 3.9, "(a) struktura npn", fontsize=12, fontweight="bold")
    ax.text(-1.4, -3.15, "B-E: przewodzenie, B-C: zaporowo", fontsize=9, color="#444")

    ax2 = fig.add_axes([0.58, 0.05, 0.42, 0.82])

    def syms(d):
        for x0, E, nm in ((0, elm.BjtNpn, "NPN"), (4, elm.BjtPnp, "PNP")):
            q = d.add(E(circle=True).right().at((x0, 0)))
            d.add(elm.Line().at(q.base).left(0.8))
            top = q.collector if nm == "NPN" else q.emitter
            bot = q.emitter if nm == "NPN" else q.collector
            d.add(elm.Line().at(top).up(0.7))
            d.add(elm.Line().at(bot).down(0.7))
            d.add(elm.Label().at((x0 - 1.05, 0)).label("B"))
            d.add(elm.Label().at((x0 + 1.05, 1.2)).label("C" if nm == "NPN" else "E"))
            d.add(elm.Label().at((x0 + 1.05, -1.2)).label("E" if nm == "NPN" else "C"))
            d.add(elm.Label().at((x0 + 0.75, -1.9)).label(nm))
    schem_panel(ax2, syms)
    ax2.set_title("(b) symbole", loc="left", fontsize=12, fontweight="bold", pad=10)
    save(fig, "r3_1")


def r3_2():
    fig, ax = plt.subplots(figsize=(5, 3.6))
    ib = np.linspace(0, 1, 200)
    ic = 0.85 * np.tanh(ib / 0.85 * 1.0 / 0.95)
    lin = ib
    ax.plot(ib, ic, color=ACC, lw=2)
    ax.plot(ib, lin, "--", color=GRY, lw=1)
    plot_axes(ax, "$I_B$", "$I_C$")
    ax.set_xlim(0, 1.08); ax.set_ylim(0, 1.08)
    ax.text(0.3, 0.42, "nachylenie\n$\\beta = I_C / I_B$", fontsize=10, color=ACC, ha="right")
    ax.text(0.72, 0.55, "nasycenie –\n$I_C$ ogranicza obwód", fontsize=9, color="#444")
    ax.text(0.98, 1.02, "$I_C = \\beta I_B$", fontsize=9, color=GRY, ha="right")
    ax.text(0.98, 0.04, "$U_{CE}$ = const", fontsize=9, ha="right", color="#444")
    save(fig, "r3_2")


def r3_3():
    fig, ax = plt.subplots(figsize=(7.4, 4.4))
    u = np.linspace(0, 10, 400)
    ibs = [1, 2, 3, 4, 5]
    ax.axvspan(0, 0.45, color="#f6d5d0", alpha=0.7, lw=0)
    ax.axhspan(0, 0.12, color="#e6e6e6", lw=0)
    for k in ibs:
        ic = k * (1 - np.exp(-u / 0.12)) * (1 + u / 60)
        ax.plot(u, ic, color=ACC, lw=1.8)
        ax.text(10.1, ic[-1], f"$I_{{B{k}}}$", va="center", fontsize=9)
    ax.plot(u, 0.06 * (1 - np.exp(-u / 0.12)), color=ACC, lw=1.2)
    ax.text(10.1, 0.0, "$I_B = 0$", va="bottom", fontsize=9)
    uu = np.linspace(2.2, 10, 100)
    ax.plot(uu, 12 / uu, "--", color=RED, lw=1)
    ax.text(2.4, 5.6, "$P_{D(max)} = U_{CE} I_C$", color=RED, fontsize=9)
    plot_axes(ax, "$U_{CE}$", "$I_C$")
    ax.set_xlim(0, 11.2); ax.set_ylim(0, 6.2)
    ax.text(0.22, 6.0, "nasycenie\n$U_{CE}\\approx 0{,}3$ V", fontsize=9, ha="left", va="top", color=RED,
            bbox=dict(fc="white", ec="none", alpha=0.8))
    ax.text(5.5, 3.6, "obszar aktywny\n$I_C = \\beta I_B$", fontsize=11, ha="center", color=ACC,
            bbox=dict(fc="white", ec="none", alpha=0.85))
    ax.annotate("zatkanie: $I_B = 0$, $I_C = I_{CE0}\\approx 0$", xy=(7, 0.07), xytext=(5.2, 0.55),
                fontsize=9, arrowprops=dict(arrowstyle="->", color="#555"))
    ax.text(8.6, 1.4 + 0.1, "$I_{B5} > \\dots > I_{B1}$", fontsize=9, color="#444")
    save(fig, "r3_3")


def ce(d):
    q = d.add(elm.BjtNpn(circle=True).at((0, 0)))
    d.add(elm.Line().at(q.base).left(1.5))
    d.add(elm.Dot(open=True).label("We", loc="left"))
    d.add(elm.Line().at(q.emitter).down(0.5))
    d.add(elm.Ground())
    d.add(elm.Resistor().at(q.collector).up(2.2).label("$R_C$", loc="bot"))
    d.add(elm.Vdd().label("$+U_{CC}$"))
    d.add(elm.Dot().at(q.collector))
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot(open=True).label("Wy", loc="right"))


def cb(d):
    q = d.add(elm.BjtNpn(circle=True).at((0, 0)).theta(90).flip())
    d.add(elm.Line().at(q.emitter).left(1.2))
    d.add(elm.Dot(open=True).label("We", loc="left"))
    d.add(elm.Line().at(q.base).down(0.6))
    d.add(elm.Ground())
    d.add(elm.Line().at(q.collector).right(0.8))
    dd = d.add(elm.Dot())
    d.push()
    d.add(elm.Resistor().up(2).label("$R_C$", loc="bot"))
    d.add(elm.Vdd().label("$+U_{CC}$"))
    d.pop()
    d.add(elm.Line().right(1.2))
    d.add(elm.Dot(open=True).label("Wy", loc="right"))


def cc(d):
    q = d.add(elm.BjtNpn(circle=True).at((0, 0)))
    d.add(elm.Line().at(q.base).left(1.5))
    d.add(elm.Dot(open=True).label("We", loc="left"))
    d.add(elm.Line().at(q.collector).up(1.2))
    d.add(elm.Vdd().label("$+U_{CC}$"))
    d.add(elm.Dot().at(q.emitter))
    d.push()
    d.add(elm.Resistor().down(2).label("$R_E$", loc="bot"))
    d.add(elm.Ground())
    d.pop()
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot(open=True).label("Wy", loc="right"))


def r3_4():
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.8))
    schem_panel(axs[0], ce, "(a) wspólny emiter WE")
    schem_panel(axs[1], cb, "(b) wspólna baza WB")
    schem_panel(axs[2], cc, "(c) wspólny kolektor WC")
    save(fig, "r3_4")


def r3_5():
    fig = plt.figure(figsize=(11, 3.8))
    ax = fig.add_axes([0.0, 0.0, 0.62, 1.0])
    ax.set_xlim(-2, 12); ax.set_ylim(-3.3, 4.3); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0, -1.5), 10, 3, fc="#d3e2f7", ec="k"))
    ax.add_patch(Rectangle((2, 1.5), 6, 1.0, fc="#f6d5d0", ec="k"))
    ax.add_patch(Rectangle((2, -2.5), 6, 1.0, fc="#f6d5d0", ec="k"))
    # depletion wedges (wider near drain)
    ax.add_patch(Polygon([(2, 1.5), (8, 1.5), (8, 0.35), (2, 1.05)], fc="#eeeeee", ec="k", ls="--", lw=0.8))
    ax.add_patch(Polygon([(2, -1.5), (8, -1.5), (8, -0.35), (2, -1.05)], fc="#eeeeee", ec="k", ls="--", lw=0.8))
    ax.text(5, 1.95, "p", ha="center", va="center"); ax.text(5, -2.05, "p", ha="center", va="center")
    ax.text(1.0, 0, "kanał n", ha="center", va="center", fontsize=9)
    arrow(ax, (2.3, 0), (9.6, 0), ACC, lw=2, ms=14)
    ax.text(5.0, 0.3, "$I_D$", color=ACC, ha="center")
    ax.text(5.0, 1.2, "obszar zubożony", ha="center", fontsize=8, color="#555")
    # electrodes
    ax.plot([0, -1], [0, 0], "k", lw=1.4); ax.text(-1.3, 0, "S", va="center", ha="right", fontsize=12)
    ax.plot([10, 11], [0, 0], "k", lw=1.4); ax.text(11.3, 0, "D", va="center", fontsize=12)
    ax.plot([5, 5], [2.5, 3.2], "k", lw=1.4); ax.plot([5, 5], [-2.5, -3.0], "k", lw=1.4)
    ax.plot([5, 11.5, 11.5], [-3.0, -3.0, -3.0], "k", lw=0)
    ax.text(5.25, 3.2, "G", va="center", fontsize=12)
    ax.text(5.25, -3.0, "G (połączone)", va="center", fontsize=9)
    ax.text(10.2, 2.6, "kanał najwęższy\nprzy drenie", fontsize=8.5, color="#444", ha="center")
    ax.text(-1.9, 3.9, "(a) struktura JFET z kanałem n", fontsize=12, fontweight="bold")
    ax.text(-1.9, 3.15, "$U_{GS} < 0$: złącze bramka-kanał zaporowo", fontsize=9, color="#444")
    ax2 = fig.add_axes([0.7, 0.15, 0.22, 0.6])

    ax2.set_xlim(-2.2, 2.2); ax2.set_ylim(-2.2, 2.2); ax2.set_aspect("equal"); ax2.axis("off")
    from matplotlib.patches import Circle as Ci
    ax2.add_patch(Ci((0.1, 0), 1.2, fc="none", ec="k", lw=1.4))
    ax2.plot([0, 0], [-0.8, 0.8], "k", lw=2.2)                 # channel bar
    ax2.plot([0, 0.7, 0.7], [0.55, 0.55, 2.0], "k", lw=1.4)    # drain
    ax2.plot([0, 0.7, 0.7], [-0.55, -0.55, -2.0], "k", lw=1.4) # source
    ax2.plot([-1.9, 0], [-0.55, -0.55], "k", lw=1.4)           # gate lead
    ax2.add_patch(FancyArrowPatch((-0.75, -0.55), (-0.02, -0.55), arrowstyle="-|>", mutation_scale=16, color="k", lw=0))
    ax2.text(0.9, 1.8, "D", fontsize=12); ax2.text(0.9, -1.95, "S", fontsize=12); ax2.text(-2.1, -0.35, "G", fontsize=12)
    ax2.text(-2.1, 1.55, "strzałka do kanału\n= kanał n", fontsize=8, color="#444")
    ax2.set_title("(b) symbol (kanał n)", loc="left", fontsize=12, fontweight="bold", pad=10)
    save(fig, "r3_5")


def r3_6():
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    Up = -4.0; Idss = 5.0
    u = np.linspace(0, 12, 500)
    vgs = [0, -0.8, -1.6, -2.4]
    for k, vg in enumerate(vgs):
        vsat = vg - Up
        isat = Idss * (1 - vg / Up) ** 2
        i = np.where(u < vsat, Idss * (2 * (1 - vg / Up) * u / (-Up) - (u / Up) ** 2), isat)
        i = i * (1 + u / 120)
        ax.plot(u, i, color=ACC, lw=1.8)
        lab = "$U_{GS0} = 0$" if k == 0 else f"$U_{{GS{k}}} < U_{{GS{k-1}}}$"
        ax.text(12.15, i[-1], lab, va="center", fontsize=9)
    ax.plot([0, 12], [0.03, 0.03], color=RED, lw=2.5)
    ax.text(6.0, 0.12, "$U_{GS} \\leq U_P$: kanał zamknięty", va="bottom", fontsize=9, color=RED, ha="center")
    vv = np.linspace(0, 4.0, 100)
    ax.plot(vv, Idss * (vv / -Up) ** 2 * 1.02, "k--", lw=1.4)
    ax.annotate("$U_{DS\\,sat} = U_{GS} - U_P$", xy=(3.3, 3.45), xytext=(4.6, 4.5), fontsize=10,
                arrowprops=dict(arrowstyle="->", color="k"))
    xs = np.linspace(0, 4.0, 100); ys = Idss * (xs / -Up) ** 2 * 1.02
    ax.fill_between(xs, ys, 6.0, color="#e4e2f5", lw=0)
    ax.axvspan(4.0, 12, ymin=0, ymax=1, color="#dff0f5", lw=0, zorder=0)
    ax.fill_between(xs, 0, ys, color="#dff0f5", lw=0, zorder=0)
    ax.text(1.05, 3.4, "obszar\nwzmocnienia\n(liniowy)", fontsize=10, ha="center", color="#3a2f8f")
    ax.text(8.0, 3.9, "obszar nasycenia", fontsize=11, ha="center", color="#1f6f8b", fontweight="bold")
    plot_axes(ax, "$U_{DS}$", "$I_D$")
    ax.set_xlim(0, 12.6); ax.set_ylim(0, 6.2)
    save(fig, "r3_6")


if __name__ == "__main__":
    r3_1(); r3_2(); r3_3(); r3_4(); r3_5(); r3_6()
