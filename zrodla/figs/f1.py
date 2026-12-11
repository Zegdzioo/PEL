from common import *


def kirchhoff(d, e1=True, e2=True, currents=True):
    # left source
    if e1:
        s1 = d.add(elm.SourceV().up().label("$E_1$", loc="bot"))
    else:
        s1 = d.add(elm.Line().up().label("zwarcie", loc="bot", color=GRY))
    d.add(elm.Line().up(0.5))
    r1 = d.add(elm.Resistor().right().label("$R_1$"))
    if currents:
        d.add(elm.CurrentLabel(top=False, length=1.2).at(r1).label("$I_1$", color=ACC).color(ACC))
    A = d.add(elm.Dot().label("A", loc="top"))
    d.push()
    r2 = d.add(elm.Resistor().down(3.5).label("$R_2$", loc="top"))
    if currents:
        d.add(elm.CurrentLabel(top=True, length=1.2).at(r2).label("$I_2$", color=ACC).color(ACC))
    B = d.add(elm.Dot().label("B", loc="bot"))
    d.pop()
    r3 = d.add(elm.Resistor().right().label("$R_3$"))
    d.add(elm.Line().down(0.5))
    if e2:
        s2 = d.add(elm.SourceV().down().reverse().label("$E_2$", loc="top"))
    else:
        s2 = d.add(elm.Line().down().label("zwarcie", loc="top", color=GRY))
    d.add(elm.Line().left().tox(B.center))
    d.add(elm.Line().left().tox(s1.start))
    if currents:
        d.add(elm.CurrentLabel(top=False, length=1.2, reverse=True).at(r3).label("$I_3$", color=ACC).color(ACC))
    return d


def r1_1():
    fig, ax = plt.subplots(figsize=(6, 3.6))
    schem_panel(ax, lambda d: kirchhoff(d))
    # loop arrows
    save(fig, "r1_1")


def r1_2():
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    schem_panel(axs[0], lambda d: kirchhoff(d, e2=False, currents=False), "(a) tylko E₁")
    schem_panel(axs[1], lambda d: kirchhoff(d, e1=False, currents=False), "(b) tylko E₂")
    save(fig, "r1_2")


def series(d, el, names):
    d.add(elm.Dot(open=True).label("$U$  +", loc="left"))
    for i, n in enumerate(names):
        if n == "…":
            d.add(elm.Line().right(1.5).linestyle(":"))
        else:
            d.add(el().right().label(n))
    d.add(elm.Line().down(1.5))
    d.add(elm.Line().left().tox(0))
    d.add(elm.Dot(open=True).label("−", loc="left"))


def parallel(d, el, names):
    d.add(elm.Dot(open=True).label("$U$  +", loc="left"))
    d.add(elm.Line().right(1))
    top = []
    for i, n in enumerate(names):
        dot = d.add(elm.Dot())
        d.push()
        d.add(el().down(2.5).label(n, loc="bot"))
        d.add(elm.Dot())
        d.pop()
        if i < len(names) - 1:
            d.add(elm.Line().right(2))
    d.add(elm.Line().at((1, -2.5)).right(2 * (len(names) - 1)))
    d.add(elm.Line().at((1, -2.5)).left(1))
    d.add(elm.Dot(open=True).label("−", loc="left"))


def r1_3():
    fig, axs = plt.subplots(1, 2, figsize=(10, 2.8), gridspec_kw={"width_ratios": [1.3, 1]})
    schem_panel(axs[0], lambda d: series(d, elm.Resistor, ["$R_1$", "$R_2$", "…", "$R_n$"]), "(a) szeregowo")
    schem_panel(axs[1], lambda d: parallel(d, elm.Resistor, ["$R_1$", "$R_2$", "$R_n$"]), "(b) równolegle")
    save(fig, "r1_3")


def r1_4():
    fig, axs = plt.subplots(1, 2, figsize=(10, 2.8), gridspec_kw={"width_ratios": [1.3, 1]})
    schem_panel(axs[0], lambda d: series(d, elm.Capacitor, ["$C_1$", "$C_2$", "…", "$C_n$"]), "(a) szeregowo")
    schem_panel(axs[1], lambda d: parallel(d, elm.Capacitor, ["$C_1$", "$C_2$", "$C_n$"]), "(b) równolegle")
    save(fig, "r1_4")


if __name__ == "__main__":
    r1_1(); r1_2(); r1_3(); r1_4()
