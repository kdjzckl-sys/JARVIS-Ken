"""How much did the Oct 1 -> Nov 3 move in rates change the probability-weighted value (beta 0.75)? Same engine as the verified workbook."""
import sys, json
from datetime import date

SCR = sys.argv[1]
lay = json.load(open(SCR + "/out/pitch_layout.json"))
erp, tm, px0, sh, debt, cash, tg = .0441, .21, 550.30, 142.4, 15197, 3744, .025
stub = (date(2026, 12, 31) - date(2026, 11, 3)).days / 365


def dcf(sc, rf, kd, b=.75):
    E = px0 * sh; we = E / (E + debt)
    w = we * (rf + b * erp) + (1 - we) * kd * (1 - tm)
    rev, pv = 41954, 0
    for i in range(11):
        r = rev * (1 + sc["g"][i]); ebit = r * sc["m"][i]
        u = ebit * (1 - sc["t"][i]) + r * lay["DA"][i] - r * sc["cx"][i] - r * .0028 - (r - rev) * .05
        pv += u * (stub if i == 0 else 1) / (1 + w) ** (stub / 2 if i == 0 else stub + i - .5)
        rev = r
    tv = u * (1 + tg) / (w - tg)
    return (pv + tv / (1 + w) ** (stub + 10) - debt + cash) / sh


def weighted(rf, kd):
    S = lay["scen"]
    return .25 * dcf(S["Bear"], rf, kd) + .5 * dcf(S["Base"], rf, kd) + .25 * dcf(S["Buy case"], rf, kd)


now, then = weighted(.0495, .0605), weighted(.0524, .0619)
print(f"weighted value at Nov 3 rates: ${now:.2f}; at Oct 1 rates (10y 5.24%, BBB 6.19%): ${then:.2f}; difference ${now - then:+.2f}")
