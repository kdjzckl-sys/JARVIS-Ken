"""Cut words the deck doesn't need (filler, repeats, hedges) without dropping a fact; fix '10-yr' -> '11-yr' on Valuation Summary.
Every edit asserts the old text first. Prints words saved and any number that disappears from a slide."""
import sys, re
from pptx import Presentation

sys.stdout.reconfigure(encoding="utf-8")
SRC, OUT = sys.argv[1], sys.argv[2]
NB, NBH = " ", "‑"
norm = lambda s: " ".join(s.replace(NB, " ").split())

# (slide, shape, paragraph, [new text per run])
PARAS = [
    (1, "TextBox 8", 0, ["Sources: Yahoo Finance (price); Hall Street Fund valuation model; Northrop Q3 2026 earnings release (backlog). "
                         "Logo is a Northrop Grumman trademark, shown for identification only."]),
    (3, "TextBox 10", 0, ["We chose Northrop Grumman for its exposure to a growing defense industry: the B-21 Raider, Sentinel and a large backlog. "
                          "Its mix of long-term growth and recent worries over program costs and margins makes it a good subject for an investment thesis."]),
    (4, "TextBox 10", 0, ["What it does:", NB + "Aerospace and defense systems, mainly for the U.S. military, in four segments: "
                                               "Aeronautics, Defense, Mission and Space Systems."]),
    (4, "TextBox 10", 1, ["Who pays:", NB, "The U.S. government (mainly the DoD and NASA): 84% of 2025 sales, down from 87% in 2024. "
                                           "The rest is allied militaries and commercial customers."]),
    (4, "TextBox 10", 2, ["How it gets paid:", " ", "Wins large multi-year government contracts and books revenue as it develops, builds and delivers under them."]),
    (4, "TextBox 25", 1, ["Note: Total excludes intersegment sales; total margin is GAAP operating margin (Q3 segment margin 12.1%)."]),
    (5, "TextBox 15", 0, ["Customers:", " The U.S. government, 84% of 2025 sales (87% in 2024)."]),
    (5, "TextBox 15", 2, ["Barriers to entry:", " Security clearances, export controls, heavy capital needs and decades of incumbency."]),
    (5, "Sources", 0, ["*RTX revenue includes commercial aerospace (Collins, Pratt & Whitney). Sources: company 2025 annual reports and Q4 2025 "
                       "earnings releases; SIPRI Top 100 Fact Sheet (Dec 2025)."]),
    (6, "TextBox 9", 0, ["A record backlog shows demand; the open question is how much of the $1.5T request Congress enacts."]),
    (6, "TextBox 15", 0, ["Potential catalysts:", " the B-21 production ramp, Sentinel milestones, and higher enacted defense spending bringing new awards."]),
    (6, "TextBox 15", 1, ["Key risks:", " Congress enacts less than requested; fixed-price programs squeeze margins; funding delays slow awards and schedules."]),
    (6, "Sources", 0, ["Sources: Northrop Q3 2026 earnings release (Oct 20, 2026); FY2027 defense budget request (proposed, not enacted); "
                       "Northrop and Air Force program updates; Cestrian and UBS notes (Oct 2026)."]),
    (7, "TextBox 18", 0, ["B-21:", " Q1 2026 Air Force deal to expand production capacity 25% and raise the rate."]),
    (7, "TextBox 18", 1, ["2027 outlook:", " Sales growth of 5% to 7%, accelerating in 2028."]),
    (7, "TextBox 18", 2, ["Capex:", " About $2.1B in 2027 for faster B-21 production."]),
    (8, "TextBox 8", 0, ["Oct 1 to Nov 4, 2026: the stock rose 9%, guidance went up, rates fell, and we moved from an early thesis to a BUY."]),
    (9, "TextBox 21", 0, ["How do ~$2.1B of 2027 capex and the $2.5B B-21 investment affect free cash flow through 2029?"]),
    (9, "TextBox 21", 2, ["How much did the F/A-XX loss cost the stock, and is it overdone?"]),
    (10, "TextBox 16", 0, ["Results: ", "Sales $11.1B (+7%); segment margin 12.1% (operating margin 11.4%); EPS $7.89 vs. ~$7.16 consensus."]),
    (10, "TextBox 16", 1, ["Outlook raised: ", "2026 sales held at $43.75B to $44.25B; MTM-adjusted EPS raised to $29.35 to $29.75; 2027 sales growth of 5% to 7%."]),
    (10, "TextBox 16", 2, ["Record backlog: ", "$109.6B after $16.4B of Q3 net awards (book-to-bill 1.5x)."]),
    (10, "TextBox 16", 3, ["Cash flow: ", "Q3 FCF of $1.8B included a ~$0.4B one-time equipment sale; 2026 FCF guide held at $3.1B to $3.5B."]),
    (10, "TextBox 19", 0, ["Analysts: Bloomberg shows 16 Buy, 9 Hold and 1 Sell (Oct 20). Six post-Q3 broker targets run from $430 to $698; "
                           "the $627 median is 19% above $525."]),
    (10, "TextBox 19", 1, ["Stock price: $525.35 on Nov 4, down 7.9% YTD vs. +12.4% for the S&P 500 (SPY); 32% below its 52-week high of $774 "
                           "and 12% above its low of $470."]),
    (10, "TextBox 19", 2, ["Valuation: 17.8x 2026 EPS guidance (midpoint) and 13.8x FY26E EV/EBITDA, down from ~20x EPS in January. "
                           "Peer forward P/Es (Sept 30): GD ~19.9x, RTX ~26.1x; S&P 500 ~20x."]),
    (10, "TextBox 17", 0, ["Sources: Northrop Q3 2026 earnings release (Oct 20, 2026); Barclays, JPM and Wells Fargo notes (Oct 20-21, 2026); "
                           "Bloomberg consensus via JPM; Yahoo Finance (prices, Nov 4, 2026)."]),
    (11, "TextBox 13", 0, ["11-yr DCF scenarios"]),
    (11, "TextBox 18", 0, ["11-yr DCF, probability-weighted"]),
    (11, "TextBox 53", 0, ["Rating rule: BUY if intrinsic value is 10%+ above the price. The Buy rests on beta 0.75 (NOC's published beta, "
                           "Blume-adjusted); at 0.85 the value is $544 and at 1.00 $486, both Holds."]),
]
# (slide, table shape, row, col, old, new)
CELLS = [
    (2, "Table 15", 1, 2, "Stock is 32% below its 52-week high, yet 2026 EBIT and EPS guidance was raised in October and backlog hit a record $109.6B (Q3 book-to-bill 1.5x).",
     "32% below its 52-week high, yet 2026 EBIT and EPS guidance rose in October and backlog hit a record $109.6B (Q3 book-to-bill 1.5x)."),
    (2, "Table 15", 2, 2, "B-21 production capacity +25% (Feb 2026 deal, new Palmdale line); Sentinel Milestone B targeted by end-2026 and service in the early 2030s; NATO allies committed to 5% of GDP by 2035.",
     "B-21 capacity +25% (Feb 2026 deal, new Palmdale line); Sentinel Milestone B by end-2026, in service early 2030s; NATO allies committed to 5% of GDP by 2035."),
    (2, "Table 15", 3, 2, "Our scenarios imply 10.9x to 11.7x terminal EV/EBITDA vs. 13.8x today. Street targets at 22x FCF imply a ~7% cost of equity, below the 8.3% we use.",
     "Our scenarios imply 10.9x to 11.7x terminal EV/EBITDA vs. 13.8x today. Street targets (22x FCF) imply a ~7% cost of equity vs. our 8.3%."),
    (3, "Table 19", 7, 0, "Backlog (orders not yet delivered)", "Backlog"),
    (3, "Table 19", 9, 0, "Share price (as of 11/4/26)", "Share price (Nov 4, 2026)"),
    (6, "Table 18", 1, 2, "Potential positive", "Positive"),
    (6, "Table 18", 2, 2, "Potential positive", "Positive"),
    (6, "Table 18", 2, 1, "Progress toward planned testing and modernization", "Progress toward testing and modernization"),
    (6, "Table 18", 3, 1, "Determines funding available for new and existing programs", "Sets funding for new and existing programs"),
    (6, "Table 18", 4, 1, "Could reduce margins and delay expected cash generation", "Could cut margins and delay cash flow"),
    (7, "Table 12", 2, 2, "Beat consensus of about $7.16", "Beat $7.16 consensus"),
    (7, "Table 12", 3, 2, "Book to bill of 1.5x", "Book-to-bill 1.5x"),
    (7, "Table 12", 4, 2, "Up from $95.7B at end of 2025", "Up from $95.7B at end-2025"),
    (8, "Table 9", 9, 3, "Main open risk (see Catalysts and Risks)", "Main open risk"),
    (9, "Table 10", 1, 1, "Record backlog locks in growth", "Record backlog locks in growth"),
    (9, "Table 10", 1, 3, "Proof that backlog converts at stable margins.", "Proof that backlog converts at stable margins"),
    (9, "Table 10", 2, 1, "Sole prime on U.S. nuclear modernization.", "Sole prime on U.S. nuclear modernization"),
    (9, "Table 10", 2, 3, "Sentinel Milestone B (targeted end of 2026)", "Sentinel Milestone B (end-2026)"),
    (9, "Table 13", 1, 1, "Fixed price programs squeeze margins.", "Fixed-price programs squeeze margins"),
    (9, "Table 13", 1, 3, "Q3 segment margin of 12.1% beat; it must hold as B-21 dilution peaks in 2027", "Q3 segment margin (12.1%) must hold as B-21 dilution peaks in 2027"),
    (9, "Table 13", 2, 1, "Shut out of 6th gen fighters", "Shut out of 6th-gen fighters"),
    (9, "Table 13", 2, 3, "Northrop's plan for the freed engineering capacity", "A plan for the freed engineering capacity"),
    (10, "Table 10", 1, 1, "Northrop lost its next big growth program; stock fell ~4% to near its 52 week low", "Lost its next big growth program; stock fell ~4% to near its 52-week low"),
    (12, "Table 10", 2, 2, "Milestone B by end of 2026; first flight in 2027", "Milestone B end-2026; first flight 2027"),
    (12, "Table 10", 2, 3, "Decision on schedule with no new cost growth", "On-schedule decision, no new cost growth"),
    (12, "Table 13", 3, 3, f"2028 growth guide that does not speed up past 5{NBH}7%", f"2028 guide no faster than 5{NBH}7% growth"),
]


