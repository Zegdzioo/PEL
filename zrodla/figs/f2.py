from common import *
import numpy as np
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch

PCOL = "#f6d5d0"; NCOL = "#d3e2f7"; DEP = "#eeeeee"


def junction(ax, wdep, title=None, bias=None):
    ax.set_xlim(-0.6, 10.6); ax.set_ylim(-1.6, 4.3); ax.set_aspect("equal"); ax.axis("off")
    c = 5.0; l = c - wdep / 2; r = c + wdep / 2
    ax.add_patch(Rectangle((0, 0), l, 3, fc=PCOL, ec="none"))
    ax.add_patch(Rectangle((r, 0), 10 - r, 3, fc=NCOL, ec="none"))
    ax.add_patch(Rectangle((l, 0), wdep, 3, fc=DEP, ec="none"))
    ax.add_patch(Rectangle((0, 0), 10, 3, fc="none", ec="k", lw=1.2))
    ax.plot([l, l], [0, 3], "k--", lw=0.8); ax.plot([r, r], [0, 3], "k--", lw=0.8)
    rng = np.random.default_rng(3)
    # majority carriers
    for x, y in zip(rng.uniform(0.3, l - 0.3, 14), rng.uniform(0.3, 2.7, 14)):
        ax.add_patch(Circle((x, y), 0.17, fc="white", ec=RED, lw=1.2))
    for x, y in zip(rng.uniform(r + 0.3, 9.7, 14), rng.uniform(0.3, 2.7, 14)):
        ax.add_patch(Circle((x, y), 0.13, fc=ACC, ec=ACC))
    # ions in depletion
    for i, y in enumerate(np.linspace(0.45, 2.55, 4)):
        for xx in np.linspace(l + 0.3, c - 0.3, max(1, int(wdep / 1.2))):
            ax.text(xx, y, "−", ha="center", va="center", color=RED, fontsize=13, fontweight="bold")
        for xx in np.linspace(c + 0.3, r - 0.3, max(1, int(wdep / 1.2))):
            ax.text(xx, y, "+", ha="center", va="center", color=ACC, fontsize=13, fontweight="bold")
    ax.text(l / 2, 3.25, "p (anoda)", ha="center", fontsize=11)
    ax.text((10 + r) / 2, 3.25, "n (katoda)", ha="center", fontsize=11)
    ax.text(c, 3.25, "obszar\nzubożony", ha="center", fontsize=9, color="#444")
    ax.add_patch(FancyArrowPatch((r - 0.1, -0.45), (l + 0.1, -0.45), arrowstyle="-|>", mutation_scale=12, color="k"))
    ax.text(c, -0.85, "pole wewnętrzne E", ha="center", fontsize=9)
    if bias:
        lt, rt = bias
        ax.text(-0.45, 1.5, lt, ha="center", va="center", fontsize=16, fontweight="bold")
        ax.text(10.45, 1.5, rt, ha="center", va="center", fontsize=16, fontweight="bold")
    if title:
        ax.set_title(title, loc="left", fontsize=11, fontweight="bold")


def r2_1():
    fig, ax = plt.subplots(figsize=(7, 3.6))
    junction(ax, 2.6)
    ax.add_patch(Circle((0.6, -1.3), 0.15, fc="white", ec=RED)); ax.text(0.9, -1.3, "dziura (nośnik większościowy w p)", va="center", fontsize=9)
    ax.add_patch(Circle((5.9, -1.3), 0.12, fc=ACC, ec=ACC)); ax.text(6.2, -1.3, "elektron (w n)", va="center", fontsize=9)
    ax.text(8.2, -1.3, "−/+  jony domieszek", va="center", fontsize=9)
    save(fig, "r2_1")


def r2_2():
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.2))
    junction(axs[0], 4.2, "(a) zaporowo: − do p, + do n", ("−", "+"))
    junction(axs[1], 1.2, "(b) przewodzenie: + do p, − do n", ("+", "−"))
    save(fig, "r2_2")


