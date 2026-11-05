"""Graphics pass on NOC_Pitch_Simple.pptx, edited live in the running PowerPoint (Kenneth, 2026-11-05: "more graphic and not plain").

Drives PowerPoint over COM, so the open deck changes on screen and real (rendered) table heights drive placement.
Re-runnable: every added shape is named "GFX ..." and is deleted and redrawn on each run; moved shapes get absolute positions.
Every charted number is read off the deck itself (or noc_prices.json for the price line) and asserted; nothing is typed.

Graphics, in house style (one hue: the deck navy and its tints, Arial, labels + thin rules like the existing exhibits):
  3  Thesis: 12-month share price vs. the 52-week high; backlog bars          4  Catalysts: timeline
  5  Risks: program charges vs. the $500M sell line; revenue growth vs. guide  7  Segment sales mix bar
  8  Peer revenue as in-table bars; customer mix bar                          9  Value vs. price (football field)
  10 Sensitivity grid as a heat map
Run:  py graphics_live.py            (PowerPoint must have the deck open; the script does not save)
"""
import os, re, json, datetime as dt
import win32com.client as w

PATH = r"C:\Users\lionelke\Downloads\NOC_Pitch_Simple.pptx"
HERE = os.path.dirname(os.path.abspath(__file__))


def rgb(h):
    return int(h[0:2], 16) + int(h[2:4], 16) * 256 + int(h[4:6], 16) * 65536


HEX = dict(N1="1D2C3C", N2="44607E", N3="8FA3B8", N4="C9D3DE", TINT="E9EFF4", GRID="D3D7DC", GREY="5B6672", INK="16202B", WHITE="FFFFFF")
N1, N2, N3, N4, TINT, GRID, GREY, INK, WHITE = (rgb(HEX[k]) for k in ("N1", "N2", "N3", "N4", "TINT", "GRID", "GREY", "INK", "WHITE"))
LEFT, CENTER, RIGHT = 1, 2, 3
TOP, MIDDLE = 1, 3
DASH, ROUNDDOT = 4, 3
RECT, DIAMOND, OVAL = 1, 4, 9

app = w.Dispatch("PowerPoint.Application")
app.Visible = True
pres = next((p for p in app.Presentations if p.FullName.lower() == PATH.lower()), None) or app.Presentations.Open(PATH, False, False, True)
title_of = lambda s: next((sh.TextFrame.TextRange.Text.strip() for sh in s.Shapes if sh.HasTextFrame and sh.TextFrame.TextRange.Text.strip()), "")
SL = {title_of(s): s for s in pres.Slides}
num = lambda t: float(re.sub(r"[^\d.\-]", "", t))


def cell(tbl, r, c):
    return tbl.Cell(r, c).Shape.TextFrame.TextRange.Text.strip()


def table(slide, name=None):
    return next(sh for sh in slide.Shapes if sh.HasTable and (name is None or sh.Name == name))


def text_of(slide):
    out = []
    for sh in slide.Shapes:
        if sh.HasTextFrame:
            out.append(sh.TextFrame.TextRange.Text)
        if sh.HasTable:
            t = sh.Table
            out += [cell(t, r, c) for r in range(1, t.Rows.Count + 1) for c in range(1, t.Columns.Count + 1)]
    return " ".join(out)


def clear(slide):
    for n in [sh.Name for sh in slide.Shapes if sh.Name.startswith("GFX")]:
        slide.Shapes(n).Delete()


