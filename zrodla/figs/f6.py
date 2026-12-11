from common import *
import numpy as np
from matplotlib.patches import FancyArrowPatch


def arr(ax, p, q, c=ACC):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=13, color=c, lw=2, shrinkA=0, shrinkB=0))


def r6_1():
    rng = np.random.default_rng(7)
    t = np.linspace(0, 1, 4000)
    sig = np.sin(2 * np.pi * t)
    noise = np.convolve(rng.normal(0, 0.12, t.size), np.ones(15) / 15 * 2.2, mode="same")
    x = sig + noise
    out = np.where(x > 0, 1, -1)
    fig, axs = plt.subplots(2, 1, figsize=(8, 3.8), sharex=True)
    axs[0].plot(t, x, color="#7fa7e0", lw=0.9, label="sygnał + szum")
    axs[0].plot(t, sig, color="k", lw=1.3, label="sygnał użyteczny")
    axs[0].axhline(0, color=RED, lw=1, ls="--"); axs[0].text(1.005, 0, "$U_{REF}=0$", color=RED, va="center", fontsize=9)
    axs[0].legend(frameon=False, fontsize=8, loc="upper right"); axs[0].set_ylabel("$U_{IN}$"); axs[0].set_yticks([])
    axs[1].plot(t, out, color=RED, lw=1.4); axs[1].set_ylabel("$U_{OUT}$")
    axs[1].set_yticks([-1, 1]); axs[1].set_yticklabels(["$U_{MIN}$", "$U_{MAX}$"]); axs[1].set_ylim(-1.4, 1.4)
    for xc in (0.5, 1.0):
        axs[1].axvspan(xc - 0.04, xc + 0.04, color="#f6d5d0", lw=0)
    axs[1].axvspan(0, 0.035, color="#f6d5d0", lw=0)
    axs[1].text(0.5, -1.33, "wielokrotne przełączenia", ha="center", fontsize=8.5, color=RED)
    axs[1].set_xlabel("t / T")
    save(fig, "r6_1")


def loop(ax, L, H, inverting, labels):
    lo, hi = -1, 1
    ax.set_xlim(-3.2, 3.2); ax.set_ylim(-1.55, 1.5)
    plot_axes(ax, "$U_{IN}$", "$U_{OUT}$")
    if not inverting:
        ax.plot([-3, H], [lo, lo], color=ACC, lw=2); arr(ax, (-2.2, lo), (-1.6, lo))
        ax.plot([L, 3], [hi, hi], color=ACC, lw=2); arr(ax, (2.6, hi), (2.0, hi))
        arr(ax, (H, lo), (H, hi)); arr(ax, (L, hi), (L, lo))
        ax.plot([L, H], [lo, lo], color=ACC, lw=2); ax.plot([L, H], [hi, hi], color=ACC, lw=2)
        arr(ax, (L + 0.3, lo), (H - 0.2, lo)); arr(ax, (H - 0.3, hi), (L + 0.2, hi))
    else:
        ax.plot([-3, H], [hi, hi], color=ACC, lw=2); arr(ax, (-2.2, hi), (-1.6, hi))
        ax.plot([L, 3], [lo, lo], color=ACC, lw=2); arr(ax, (2.6, lo), (2.0, lo))
        arr(ax, (H, hi), (H, lo)); arr(ax, (L, lo), (L, hi))
        arr(ax, (L + 0.3, hi), (H - 0.2, hi)); arr(ax, (H - 0.3, lo), (L + 0.2, lo))
    ax.text(L, 0.08 if L < 0 else -0.25, labels[0], ha="right" if L < 0 else "left", fontsize=10, color=RED)
    ax.text(H, -0.25 if H > 0 else 0.08, labels[1], ha="left", fontsize=10, color=RED)
    ax.text(0.08, hi + 0.12, labels[2], fontsize=9.5); ax.text(2.2, lo - 0.3, labels[3], fontsize=9.5)
    ax.annotate("", xy=(L, -1.42), xytext=(H, -1.42), arrowprops=dict(arrowstyle="<->", color="#555", shrinkA=0, shrinkB=0))
    ax.text((L + H) / 2 + 0.25, -1.4, "$\\Delta U_{IN}$", ha="center", va="bottom", fontsize=9, color="#555")


def r6_2():
    def b(d):
        op = d.add(elm.Opamp(leads=True).right().flip())   # + on top (in2)
        d.add(elm.Line().at(op.in2).left(0.6))
        p = d.add(elm.Dot())
        d.add(elm.Resistor().left().label("$R_1$"))
        d.add(elm.Dot(open=True).label("$U_{IN}$", loc="left"))
        d.add(elm.Line().at(p.center).up(1.6))
        d.add(elm.Resistor().right().tox(op.out).label("$R_2$"))
        d.add(elm.Line().down().toy(op.out))
        d.add(elm.Dot())
        d.add(elm.Line().at(op.out).right(1.0))
        d.add(elm.Dot(open=True).label("$U_{OUT}$", loc="right"))
        d.add(elm.Line().at(op.in1).left(2.0))
        d.add(elm.Dot(open=True).label("$U_{REF}$", loc="left"))
        d.add(elm.Label().at((p.center[0] + 0.2, p.center[1] + 0.35)).label("$U^+$", color=ACC))
    fig = plt.figure(figsize=(11, 3.6))
    ax = fig.add_axes([0.0, 0.05, 0.47, 0.78]); schem_panel(ax, b, "(a) schemat")
    ax2 = fig.add_axes([0.53, 0.06, 0.45, 0.8])
    loop(ax2, -0.9, 1.5, False, ["$U_{IN,L}$", "$U_{IN,H}$", "$U_{OUT,MAX}$", "$U_{OUT,MIN}$"])
    ax2.plot([0.3, 0.3], [-0.06, 0.06], "k"); ax2.text(0.3, 0.12, "$(R_1+R_2)\\,U_{REF}/R_2$", ha="left", fontsize=9)
    ax2.set_title("(b) charakterystyka przejściowa", loc="left", fontsize=12, fontweight="bold")
    save(fig, "r6_2")


