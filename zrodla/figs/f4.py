from common import *
import numpy as np


def rlc(d):
    s = d.add(elm.SourceSin().up().label("$u_S$", loc="bot"))
    r = d.add(elm.Resistor().right().label("R"))
    d.add(elm.CurrentLabel(top=False, length=1).at(r).label("$I$", color=ACC).color(ACC))
    d.add(elm.Inductor2().right().label("L"))
    d.add(elm.Line().right(0.6))
    d.add(elm.Capacitor().down().toy(s.start).label("C", loc="bot"))
    d.add(elm.Line().left().tox(s.start))


def r4_1():
    fig = plt.figure(figsize=(11, 3.4))
    ax = fig.add_axes([0.0, 0.05, 0.45, 0.8])
    schem_panel(ax, rlc, "(a) szeregowy obwód RLC")
    ax2 = fig.add_axes([0.53, 0.14, 0.45, 0.72])
    w = np.linspace(0.05, 3, 600)
    for Q, ls in ((0.5, ":"), (1, "--"), (5, "-")):
        y = 1 / np.sqrt(1 + Q ** 2 * (w - 1 / w) ** 2)
        ax2.plot(w, y, ls, color=ACC, lw=1.8, label=("Q = " + str(Q).replace(".", ",")))
    ax2.axvline(1, color=GRY, lw=0.8)
    ax2.set_xlabel("$f / f_0$"); ax2.set_ylabel("$I / I_0$")
    ax2.set_xticks([0, 1, 2, 3]); ax2.set_xticklabels(["0", "$f_0$", "$2f_0$", "$3f_0$"])
    ax2.set_ylim(0, 1.08); ax2.set_xlim(0, 3)
    ax2.legend(frameon=False, fontsize=9)
    ax2.text(1.04, 1.02, "$I_0 = U_S/R$", fontsize=9)
    ax2.set_title("(b) prąd w funkcji częstotliwości", loc="left", fontsize=12, fontweight="bold")
    save(fig, "r4_1")


def lpf(d):
    d.add(elm.Dot(open=True))
    d.add(elm.Resistor().right().label("R"))
    d.add(elm.Dot())
    d.push()
    d.add(elm.Capacitor().down(2.5).label("C", loc="bot"))
    d.add(elm.Dot())
    d.pop()
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot(open=True))
    d.add(elm.Line().at((0, -2.5)).right(4.5))
    d.add(elm.Dot(open=True))
    d.add(elm.Dot(open=True).at((0, -2.5)))


def hpf(d):
    d.add(elm.Dot(open=True))
    d.add(elm.Capacitor().right().label("C"))
    d.add(elm.Dot())
    d.push()
    d.add(elm.Resistor().down(2.5).label("R", loc="bot"))
    d.add(elm.Dot())
    d.pop()
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot(open=True))
    d.add(elm.Line().at((0, -2.5)).right(4.5))
    d.add(elm.Dot(open=True))
    d.add(elm.Dot(open=True).at((0, -2.5)))


def filt(name, build, low):
    fig = plt.figure(figsize=(11, 3.2))
    ax = fig.add_axes([0.03, 0.08, 0.36, 0.72])
    schem_panel(ax, build, "(a) schemat")
    ax.text(-0.55, -1.25, "$U_{WE}$", fontsize=12, ha="center", va="center")
    ax.text(5.05, -1.25, "$U_{WY}$", fontsize=12, ha="center", va="center")
    ax2 = fig.add_axes([0.5, 0.16, 0.48, 0.7])
    x = np.logspace(-2, 2, 400)
    y = 1 / np.sqrt(1 + x ** 2) if low else 1 / np.sqrt(1 + 1 / x ** 2)
    ax2.semilogx(x, y, color=ACC, lw=2)
    ax2.axhline(1 / np.sqrt(2), color=RED, lw=0.8, ls="--")
    ax2.axvline(1, color=RED, lw=0.8, ls="--")
    ax2.plot([1], [1 / np.sqrt(2)], "o", color=RED)
    ax2.text(1.15, 0.73, "$1/\\sqrt{2}\\approx 0{,}707$ (−3 dB)", color=RED, fontsize=9)
    ax2.set_xticks([0.01, 0.1, 1, 10, 100]); ax2.set_xticklabels(["$0{,}01f_0$", "$0{,}1f_0$", "$f_0$", "$10f_0$", "$100f_0$"])
    ax2.set_ylabel("$|U_{WY}/U_{WE}|$"); ax2.set_xlabel("f (skala logarytmiczna)")
    ax2.set_ylim(0, 1.08)
    ax2.text(0.012 if low else 6, 0.25, "pasmo\nprzepustowe" if low else "pasmo\nprzepustowe", fontsize=9, color="#444")
    ax2.text(8 if low else 0.012, 0.25, "pasmo\ntłumienia", fontsize=9, color="#444")
    ax2.set_title("(b) charakterystyka amplitudowa,  $f_0 = 1/(2\\pi RC)$", loc="left", fontsize=12, fontweight="bold")
    save(fig, name)


if __name__ == "__main__":
    r4_1(); filt("r4_2", lpf, True); filt("r4_3", hpf, False)
