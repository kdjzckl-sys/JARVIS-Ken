"""Every valuation number in the deck must come from the recalculated workbook (facts.json is written from its cells)."""
import sys, json, re
from pptx import Presentation

DECK, FACTS = sys.argv[1], sys.argv[2]
fx = json.load(open(FACTS))
S, VT, P = fx["summary"], fx["valtable"], fx["pnow"]
sc, wt, ptb, rt, sens = fx["scen"], fx["weighted"], fx["pt"], fx["rating"], fx["sens"]
d0 = lambda v: f"${v:,.0f}"
pc = lambda v: f"{v:+.1%}"
up = lambda v: v / P - 1
B = ("0.75", "0.85", "1.0")

expect = {
    "COVER": [S["Rating (rule: BUY if intrinsic value >= 10% above price)"], f"${P:,.2f}", d0(S["12-month price target"]),
              pc(up(S["12-month price target"])), f"${S['Market capitalisation ($mm)'] / 1000:,.1f}B", f"${S['Backlog, Q3 2026 ($bn)']:,.1f}B"],
    "Executive Summary": [f"{d0(S['12-month price target'])} ({pc(up(S['12-month price target']))})",
                          f"{d0(S['Intrinsic value today (probability-weighted, beta 0.75)'])} ({pc(up(S['Intrinsic value today (probability-weighted, beta 0.75)']))})",
                          pc(S["Expected 12-month total return (incl. dividends)"]),
                          f"{d0(S['Bear-case value (beta 0.75)'])} ({pc(up(S['Bear-case value (beta 0.75)']))})",
                          f"{S['Reward / risk (target upside / bear downside)']:.1f}x", d0(S["Broker price targets: median (6 brokers)"]),
                          f"{abs(S['Price vs 52-week high']):.0%}", f"{S['EV / FY26E EBITDA (model)']:.1f}x",
                          f"{min(sc[n]['0.75']['xm'] for n in sc):.1f}x", f"{max(sc[n]['0.75']['xm'] for n in sc):.1f}x",
                          f"{fx['ke']['0.75']:.1%}"],
    "Valuation Summary": [d0(x) for row in VT.values() for x in (row[0], row[2])] +
                         [f"{d0(S['12-month price target'])} ({pc(up(S['12-month price target']))})",
                          f"{fx['wacc']['0.75']:.1%} / 2.5%", f"{S['EV / FY26E EBITDA (model)']:.1f}x", f"{S['P/E on FY26 EPS guidance midpoint']:.1f}x",
                          f"{S['FCF yield on FY26 guidance midpoint']:.1%}", d0(wt["0.85"]), d0(wt["1.0"])],
    "Appendix: Valuation Detail": [d0(sc[n][b]["vps"]) for n in sc for b in B] + [d0(wt[b]) for b in B] + [pc(up(wt[b])) for b in B] +
                                  [d0(ptb[b]) for b in B] + [rt[b] for b in B] + [f"{fx['ke']['0.75']:.2%}", f"{fx['wacc']['0.75']:.2%}"] +
                                  [d0(v) for k, v in sens.items() if not k.startswith("Base") and not k.startswith("Rates")] +
                                  [pc(up(v)) for k, v in sens.items() if not k.startswith("Base") and not k.startswith("Rates")],
    "What Changed Since Our First Review": [d0(sens["Rates as of Oct 1, 2026 (first review)"]), f"${P:,.2f}",
                                            d0(S["Intrinsic value today (probability-weighted, beta 0.75)"]),
                                            f"{d0(S['12-month price target'])} ({pc(up(S['12-month price target']))})"],
    "Where We Differ From the Market": [f"{S['P/E on FY26 EPS guidance midpoint']:.1f}x", f"{S['EV / FY26E EBITDA (model)']:.1f}x",
                                        d0(S["Broker price targets: median (6 brokers)"])],
    "Why Northrop Grumman": [f"${P:,.2f}", f"${S['Market capitalisation ($mm)'] / 1000:,.1f}B"],
}

prs = Presentation(DECK)
text = {}
for s in prs.slides:
    parts = []
    for sh in s.shapes:
        if sh.has_text_frame:
            parts.append(sh.text_frame.text)
        if getattr(sh, "has_table", False) and sh.has_table:
            parts += [c.text_frame.text for r in sh.table.rows for c in r.cells]
    t = "\n".join(parts).replace("‑", "-")
    title = next((x.strip() for x in parts if x.strip()), "")
    text["COVER" if title.startswith("Northrop Grumman Corporation") else title] = t

missing, checked = [], 0
for slide, vals in expect.items():
    for v in vals:
        checked += 1
        if v not in text.get(slide, ""):
            missing.append((slide, v))
print(f"checked {checked} workbook values against the deck; missing: {len(missing)}")
for m in missing:
    print("  MISSING", m)

# any dollar figure on the two valuation slides that the workbook does not produce?
allowed = {v for vals in expect.values() for v in vals}
for slide in ("Valuation Summary", "Appendix: Valuation Detail"):
    found = set(re.findall(r"\$\d[\d,]*(?:\.\d+)?", text[slide]))
    extra = sorted(f for f in found if not any(f in a for a in allowed) and f not in ("$400", "$500", "$600", "$700", "$800", "$525.35"))
    print(f"{slide}: dollar figures not traced to the workbook: {extra or 'none'}")