def r6_3():
    def b(d):
        op = d.add(elm.Opamp(leads=True).right())   # '-' on top (in1)
        d.add(elm.Line().at(op.in1).left(2.0))
        d.add(elm.Dot(open=True).label("$U_{IN}$", loc="left"))
        d.add(elm.Line().at(op.in2).left(0.6))
        p = d.add(elm.Dot())
        d.add(elm.Line().down(1.4))
        q = d.add(elm.Dot())
        d.add(elm.Resistor().right().tox(op.out).label("$R_2$", loc="bot"))
        d.add(elm.Line().up().toy(op.out))
        d.add(elm.Dot())
        d.add(elm.Line().at(op.out).right(1.0))
        d.add(elm.Dot(open=True).label("$U_{OUT}$", loc="right"))
        d.add(elm.Resistor().at(q.center).down(1.8).label("$R_1$", loc="bot"))
        d.add(elm.Ground())
        d.add(elm.Label().at((p.center[0] - 0.55, p.center[1] - 0.6)).label("$U^+$", color=ACC))
    fig = plt.figure(figsize=(11, 3.8))
    ax = fig.add_axes([0.0, 0.0, 0.47, 0.85]); schem_panel(ax, b, "(a) schemat")
    ax2 = fig.add_axes([0.53, 0.06, 0.45, 0.8])
    loop(ax2, -1.2, 1.2, True, ["$U_{IN,L}$", "$U_{IN,H}$", "$U_{MAX}$", "$U_{MIN}$"])
    ax2.set_title("(b) charakterystyka przejściowa", loc="left", fontsize=12, fontweight="bold")
    save(fig, "r6_3")


def r6_4():
    def b(d):
        o1 = d.add(elm.Opamp(leads=True).right().flip().at((0, 2.2)))   # + top
        o2 = d.add(elm.Opamp(leads=True).right().flip().at((0, -1.0)))
        # upper: + <- UREF2, - <- UIN ; lower: + <- UIN, - <- UREF1
        d.add(elm.Line().at(o1.in2).left(2.2))
        d.add(elm.Dot(open=True).label("$U_{REF2}$", loc="left"))
        d.add(elm.Line().at(o2.in1).left(2.2))
        d.add(elm.Dot(open=True).label("$U_{REF1}$", loc="left"))
        d.add(elm.Line().at(o1.in1).left(1.2))
        a = d.add(elm.Dot())
        d.add(elm.Line().down().toy(o2.in2))
        d.add(elm.Dot())
        d.add(elm.Line().at(o2.in2).left().tox(a.center[0]))
        d.add(elm.Line().at(a.center).left(1.0))
        d.add(elm.Dot(open=True).label("$U_{IN}$", loc="left"))
        g = d.add(logic.And().right().anchor("in1").at((o1.out[0] + 1.6, (o1.out[1] + o2.out[1]) / 2 + 0.25)))
        d.add(elm.Line().at(o1.out).right(0.6))
        d.add(elm.Line().down().toy(g.in1))
        d.add(elm.Line().right().tox(g.in1))
        d.add(elm.Line().at(o2.out).right(0.6))
        d.add(elm.Line().up().toy(g.in2))
        d.add(elm.Line().right().tox(g.in2))
        d.add(elm.Line().at(g.out).right(0.8))
        d.add(elm.Dot(open=True).label("$U_{OUT}$", loc="right"))
        d.add(elm.Label().at(((g.in1[0] + g.out[0]) / 2, g.out[1] + 0.9)).label("AND"))
    fig = plt.figure(figsize=(11, 3.9))
    ax = fig.add_axes([0.0, 0.0, 0.52, 0.88]); schem_panel(ax, b, "(a) schemat")
    ax2 = fig.add_axes([0.58, 0.08, 0.4, 0.78])
    plot_axes(ax2, "$U_{IN}$", "$U_{OUT}$")
    ax2.set_xlim(-0.2, 3.2); ax2.set_ylim(-1.4, 1.5)
    r1, r2 = 1.0, 2.2
    ax2.plot([-0.2, r1, r1, r2, r2, 3.1], [-1, -1, 1, 1, -1, -1], color=ACC, lw=2)
    for x, lab in ((r1, "$U_{REF1}$"), (r2, "$U_{REF2}$")):
        ax2.plot([x, x], [-1.2, 1.2], ":", color=GRY, lw=1)
        ax2.text(x, -1.32, lab, ha="center", fontsize=10, color=RED)
    ax2.text(1.6, 1.1, "okno", ha="center", fontsize=10)
    ax2.text(0.05, 1.05, "$U_{OUT,MAX}$", fontsize=9); ax2.text(2.35, -0.85, "$U_{OUT,MIN}$", fontsize=9)
    ax2.set_title("(b) charakterystyka ($U_{REF1} < U_{REF2}$)", loc="left", fontsize=12, fontweight="bold")
    save(fig, "r6_4")


if __name__ == "__main__":
    r6_1(); r6_2(); r6_3(); r6_4()