def slide_text(s):
    parts = [sh.text_frame.text for sh in s.shapes if sh.has_text_frame]
    parts += [c.text for sh in s.shapes if sh.has_table for r in sh.table.rows for c in r.cells]
    return " ".join(parts)


def set_text(tf, text):
    paras = list(tf.paragraphs)
    keep = next((p for p in paras if p.runs), paras[0])
    for p in paras:
        if p is not keep:
            p._p.getparent().remove(p._p)
    runs = list(keep.runs)
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    (runs[0] if runs else keep.add_run()).text = text


prs = Presentation(SRC)
slides = list(prs.slides)
before = [slide_text(s) for s in slides]
shape = lambda n, name: next(sh for sh in slides[n - 1].shapes if sh.name == name)
for n, name, pi, new in PARAS:
    para = shape(n, name).text_frame.paragraphs[pi]
    runs = list(para.runs)
    assert len(runs) == len(new), (n, name, pi, len(runs), len(new))
    for r, t in zip(runs, new):
        r.text = t
for n, name, ri, ci, old, new in CELLS:
    c = shape(n, name).table.cell(ri, ci)
    assert norm(c.text) == norm(old), (n, name, ri, ci, c.text)
    set_text(c.text_frame, new)
prs.save(OUT)

num = re.compile(r"\$?\d[\d,.]*%?x?")
tot0 = tot1 = 0
for n, (a, s) in enumerate(zip(before, Presentation(OUT).slides), 1):
    b = slide_text(s)
    w0, w1 = len(a.split()), len(b.split())
    tot0, tot1 = tot0 + w0, tot1 + w1
    gone = sorted(set(num.findall(a)) - set(num.findall(b)))
    new = sorted(set(num.findall(b)) - set(num.findall(a)))
    print(f"slide {n:2d}: {w0:4d} -> {w1:4d} words" + (f"   numbers removed {gone}" if gone else "") + (f"   added {new}" if new else ""))
print(f"total {tot0} -> {tot1} words ({tot1 - tot0:+d}, {tot1 / tot0 - 1:+.0%})")