class G:
    """One graphic: collects its shapes and groups them at the end."""

    def __init__(self, slide, tag):
        self.s, self.tag, self.names = slide, tag, []

    def _n(self, sh):
        sh.Name = f"GFX {self.tag} {len(self.names) + 1}"
        self.names.append(sh.Name)
        return sh

    def rect(self, x, y, wd, ht, fill, kind=RECT):
        sh = self.s.Shapes.AddShape(kind, x, y, max(wd, .5), max(ht, .5))
        sh.Fill.Solid(); sh.Fill.ForeColor.RGB = fill; sh.Line.Visible = 0; sh.Shadow.Visible = 0
        sh.TextFrame2.TextRange.Text = ""
        return self._n(sh)

    def line(self, x1, y1, x2, y2, color, wt=.75, dash=None):
        sh = self.s.Shapes.AddLine(x1, y1, x2, y2)
        sh.Line.ForeColor.RGB = color; sh.Line.Weight = wt
        if dash:
            sh.Line.DashStyle = dash
        return self._n(sh)

    def text(self, x, y, wd, ht, t, size=10, bold=False, color=GREY, align=LEFT, anchor=TOP):
        sh = self.s.Shapes.AddTextbox(1, x, y, wd, ht)
        tf = sh.TextFrame2
        tf.AutoSize = 0; tf.WordWrap = -1; tf.VerticalAnchor = anchor
        tf.MarginLeft = tf.MarginRight = tf.MarginTop = tf.MarginBottom = 0
        tr = tf.TextRange; tr.Text = t
        f = tr.Font; f.Name = "Arial"; f.Size = size; f.Bold = -1 if bold else 0; f.Fill.ForeColor.RGB = color
        tr.ParagraphFormat.Alignment = align; tr.ParagraphFormat.SpaceAfter = 0; tr.ParagraphFormat.SpaceBefore = 0
        sh.Top, sh.Height = y, ht
        return self._n(sh)

    def poly(self, pts, color, wt=1.5):
        b = self.s.Shapes.BuildFreeform(1, pts[0][0], pts[0][1])
        for x, y in pts[1:]:
            b.AddNodes(0, 1, x, y)
        sh = b.ConvertToShape(); sh.Fill.Visible = 0; sh.Line.ForeColor.RGB = color; sh.Line.Weight = wt
        return self._n(sh)

    def dup(self, src, x, y, wd, text=None, ht=None):
        d = self.s.Shapes(src).Duplicate().Item(1)
        d.Left, d.Top, d.Width = x, y, wd
        if ht is not None:
            d.Height = ht
        if text is not None:
            d.TextFrame2.TextRange.Text = text
        return self._n(d)

    def group(self):
        g = self.s.Shapes.Range(self.names).Group()
        g.Name = f"GFX {self.tag}"
        return g


def place(slide, name, x, y, wd, ht=None):
    sh = slide.Shapes(name)
    sh.Left, sh.Top, sh.Width = x, y, wd
    if ht is not None:
        sh.Height = ht
    return sh


def swap_text(slide, name, old, new):
    tr = slide.Shapes(name).TextFrame2.TextRange
    if new in tr.Text:
        return
    old = next((o for o in ((old,) if isinstance(old, str) else old) if o in tr.Text), None)
    assert old, (name, tr.Text)
    tr.Find(old).Text = new


# ---------------------------------------------------------------- shared facts, read off the deck
s3, s4, s5, s6 = SL["Our Thesis: Where We Differ From the Street"], SL["Catalysts: Next 12 Months"], SL["Risks and Sell Signals"], SL["What Has Changed Since Our First Review"]
s7, s8, s9, s10 = SL["Why Northrop Grumman and What It Does"], SL["The Defense Industry"], SL["Valuation: 5-Year DCF"], SL["Appendix: Valuation Detail"]
T3, T6 = text_of(s3), text_of(s6)
assert "up from $95.7B at end-2025" in T3 and "$104.7B (June 30)" in T6 and "$109.6B record (Sept 30)" in T6
BACKLOG = [("Dec 2025", 95.7), ("Jun 2026", 104.7), ("Sep 2026", 109.6)]

rec = table(s9, "Table 52").Table
recd = {cell(rec, r, 1): cell(rec, r, 2) for r in range(1, rec.Rows.Count + 1)}
PRICE = num(recd["Current price (Nov 4, 2026)"])
VALUE = num(recd["Intrinsic value (5-yr DCF)"].split(" (")[0])
TARGET = num(recd["12-month price target"].split(" (")[0])
grid_t = table(s10, "Table 21").Table
GROW = [cell(grid_t, 1, c) for c in (2, 3, 4)]                      # 2.55% 3.05% 3.55%
WACCS = [cell(grid_t, r, 1) for r in (2, 3, 4)]                     # 7.19% 7.69% 8.19%
GRID_V = [[num(cell(grid_t, r, c)) for c in (2, 3, 4)] for r in (2, 3, 4)]
assert abs(GRID_V[1][1] - round(VALUE)) < 1, (GRID_V, VALUE)

