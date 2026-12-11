from common import *
import numpy as np


def noninv(d):
    op = d.add(elm.Opamp(leads=True).right().flip())   # + on top
    d.add(elm.Line().at(op.in1).left(1.2))             # + input (flipped: in1 is '-'? handled below)


def opamp_with_pm(d, plus_top):
    op = d.add(elm.Opamp(leads=True).right())
    if plus_top:
        op.flip()
    return op


def r5_1():
    def b(d):
        op = d.add(elm.Opamp(leads=True).right().flip())
        # after flip: in2 (+) on top, in1 (-) on bottom
        d.add(elm.Line().at(op.in2).left(1.5))
        d.add(elm.Dot(open=True).label("$U_{IN}$", loc="left"))
        d.add(elm.Line().at(op.in1).left(0.6))
        n = d.add(elm.Dot())
        d.add(elm.Line().down(1.2))
        m = d.add(elm.Dot())
        d.add(elm.Resistor().right().tox(op.out).label("$R_2$", loc="bot"))
        d.add(elm.Line().up().toy(op.out))
        d.add(elm.Dot())
        d.add(elm.Line().at(op.out).right(1.2))
        d.add(elm.Dot(open=True).label("$U_{OUT}$", loc="right"))
        d.add(elm.Resistor().at(m.center).down(2).label("$R_1$", loc="bot"))
        d.add(elm.Ground())
        d.add(elm.Label().at((m.center[0] - 0.6, m.center[1] + 0.2)).label("$U^-$", color=ACC))
    fig, ax = plt.subplots(figsize=(6.4, 4))
    schem_panel(ax, b)
    save(fig, "r5_1")


def inv_like(d, inel, inlab, fbel, fblab):
    op = d.add(elm.Opamp(leads=True).right())     # '-' on top (in1)
    d.add(elm.Line().at(op.in2).left(0.6))
    d.add(elm.Ground())
    d.add(elm.Line().at(op.in1).left(0.6))
    n = d.add(elm.Dot())
    d.add(inel().left().label(inlab))
    d.add(elm.Dot(open=True).label("$U_{IN}$", loc="left"))
    d.add(elm.Line().at(n.center).up(1.6))
    d.add(fbel().right().tox(op.out).label(fblab))
    d.add(elm.Line().down().toy(op.out))
    d.add(elm.Dot())
    d.add(elm.Line().at(op.out).right(1.2))
    d.add(elm.Dot(open=True).label("$U_{OUT}$", loc="right"))
    d.add(elm.Label().at((n.center[0] + 0.1, n.center[1] - 0.6)).label("$U^-\\approx 0$", color=ACC))
    return op, n


def r5_2():
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    schem_panel(ax, lambda d: inv_like(d, elm.Resistor, "$R_1$", elm.Resistor, "$R_2$"))
    save(fig, "r5_2")


def r5_4():
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    schem_panel(ax, lambda d: inv_like(d, elm.Capacitor, "C", elm.Resistor, "R"))
    save(fig, "r5_4")


def r5_3():
    def b(d):
        op = d.add(elm.Opamp(leads=True).right())
        d.add(elm.Line().at(op.in1).left(0.6))
        n = d.add(elm.Dot())
        d.add(elm.Resistor().left().label("$R_1$"))
        d.add(elm.Dot(open=True).label("$U_1$", loc="left"))
        d.add(elm.Line().at(n.center).up(1.6))
        d.add(elm.Resistor().right().tox(op.out).label("$R_2$"))
        d.add(elm.Line().down().toy(op.out))
        d.add(elm.Dot())
        d.add(elm.Line().at(op.out).right(1.2))
        d.add(elm.Dot(open=True).label("$U_{OUT}$", loc="right"))
        d.add(elm.Line().at(op.in2).left(0.6))
        p = d.add(elm.Dot())
        d.add(elm.Resistor().left().label("$R_3$", loc="bot"))
        d.add(elm.Dot(open=True).label("$U_2$", loc="left"))
        d.add(elm.Resistor().at(p.center).down(2).label("$R_4$", loc="bot"))
        d.add(elm.Ground())
    fig, ax = plt.subplots(figsize=(6.6, 4.4))
    schem_panel(ax, b)
    save(fig, "r5_3")


def r5_5():
    fig, axs = plt.subplots(2, 1, figsize=(8, 3.8), sharex=True)
    t = np.linspace(0, 3, 3000)
    tri = 2 * np.abs(2 * ((t + 0.75) % 1) - 1) - 1    # triangle, rising at t=0
    slope = np.gradient(tri, t)
    out = -np.sign(slope)
    axs[0].plot(t, tri, color=ACC, lw=2); axs[0].set_ylabel("$U_{IN}$")
    axs[0].set_yticks([-1, 0, 1]); axs[0].set_yticklabels(["$-U_m$", "0", "$U_m$"])
    axs[1].plot(t, out, color=RED, lw=2); axs[1].set_ylabel("$U_{OUT}$")
    axs[1].set_yticks([-1, 0, 1]); axs[1].set_yticklabels(["$-4RCU_mf$", "0", "$+4RCU_mf$"])
    for ax in axs:
        ax.axhline(0, color="k", lw=0.7); ax.set_ylim(-1.35, 1.35)
    axs[1].set_xlabel("t / T")
    save(fig, "r5_5")


if __name__ == "__main__":
    r5_1(); r5_2(); r5_3(); r5_4(); r5_5()