def diode_curve(zener=False):
    fig, ax = plt.subplots(figsize=(6.4, 4))
    # display coordinates: forward U*4, reverse U/2
    Uf = np.linspace(0, 0.638, 300)
    If = 1e-4 * (np.exp(Uf / 0.06) - 1)
    If = np.clip(If, None, 4.2)
    ax.plot(Uf * 4, If, color=ACC, lw=2)
    UBR = -5.6 if zener else -9.0
    Ur = np.linspace(UBR, 0, 200)
    Ir = -0.12 * (1 - np.exp(Ur / 0.2))
    ax.plot(Ur / 2, Ir, color=ACC, lw=2)
    yb = np.linspace(-0.12, -4.0, 50)
    xb = UBR / 2 - 0.04 * (-(yb + 0.12)) ** 1.2 * (0.25 if zener else 1)
    ax.plot(xb, yb, color=RED if zener else ACC, lw=2)
    plot_axes(ax, "U", "I")
    ax.set_xlim(-5.4, 3.6); ax.set_ylim(-4.3, 4.5)
    ax.plot([2.45, 2.45], [-0.1, 0.1], "k", lw=1)
    ax.text(2.45, -0.15, "≈0,7 V", ha="center", va="top", fontsize=9)
    lab = "$-U_Z$" if zener else "$-U_{BR}$"
    ax.text(UBR / 2, 0.25, lab, ha="center", fontsize=10)
    ax.plot([UBR / 2] * 2, [0, -0.12], "k:", lw=1)
    ax.text(-0.15, -0.35, "$-I_0$", ha="right", fontsize=9)
    ax.text(1.7, 3.0, "kierunek\nprzewodzenia", fontsize=10, color="#333", ha="right")
    ax.text(-2.2, 0.6, "kierunek zaporowy", fontsize=10, color="#333", ha="center")
    if zener:
        ax.text(UBR / 2 + 0.3, -2.4, "obszar stabilizacji:\nU ≈ const przy dużej\nzmianie prądu", fontsize=9, color=RED)
        ax.text(UBR / 2 + 0.3, -3.9, "$I_{Z\\,max}$ (moc $P_{max}$)", fontsize=9)
        ax.plot([UBR / 2 - 0.25, UBR / 2 + 0.25], [-3.6, -3.6], "k", lw=0.8)
        ax.plot([UBR / 2 - 0.25, UBR / 2 + 0.25], [-0.9, -0.9], "k", lw=0.8)
        ax.text(UBR / 2 + 0.3, -0.95, "$I_{Z\\,min}$", fontsize=9, va="center")
    else:
        ax.text(UBR / 2 + 0.25, -2.6, "przebicie", fontsize=10, color="#333")
    ax.text(3.5, -1.1, "skale osi U dla obu\nkierunków są różne", fontsize=8, color=GRY, ha="right")
    return fig


def r2_3():
    save(diode_curve(False), "r2_3")


def r2_6():
    save(diode_curve(True), "r2_6")


def half(d):
    s = d.add(elm.SourceSin().up().label("$u_{we}$", loc="bot"))
    d.add(elm.Line().up(0.5))
    d.add(elm.Diode().right().label("D"))
    d.add(elm.Dot())
    d.push()
    d.add(elm.Capacitor().down().toy(s.start).label("C", loc="bot"))
    d.add(elm.Dot())
    d.pop()
    d.add(elm.Line().right(2))
    d.add(elm.Resistor().down().toy(s.start).label("$R_0$", loc="bot"))
    d.add(elm.Line().left().tox(s.start))


def bridge(d):
    L = (0, 0); T = (2, 2); R = (4, 0); B = (2, -2)
    d.add(elm.Diode().at(L).to(T))
    d.add(elm.Diode().at(R).to(T))
    d.add(elm.Diode().at(B).to(L))
    d.add(elm.Diode().at(B).to(R))
    for p in (L, T, R, B):
        d.add(elm.Dot().at(p))
    # AC source on the left
    d.add(elm.Line().at(L).left(1.5))
    s = d.add(elm.SourceSin().down(3).label("$u_{we}$", loc="top"))
    d.add(elm.Line().down(1))
    d.add(elm.Line().right().tox(5))
    d.add(elm.Line().up().toy(0))
    d.add(elm.Line().left().tox(4))
    # DC output
    d.add(elm.Line().at(T).up(0.5))
    d.add(elm.Line().right().tox(7))
    d.add(elm.Dot())
    d.push()
    d.add(elm.Capacitor().down().toy(-3).label("C", loc="bot"))
    d.add(elm.Dot())
    d.pop()
    d.add(elm.Line().right(2))
    d.add(elm.Resistor().down().toy(-3).label("$R_0$", loc="bot"))
    d.add(elm.Line().left().tox(7))
    d.add(elm.Line().left().tox(2))
    d.add(elm.Line().up().toy(-2))
    d.add(elm.Label().at((9.4, 2.5)).label("+"))
    d.add(elm.Label().at((9.4, -3)).label("−"))