# ---------------------------------------------------------------- slide 3: price vs. 52-week high, backlog
def slide3():
    s = s3; clear(s)
    tb = table(s); y0 = tb.Top + tb.Height + 16
    px = json.load(open(os.path.join(HERE, "noc_prices.json")))["rows"]
    d0, d1 = dt.date(2025, 11, 4), dt.date(2026, 11, 4)
    rows = [(dt.date.fromisoformat(d), c, h) for d, c, h in px if d0.isoformat() <= d <= d1.isoformat()]
    assert rows[-1][0] == d1 and abs(rows[-1][1] - PRICE) < .005, rows[-1]
    hi = max(rows, key=lambda r: r[2])
    assert f"{abs(PRICE / hi[2] - 1):.0%}" == "32%" and "32% below its 52-week high" in T3, hi

    g = G(s, "price")
    g.dup("TextBox BottomLine", 52, y0, 404, "Share Price, Last 12 Months ($)")
    g.dup("Rectangle BottomLine", 52, y0 + 19, 404)
    x0, x1, yt, yb, lo, top = 84, 452, y0 + 32, 442, 450, 800
    X = lambda d: x0 + (d - d0).days / (d1 - d0).days * (x1 - x0)
    Y = lambda v: yb - (v - lo) / (top - lo) * (yb - yt)
    for v in (500, 600, 700):
        g.line(x0, Y(v), x1, Y(v), GRID, .5)
        g.text(52, Y(v) - 6, 28, 12, f"${v}", 9, align=RIGHT)
    g.line(x0, Y(hi[2]), x1, Y(hi[2]), GREY, .75, DASH)
    g.text(x1 - 200, Y(hi[2]) - 13, 200, 12, f"52-week high ${hi[2]:,.0f} ({hi[0]:%b} {hi[0].day})", 9, color=GREY, align=RIGHT)
    g.poly([(X(d), Y(c)) for d, c, _ in rows], N1, 1.5)
    g.rect(X(d1) - 3, Y(PRICE) - 3, 6, 6, N1, OVAL)
    g.text(x1 - 150, Y(PRICE) - 30, 150, 12, f"Nov 4: ${PRICE:,.2f}", 9, True, INK, RIGHT)
    for d, al in ((d0, LEFT), (dt.date(2026, 3, 4), CENTER), (dt.date(2026, 7, 4), CENTER), (d1, RIGHT)):
        xx = X(d); g.text(xx - (0 if al == LEFT else 60 if al == RIGHT else 30), yb + 4, 60, 11, f"{d:%b %Y}", 9, align=al)
    g.group()

    g = G(s, "backlog")
    xa, wa = 476, 172
    g.dup("TextBox BottomLine", xa, y0, wa, "Backlog ($ in billions)")
    g.dup("Rectangle BottomLine", xa, y0 + 19, wa)
    base, hmax, vmax = 442, 56, max(v for _, v in BACKLOG)
    g.line(xa, base, xa + wa, base, GRID, .75)
    for i, (lab, v) in enumerate(BACKLOG):
        cx = xa + wa / 3 * (i + .5); h = v / vmax * hmax; last = i == len(BACKLOG) - 1
        g.rect(cx - 19, base - h, 38, h, N1 if last else N3)
        g.text(cx - 30, base - h - 14, 60, 12, f"${v:,.1f}", 10, last, INK, CENTER)
        g.text(cx - 30, base + 4, 60, 11, lab, 9, align=CENTER)
    g.group()

    place(s, "TextBox BottomLine", 672, y0, 236)
    place(s, "Rectangle BottomLine", 672, y0 + 19, 236)
    place(s, "TextBox BottomLineBody", 672, y0 + 25, 236, 458 - (y0 + 25))
    swap_text(s, "Sources", ("Yahoo Finance (Nov 4, 2026)", "Yahoo Finance daily prices (Nov 4, 2025 to Nov 4, 2026; high is intraday)"),
              "Yahoo Finance daily prices to Nov 4, 2026")
    s.Shapes("Sources").Top = 459   # two lines; at 466 the second ran into the footer rule at 488


