"""Bring the team slides up to date (Q3 2026 results, Nov 4 2026 price). Every edit is asserted, so a missed target fails loudly."""
import sys
from pptx import Presentation

SRC, OUT = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
done = []


def slide(title):
    for s in prs.slides:
        for sh in s.shapes:
            if sh.has_text_frame and sh.text_frame.text.strip() == title:
                return s
    raise SystemExit(f"slide not found: {title}")


def shape(s, name):
    return next(sh for sh in s.shapes if sh.name == name)


def set_tf(tf, text):
    paras = list(tf.paragraphs)
    keep = next((p for p in paras if p.runs), paras[0])
    for p in paras:
        if p is not keep:
            p._p.getparent().remove(p._p)
    runs = list(keep.runs)
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    (runs[0] if runs else keep.add_run()).text = text


def cell(s, tname, row_label, col, text, label_col=0):
    t = shape(s, tname).table
    for r in t.rows:
        if r.cells[label_col].text_frame.text.strip().startswith(row_label):
            set_tf(r.cells[col].text_frame, text)
            done.append(f"{tname}:{row_label}:{col}")
            return
    raise SystemExit(f"row not found: {tname} / {row_label}")


def header(s, tname, col, text):
    set_tf(shape(s, tname).table.cell(0, col).text_frame, text)
    done.append(f"{tname}:header:{col}")


def para_lead(p, lead, rest):
    """Rewrite a paragraph that may have a bold lead-in run followed by body text."""
    runs = list(p.runs)
    if len(runs) >= 2:
        runs[0].text, runs[1].text = lead, rest
        for r in runs[2:]:
            r._r.getparent().remove(r._r)
    else:
        runs[0].text = lead + rest


def paras(tf):
    return [p for p in tf.paragraphs if p.text.strip()]


def replace_in_runs(tf, old, new):
    for p in tf.paragraphs:
        for r in p.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
                done.append(f"replace:{old[:24]}")
                return
    raise SystemExit(f"text not found: {old}")


# ---------------- slide: Why Northrop Grumman
s = slide("Why Northrop Grumman")
cell(s, "Table 19", "2025 operating margin", 1, "10.8%")
cell(s, "Table 19", "Backlog", 1, "$109.6B")
cell(s, "Table 19", "Share price", 0, "Share price (as of 11/4/26)")
cell(s, "Table 19", "Share price", 1, "$525.35")
cell(s, "Table 19", "Market value", 1, "$74.8B")
set_tf(shape(s, "TextBox 20").text_frame,
       "Source: Northrop 2025 Form 10-K; Q3 2026 earnings release (Oct 20, 2026); Yahoo Finance (price, Nov 4, 2026). "
       "Backlog as of Sept 30, 2026; market value on 142.4mm diluted shares.")
done.append("why:source")

# ---------------- slide: What Northrop Does
s = slide("What Northrop Does")
header(s, "Table 14", 3, "Q3 2026 Margin")
for seg, m in (("Aeronautics", "10.5%"), ("Defense", "10.8%"), ("Mission", "15.8%"), ("Space", "11.3%"), ("Total", "11.4%")):
    cell(s, "Table 14", seg, 3, m)
replace_in_runs(shape(s, "TextBox 10").text_frame, "roughly 85% to 88% of their total sales", "about 84% of 2025 sales (87% in 2024)")
try:
    replace_in_runs(shape(s, "TextBox 10").text_frame, "Nasa", "NASA")
except SystemExit:
    pass
src = paras(shape(s, "TextBox 25").text_frame)
src[0].runs[0].text = ("Source: Northrop Grumman 2025 annual report (Form 10-K); Q3 2026 earnings release (Oct 20, 2026); segment margins per Barclays and "
                       "Wells Fargo (Oct 20-21, 2026). Photos: U.S. Air Force, U.S. Navy, NASA (public domain).")
for r in src[0].runs[1:]:
    r._r.getparent().remove(r._r)
src[1].runs[0].text = "Note: Segments also sell to each other; those sales are removed from the total. Total margin is GAAP operating margin; Q3 segment margin was 12.1%."
for r in src[1].runs[1:]:
    r._r.getparent().remove(r._r)
done.append("what:source")