def r2_4():
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw={"width_ratios": [1, 1.25]})
    schem_panel(axs[0], half, "(a) jednopołówkowy")
    axs[0].text(5.4, 3.2, "+", fontsize=12); axs[0].text(5.4, -0.2, "−", fontsize=12); axs[0].text(6.2, 1.5, "$u_{wy}$", fontsize=12)
    schem_panel(axs[1], bridge, "(b) mostek Graetza")
    save(fig, "r2_4")


def rect_sim(full, tau):
    t = np.linspace(0, 3, 6000)
    vin = np.sin(2 * np.pi * t)
    src = np.abs(vin) if full else np.clip(vin, 0, None)
    v = np.zeros_like(t); dt = t[1] - t[0]
    for i in range(1, len(t)):
        dec = v[i - 1] * np.exp(-dt / tau)
        v[i] = max(dec, src[i])
    return t, vin, src, v


def r2_5():
    fig, axs = plt.subplots(2, 1, figsize=(8, 4.6), sharex=True)
    for ax, full, ttl in ((axs[0], False, "jednopołówkowy"), (axs[1], True, "dwupołówkowy (mostek)")):
        t, vin, src, v = rect_sim(full, 2.5)
        ax.plot(t, vin, "--", color=GRY, lw=1, label="$u_{we}$")
        ax.plot(t, src, ":", color=GRY, lw=1, label="bez kondensatora")
        ax.plot(t, v, color=ACC, lw=2, label="$u_{wy}$ z kondensatorem")
        ax.axhline(0, color="k", lw=0.8)
        ax.set_yticks([-1, 0, 1]); ax.set_yticklabels(["$-U_m$", "0", "$U_m$"])
        ax.set_title(ttl, loc="left", fontsize=10, fontweight="bold")
        ax.set_ylim(-1.15, 1.25)
    axs[0].legend(loc="lower right", fontsize=8, ncol=3, frameon=False)
    t, vin, src, v = rect_sim(False, 2.5)
    i = np.argmin(np.abs(t - 2.0)); j = i + np.argmin(np.diff(v[i:i + 600]) <= 0) if False else None
    k0 = np.searchsorted(t, 2.0); k1 = np.searchsorted(t, 2.3)
    km = k0 + np.argmin(v[k0:k1]); tm = t[km]; vm = v[km]
    axs[0].annotate("", xy=(tm, vm), xytext=(tm, 1.0), arrowprops=dict(arrowstyle="<->", color=RED, shrinkA=0, shrinkB=0))
    axs[0].plot([tm - 0.15, tm + 0.05], [1, 1], color=RED, lw=0.8)
    axs[0].text(tm + 0.05, 1.13, "ΔU (tętnienia)", color=RED, fontsize=9, va="center")
    axs[1].set_xlabel("t / T")
    save(fig, "r2_5")


def stab(d):
    d.add(elm.Dot(open=True).label("+", loc="left"))
    d.add(elm.Resistor().right().label("R"))
    d.add(elm.CurrentLabel(top=False, length=1.0).at(d.elements[-1]).label("$I$", color=ACC).color(ACC))
    d.add(elm.Dot())
    d.push()
    z = d.add(elm.Zener().down(3).reverse().label("$D_Z$", loc="bot"))
    d.add(elm.Dot())
    d.pop()
    d.add(elm.Line().right(2.5))
    d.add(elm.Dot())
    d.push()
    d.add(elm.Resistor().down(3).label("$R_L$", loc="bot"))
    d.add(elm.Dot())
    d.pop()
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot(open=True).label("+", loc="right"))
    d.add(elm.Line().at((0, -3)).right(7))
    d.add(elm.Dot(open=True).label("−", loc="right"))
    d.add(elm.Dot(open=True).at((0, -3)).label("−", loc="left"))
    d.add(elm.Label().at((-0.9, -1.5)).label("$U_{WE}$"))
    d.add(elm.Label().at((8.3, -1.5)).label("$U_{WY}\\approx U_Z$"))


def r2_7():
    fig, ax = plt.subplots(figsize=(6.5, 3))
    schem_panel(ax, stab)
    save(fig, "r2_7")


if __name__ == "__main__":
    r2_1(); r2_2(); r2_3(); r2_4(); r2_5(); r2_6(); r2_7()