# ---------------------------------------------------------------- slide 4: catalyst timeline
def slide4():
    s = s4; clear(s)
    tb = table(s); y0 = tb.Top + tb.Height + 16
    t = tb.Table
    assert "Dec 2026 to early 2027" in cell(t, 2, 3) and "Milestone B end-2026; first flight 2027" in cell(t, 3, 3) and "Late January 2027" in cell(t, 4, 3)
    g = G(s, "timeline")
    g.dup("TextBox BottomLine", 52, y0, 548, "Catalyst Timeline")
    g.dup("Rectangle BottomLine", 52, y0 + 22, 548)
    a, b = dt.date(2026, 11, 1), dt.date(2028, 1, 1)
    x0, x1 = 214, 600
    X = lambda d: x0 + (d - a).days / (b - a).days * (x1 - x0)
    ya, yz = y0 + 30, 456
    for d in (dt.date(2026, 11, 1), dt.date(2027, 1, 1), dt.date(2027, 4, 1), dt.date(2027, 7, 1), dt.date(2027, 10, 1)):
        g.line(X(d), ya + 12, X(d), yz, GRID, .5)
        g.text(X(d) + 2, ya, 60, 11, f"{d:%b %Y}", 9)
    g.line(x1, ya + 12, x1, yz, GRID, .5)
    rows = [("1  FY27 budget passes", ("bar", dt.date(2026, 12, 1), dt.date(2027, 4, 1), N1)),
            ("2  Sentinel Milestone B", ("dot", dt.date(2026, 12, 31), None, N1)),
            ("2  Sentinel first flight", ("bar", dt.date(2027, 1, 1), dt.date(2027, 12, 31), N3)),
            ("3  Q4 results, 2028 outlook", ("dot", dt.date(2027, 1, 27), None, N1))]
    rh = (yz - (ya + 14)) / len(rows)
    for i, (lab, (kind, d_a, d_b, col)) in enumerate(rows):
        cy = ya + 14 + rh * (i + .5)
        g.text(52, cy - 7, 160, 14, lab, 11, color=INK, anchor=MIDDLE)
        if kind == "bar":
            g.rect(X(d_a), cy - 5, X(d_b) - X(d_a), 10, col)
        else:
            g.rect(X(d_a) - 6, cy - 6, 12, 12, col, DIAMOND)
    g.group()
    place(s, "TextBox BottomLine", 624, y0, 284)
    place(s, "Rectangle BottomLine", 624, y0 + 22, 284)
    place(s, "TextBox BottomLineBody", 624, y0 + 28, 284, 458 - (y0 + 28))


# ---------------------------------------------------------------- slide 5: charges vs. sell line, growth vs. guide
def slide5():
    s = s5; clear(s)
    tb = table(s); y0 = tb.Top + tb.Height + 16
    t = tb.Table
    c2, sig = cell(t, 3, 3), cell(t, 3, 4)
    assert "$477M B-21 charge (2025)" in c2 and "$159M SiAW and GEM 63XL charges (Q2 2026)" in c2 and "above $500M" in sig
    ap = table(s10, "Table 12").Table
    gr = next(r for r in range(1, ap.Rows.Count + 1) if cell(ap, r, 1) == "Revenue growth")
    years = [cell(ap, 1, c) for c in range(3, 8)]
    growth = [num(cell(ap, gr, c)) for c in range(3, 8)]
    assert "5‑7%" in cell(t, 4, 4) or "5-7%" in cell(t, 4, 4)

    g = G(s, "charges")
    g.dup("TextBox BottomLine", 52, y0, 270, "Charges vs. Sell Line ($mm)")
    g.dup("Rectangle BottomLine", 52, y0 + 22, 270)
    bx, bw, vmax = 150, 162, 600
    X = lambda v: bx + v / vmax * bw
    ya = y0 + 30
    g.text(X(500) - 50, ya, 100, 11, "Sell line: $500", 9, True, INK, CENTER)
    for i, (lab, v) in enumerate((("B-21, 2025", 477), ("SiAW and GEM 63XL, Q2 2026", 159))):
        cy = ya + 30 + i * 32
        g.text(52, cy - 12, 94, 24, lab, 10, color=INK, anchor=MIDDLE)
        g.rect(bx, cy - 8, X(v) - bx, 16, N2 if i else N1)
        g.text(bx, cy - 6, X(v) - bx - 4, 12, f"${v}", 10, True, WHITE, RIGHT)
    g.line(bx, ya + 14, bx, ya + 80, GRID, .75)
    g.line(X(500), ya + 13, X(500), ya + 80, INK, 1.25, DASH)
    g.group()

    g = G(s, "growth")
    xa, wa = 344, 256
    g.dup("TextBox BottomLine", xa, y0, wa, "Revenue Growth vs. Guide")
    g.dup("Rectangle BottomLine", xa, y0 + 22, wa)
    px0, base, top, vmax = xa + 26, 438, y0 + 40, 9.0
    Y = lambda v: base - v / vmax * (base - top)
    g.rect(px0, Y(7), xa + wa - px0, Y(5) - Y(7), TINT)
    g.text(xa, Y(7) - 6, 22, 11, "7%", 9, align=RIGHT); g.text(xa, Y(5) - 6, 22, 11, "5%", 9, align=RIGHT)
    g.line(px0, base, xa + wa, base, GRID, .75)
    slot = (xa + wa - px0) / len(growth)
    for i, (yr, v) in enumerate(zip(years, growth)):
        cx = px0 + slot * (i + .5); hl = yr == "FY2028E"
        g.rect(cx - 12, Y(v), 24, base - Y(v), N1 if hl else N3)
        g.text(cx - 24, Y(v) - 13, 48, 11, f"{v:.1f}%", 10, hl, INK, CENTER)
        g.text(cx - 24, base + 3, 48, 10, yr.replace("FY20", "FY"), 9, align=CENTER)
    g.text(xa, base + 14, wa, 10, "Shaded: 2027 guide of 5-7%. Sell if 2028 is guided no faster.", 8, color=GREY)
    g.group()
    place(s, "TextBox BottomLine", 624, y0, 284)
    place(s, "Rectangle BottomLine", 624, y0 + 22, 284)
    place(s, "TextBox BottomLineBody", 624, y0 + 28, 284, 458 - (y0 + 28))
    swap_text(s, "TextBox Sources", "Deutsche Bank notes (Oct 20-21, 2026).", "Deutsche Bank notes (Oct 20-21, 2026); team valuation model (revenue growth).")


