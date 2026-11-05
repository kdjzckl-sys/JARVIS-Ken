"""9-slide deck (5-year DCF): every valuation number must come from the recalculated workbook (facts.json + Pitch DCF tab).
Also lists any $ figure on the Valuation and Appendix slides that is not traced to the model."""
import sys, json, re
import openpyxl
from pptx import Presentation

sys.stdout.reconfigure(encoding="utf-8")
DECK, FACTS, XLSX = sys.argv[1:4]
fx = json.load(open(FACTS)); pv = fx["pitch"]; V = {int(k): v for k, v in pv["val"].items()}; RW = pv["rows"]; S = fx["summary"]; PX = fx["pnow"]
alt = {k.split(" (")[0].split(",")[0]: v for k, v in pv["alt"].items()}
w = openpyxl.load_workbook(XLSX, data_only=True); I, D = w["Inputs"], w["DCF"]
mm = lambda v: f"({abs(v):,.0f})" if v < 0 else f"{v:,.0f}"
d0, d2 = (lambda v: f"${v:,.0f}"), (lambda v: f"${v:,.2f}")
sp, p1, p2, x1 = (lambda v: f"{v:+.1%}"), (lambda v: f"{v:.1%}"), (lambda v: f"{v:.2%}"), (lambda v: f"{v:.1f}x")
val, tgt, up, tup = V[37], V[41], V[39], V[42]
evx, pe, fcfy = S["EV / FY26E EBITDA (model)"], S["P/E on FY26 EPS guidance midpoint"], S["FCF yield on FY26 guidance midpoint"]
fy = [mm(RW[f"{c}{r}"]) for r in (6, 8, 16, 20) for c in "DEFGHI" if f"{c}{r}" in RW] + [p1(RW[f"{c}{r}"]) for r in (7, 10) for c in "DEFGHI" if f"{c}{r}" in RW] \
     + [f"{RW[c + '19']:.3f}" for c in "EFGHI"]
G = pv["grid"]
expect = {
    "Northrop Grumman Corporation (NYSE: NOC)": [V[44], d2(PX), d0(tgt), sp(tup), f"${S['Market capitalisation ($mm)'] / 1000:,.1f}B", f"${S['Backlog, Q3 2026 ($bn)']:,.1f}B"],
    "Executive Summary": [f"{d0(tgt)} ({sp(tup)})", f"{d0(val)} ({sp(up)})", d2(PX), sp(V[43]), p2(V[24]), f"{x1(V[28])} EBITDA", x1(evx),
                          f"{abs(S['Price vs 52-week high']):.0%}"],
    "Our Thesis: Where We Differ From the Street": [f"{d0(val)} ({sp(up)})", x1(V[28]), x1(evx), x1(pe)],
    "What Has Changed Since Our First Review": [d0(alt["Rates as of 1 Oct 2026"][1]), f"~${val - alt['Rates as of 1 Oct 2026'][1]:.0f}", d0(val),
                                                f"{d0(tgt)} ({sp(tup)})", d2(PX)],
    "Valuation: 5-Year DCF": [mm(V[25]), mm(V[26]), mm(V[30]), mm(V[31]), mm(V[33] + V[34]), mm(V[35]), f"{V[36]:.1f}", d2(val), sp(up), d2(PX),
                              f"{d0(tgt)} ({sp(tup)})", f"{d0(val)} ({sp(up)})", sp(V[43]), p2(V[24]), f"{x1(V[28])} EBITDA", p2(V[27]), x1(evx), x1(pe),
                              p1(fcfy), d0(V[45]), p2(V[23]), d2(V[40]), p2(alt["Beta 1.00"][0]), d0(alt["Beta 1.00"][1])],
    "Appendix: Valuation Detail": fy + [p2(I["D24"].value), p2(I["D25"].value), p2(V[23]), p2(D["D38"].value), p2(V[24]), p2(I["D27"].value),
                                        f"{D['D41'].value:.0%} equity / {D['D42'].value:.0%} debt"] + [p2(x) for x in G["g"]] + [p2(x) for x in G["wacc"]]
                                       + [d0(v) for r in G["v"] for v in r] + [mm(RW["E17"]), mm(RW["E16"]), x1(V[28]), p2(V[27])],
}
title_of = lambda s: next((sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
text = lambda s: " ".join([sh.text_frame.text for sh in s.shapes if sh.has_text_frame] +
                          [c.text for sh in s.shapes if sh.has_table for r in sh.table.rows for c in r.cells]).replace("\n", " ")
prs = Presentation(DECK)
seen, n, miss = set(), 0, []
for s in prs.slides:
    t, tx = title_of(s), text(s)
    seen.add(t)
    for e in expect.get(t, []):
        n += 1
        if e not in tx:
            miss.append(f"{t}: {e}")
    if t in ("Valuation: 5-Year DCF", "Appendix: Valuation Detail"):
        traced = set(expect[t])
        loose = [m for m in re.findall(r"\$\d[\d,]*(?:\.\d+)?", tx) if m not in traced and not any(m in e for e in traced)]
        print(f"{t}: $ figures not traced to the model: {sorted(set(loose)) or 'none'}")
assert set(expect) <= seen, set(expect) - seen
print(f"checked {n} workbook values against the deck; missing: {len(miss)}")
for x in miss:
    print("  MISSING", x)