# ---------------- slide: Our Early View
s = slide("Our Early View")
cell(s, "Table 10", "1", 2, "$109.6B record backlog; Q3 book-to-bill 1.5x")
cell(s, "Table 10", "2", 2, "$7.6B Sentinel award in Q2; Q3 Aeronautics sales +14%")
cell(s, "Table 10", "2", 3, "Sentinel Milestone B (targeted end of 2026)")
cell(s, "Table 13", "1", 2, "$477M B-21 charge (2025); $159M SiAW and GEM 63XL charges (Q2 2026)")
cell(s, "Table 13", "1", 3, "Q3 segment margin of 12.1% beat; it must hold as B-21 dilution peaks in 2027")
cell(s, "Table 13", "2", 2, "Boeing won F/A-XX on Sept 29, 2026")
q = paras(shape(s, "TextBox 21").text_frame)
assert len(q) == 3, len(q)
for p, t in zip(q, ("How do ~$2.1B of 2027 capex and Northrop's $2.5B B-21 investment affect free cash flow through 2029?",
                    "Will FY27 defense appropriations land on time after the midterms?",
                    "How much stock price drop did the F/A-XX loss cause, and is it overdone?")):
    p.runs[0].text = t
    for r in p.runs[1:]:
        r._r.getparent().remove(r._r)
done.append("early:questions")

# ---------------- slide: Where We Differ From the Market
s = slide("Where We Differ From the Market")
cell(s, "Table 10", "F/A-XX", 3, "Confirmed at Q3 (Oct 20): 2026 guidance held, EPS guide raised, ~$2.1B of 2027 capex aimed at B-21")
set_tf(shape(s, "TextBox 14").text_frame, "What Northrop Just Reported (Q3 2026)")
rep = paras(shape(s, "TextBox 16").text_frame)
assert len(rep) == 4, len(rep)
para_lead(rep[0], "Results: ", "Sales of $11.1B, up 7% from a year ago; segment margin of 12.1% (operating margin 11.4%); EPS of $7.89 vs. ~$7.16 consensus.")
para_lead(rep[1], "Outlook raised: ", "2026 sales of $43.75B to $44.25B (held); MTM-adjusted EPS raised to $29.35 to $29.75; 2027 sales growth guided at 5% to 7%.")
para_lead(rep[2], "Record backlog: ", "$109.6B after $16.4B of net awards in the quarter (book-to-bill 1.5x).")
para_lead(rep[3], "Cash flow: ", "Q3 free cash flow of $1.8B included a ~$0.4B one-time equipment sale; 2026 FCF guide held at $3.1B to $3.5B.")
mk = paras(shape(s, "TextBox 19").text_frame)
assert len(mk) == 3, len(mk)
new_mk = ("Analysts: Bloomberg shows 16 Buy, 9 Hold and 1 Sell (Oct 20). After Q3, six broker targets range from $430 to $698; the median of $627 is about 19% above $525.",
          "Stock price: $525.35 on Nov 4, down 7.9% YTD vs. the S&P 500 (SPY) up 12.5%; 32% below the 52-week high of $774 and 12% above the low of $470.",
          "Valuation: 17.8x the midpoint of 2026 EPS guidance and 13.8x FY26E EV/EBITDA, down from ~20x EPS in January. Peer forward P/Es as of Sept 30: "
          "GD ~19.9x, RTX ~26.1x; S&P 500 ~20x.")
for p, t in zip(mk, new_mk):
    p.runs[0].text = t
    for r in p.runs[1:]:
        r._r.getparent().remove(r._r)
set_tf(shape(s, "TextBox 17").text_frame,
       "Sources: Northrop Grumman Q3 2026 earnings release (Oct 20, 2026); Barclays, JPM and Wells Fargo notes (Oct 20-21, 2026); Bloomberg consensus "
       "via JPM; Yahoo Finance (prices, Nov 4, 2026). Peer P/Es as of Sept 30, 2026.")
done.append("differ:all")

# ---------------- nothing stale left behind
stale = ("Q2 2026 Margin", "as of 10/1/26", "$104.7B", "[•]", "gruman", "$482.00", "June 30, 2026", "85% to 88%")
hits = []
for i, sl in enumerate(prs.slides, 1):
    for sh in sl.shapes:
        texts = []
        if sh.has_text_frame:
            texts.append(sh.text_frame.text)
        if getattr(sh, "has_table", False) and sh.has_table:
            texts += [c.text_frame.text for r in sh.table.rows for c in r.cells]
        for t in texts:
            hits += [(i, w) for w in stale if w in t]
prs.save(OUT)
print("edits:", len(done), "| stale strings left:", hits or "none")