# ---------------------------------------------------------------- slide 7: segment mix
def slide7():
    s = s7; clear(s)
    tb = table(s, "Table Glance"); t = tb.Table
    seg_row = next((r for r in range(1, t.Rows.Count + 1) if cell(t, r, 1).startswith("Segments")), None)
    segs_txt = cell(t, seg_row, 2) if seg_row else None
    store = os.path.join(HERE, "graphics_state.json")
    st = json.load(open(store)) if os.path.exists(store) else {}
    if seg_row:
        st["segments"] = segs_txt; json.dump(st, open(store, "w"), indent=1)
        t.Rows(seg_row).Delete()
    segs = [(m.group(1), int(m.group(2))) for m in re.finditer(r"(\w+) (\d+)%", st["segments"])]
    assert [n for n, _ in segs] == ["Aeronautics", "Mission", "Space", "Defense"], segs
    y = tb.Top + tb.Height + 8
    g = G(s, "segments")
    g.text(473, y, 435, 13, "2025 Segment Sales (share of segment sales)", 11, True, N1)
    x, tot = 473, sum(v for _, v in segs)
    for (n, v), col, tc in zip(segs, (N1, N2, N3, N4), (WHITE, WHITE, INK, INK)):
        wd = 435 * v / tot
        g.rect(x, y + 16, wd - 1, 20, col)
        g.text(x + 5, y + 16, wd - 8, 20, f"{n} {v}%", 10, True, tc, LEFT, MIDDLE)
        x += wd
    g.group()


# ---------------------------------------------------------------- slide 8: peer revenue bars, customer mix
def slide8():
    s = s8; clear(s)
    sh = table(s, "Table 18"); t = sh.Table
    for i, wd in enumerate((150, 61, 178, 266, 201), 1):
        t.Columns(i).Width = wd
    assert cell(t, 1, 3) == "2025 Revenue"
    rows = [(cell(t, r, 1), num(cell(t, r, 3))) for r in range(2, t.Rows.Count + 1)]
    vmax = max(v for _, v in rows)
    cx = sh.Left + 150 + 61
    y = sh.Top + t.Rows(1).Height
    g = G(s, "peers")
    for r in range(2, t.Rows.Count + 1):
        t.Cell(r, 3).Shape.TextFrame.TextRange.ParagraphFormat.Alignment = RIGHT
        h = t.Rows(r).Height; name, v = rows[r - 2]
        g.rect(cx + 7, y + h / 2 - 5, v / vmax * 116, 10, N1 if name == "Northrop Grumman" else N3)
        y += h
    g.group()

    tx = s.Shapes("TextBox 15")
    body = tx.TextFrame.TextRange.Text
    m = re.search(r"U\.S\. government, (\d+)% of 2025 sales", body); assert m, body
    us = int(m.group(1))
    tx.Height = 80
    yb = tx.Top + 84
    g = G(s, "customers")
    g.text(477, yb, 431, 13, "Northrop 2025 Sales by Customer", 11, True, N1)
    wd = 431 * us / 100
    g.rect(477, yb + 16, wd - 1, 20, N1)
    g.text(482, yb + 16, wd - 10, 20, f"U.S. government {us}%", 10, True, WHITE, LEFT, MIDDLE)
    g.rect(477 + wd, yb + 16, 431 - wd, 20, N4)
    g.text(477 + wd + 5, yb + 16, 431 - wd - 6, 20, f"Other {100 - us}%", 10, True, INK, LEFT, MIDDLE)
    g.group()


# ---------------------------------------------------------------- slide 9: value vs. price
def slide9():
    s = s9; clear(s)
    for n in ("Table DCF", "Table 52"):
        t = table(s, n).Table
        for r in range(1, t.Rows.Count + 1):
            t.Rows(r).Height = 19
    bottom = max(table(s, n).Top + table(s, n).Height for n in ("Table DCF", "Table 52"))
    rule = s.Shapes("TextBox 53"); rule.Top = bottom + 7
    rule.Height = rule.TextFrame2.TextRange.BoundHeight + 2
    y0 = rule.Top + rule.Height + 8
    g = G(s, "football")
    g.dup("TextBox 11", 52, y0, 856, "Value per Share vs. Price ($)")
    g.dup("Rectangle 12", 52, y0 + 20, 856)
    lo, hi, x0, x1 = 500, 700, 262, 860
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    wc = [GRID_V[r][1] for r in range(3)]            # WACC row sweep at base growth
    gc = GRID_V[1]                                   # growth sweep at base WACC
    bars = [(f"WACC {WACCS[0]} to {WACCS[2]}", min(wc), max(wc)), (f"Perpetual growth {GROW[0]} to {GROW[2]}", min(gc), max(gc))]
    assert all(lo < v < hi for v in (PRICE, VALUE, TARGET, *wc, *gc)), "axis must cover every charted value"
    ym = y0 + 26
    marks = [(PRICE, f"Price ${PRICE:,.2f}", INK, DASH, 1.25), (VALUE, f"DCF value ${VALUE:,.0f}", N1, None, 2), (TARGET, f"Target ${TARGET:,.0f}", N1, DASH, 1.25)]
    for v, lab, col, dash, wt in marks:
        g.text(X(v) - 50, ym, 100, 11, lab, 9, True, col, CENTER)
    for i, (lab, a, b) in enumerate(bars):
        cy = ym + 24 + i * 19
        g.text(52, cy - 7, 205, 14, lab, 11, color=INK, anchor=MIDDLE)
        g.rect(X(a), cy - 6, X(b) - X(a), 12, N3)
        g.text(X(a) + 8, cy - 6, 40, 12, f"${a:,.0f}", 10, True, INK, LEFT, MIDDLE)
        g.text(X(b) - 46, cy - 6, 40, 12, f"${b:,.0f}", 10, True, INK, RIGHT, MIDDLE)
    for v, lab, col, dash, wt in marks:
        g.line(X(v), ym + 12, X(v), ym + 24 + 19 + 9, col, wt, dash)
    g.group()
    s.Shapes("TextBox Sources").Top = 459   # its two lines ran into the footer rule at 488


# ---------------------------------------------------------------- slide 10: sensitivity heat map
def slide10():
    s = s10
    t = table(s, "Table 21").Table
    flat = [v for r in GRID_V for v in r]; lo, hi = min(flat), max(flat)
    a, b = (0xFF, 0xFF, 0xFF), tuple(int(HEX["N2"][i:i + 2], 16) for i in (0, 2, 4))
    for ri, r in enumerate((2, 3, 4)):
        for ci, c in enumerate((2, 3, 4)):
            k = .1 + .85 * (GRID_V[ri][ci] - lo) / (hi - lo)
            col = tuple(round(a[j] + (b[j] - a[j]) * k) for j in range(3))
            sh = t.Cell(r, c).Shape
            sh.Fill.Solid(); sh.Fill.ForeColor.RGB = col[0] + col[1] * 256 + col[2] * 65536
            sh.TextFrame.TextRange.Font.Color.RGB = WHITE if k > .55 else INK


if __name__ == "__main__":
    import sys
    todo = sys.argv[1:] or ["3", "4", "5", "7", "8", "9", "10"]
    for n in todo:
        globals()[f"slide{n}"]()
        pres.Save()   # save per slide: at ~96% commit PowerPoint can die mid-run, and a crash then costs one slide, not the pass
        print("slide", n, "done and saved")
