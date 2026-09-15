#!/usr/bin/env python3
"""Data figures for The Bottleneck.

Every figure is drawn from numbers that already appear in its own issue and
already carry a source in that issue's Sources block. Nothing here introduces
a figure the body doesn't state -- if a number isn't in the issue, it isn't in
the chart. That is the whole point of the newsletter and it is the whole point
of these.

Bodies reference a figure with a marker on its own line:

    {{fig:the-46-percent}}

`build.py` substitutes the rendered <figure> block. Markers that name an
unknown figure raise at build time rather than rendering empty.

Inline SVG, no images, no external requests: the page already loads Fraunces
and JetBrains Mono, and inline SVG text inherits them. Colours are the site's
own custom properties, hard-coded here because SVG presentation attributes
can't read them.
"""

import re

# Site palette (article.css :root)
INK2        = "#15140f"
RULE        = "#2a2823"
CREAM       = "#ece7da"
CREAM_DIM   = "#b4b09f"
CREAM_FAINT = "#8a8778"
GREEN       = "#16b36a"
GREEN_DEEP  = "#0f7a45"

W = 700  # all figures share one viewBox width

# Nominal size and average character advance per text class, used by the width
# guard below. SVG <text> does NOT wrap -- an over-long string runs off the
# figure or gets clipped, silently, and looks fine in the generator. So every
# string goes through T() and every figure is measured at build time.
_CLASS = {
    "fig-kicker": (11,   0.601),   # JetBrains Mono, 600/1000 advance
    "fig-label":  (13.5, 0.601),
    "fig-tick":   (11,   0.601),
    "fig-value":  (15,   0.601),
    "fig-note":   (12.5, 0.601),
    "fig-num":    (27,   0.560),   # Fraunces, proportional; conservative average
}

_AUDIT = []      # (figure, text, left_edge, right_edge) for the width guard
_CURRENT = [""]  # figure being rendered, so the guard can name it


def _plain(s):
    """Approximate rendered length: drop markup, count an entity as one glyph."""
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"&[a-zA-Z]+;", "x", s)
    return len(s)


def T(x, y, s, cls="fig-label", fill=None, anchor="start"):
    """Emit one <text>, and record its extent so check_widths() can catch overflow."""
    size, adv = _CLASS[cls]
    w = _plain(s) * size * adv
    left = x if anchor == "start" else (x - w if anchor == "end" else x - w / 2)
    _AUDIT.append((s, left, left + w))
    f = f' style="fill:{fill}"' if fill else ""
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    _AUDIT[-1] = (_CURRENT[0],) + _AUDIT[-1]
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}"{a}{f}>{s}</text>'


def _lines(x, y, rows, cls="fig-note", fill=None, lh=19):
    """Successive lines of text. SVG has no wrapping, so callers pre-break."""
    return "".join(T(x, y + i * lh, r, cls, fill) for i, r in enumerate(rows))


def _open(h, title, desc):
    return (
        f'<svg viewBox="0 0 {W} {h}" role="img" '
        f'preserveAspectRatio="xMidYMid meet">'
        f'<title>{title}</title><desc>{desc}</desc>'
    )


def _eyebrow(text, y=20):
    """Mono kicker plus the hairline under it."""
    return (
        T(0, y, text, "fig-kicker", GREEN)
        + f'<line x1="0" y1="{y + 14}" x2="{W}" y2="{y + 14}" stroke="{RULE}" stroke-width="1"/>'
    )


def _gridn(x0, y0, total, filled, cols=20, size=24, gap=6):
    """`total` squares, `filled` of them green. Used where the denominator IS the
    point. Pick cols so cols x rows lands exactly on total -- a trailing part-row
    reads as missing data in a figure whose whole argument is the denominator."""
    out = []
    for i in range(total):
        cx = x0 + (i % cols) * (size + gap)
        cy = y0 + (i // cols) * (size + gap)
        if i < filled:
            out.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{size}" height="{size}" fill="{GREEN}"/>')
        else:
            out.append(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{size}" height="{size}" '
                f'fill="none" stroke="{RULE}" stroke-width="1"/>'
            )
    return "".join(out)


def _grid100(x0, y0, filled, cols=20, size=24, gap=6):
    """100 squares, `filled` of them green. Used where the denominator IS the point."""
    out = []
    for i in range(100):
        cx = x0 + (i % cols) * (size + gap)
        cy = y0 + (i // cols) * (size + gap)
        if i < filled:
            out.append(f'<rect x="{cx}" y="{cy}" width="{size}" height="{size}" fill="{GREEN}"/>')
        else:
            out.append(
                f'<rect x="{cx}" y="{cy}" width="{size}" height="{size}" '
                f'fill="none" stroke="{RULE}" stroke-width="1"/>'
            )
    return "".join(out)


def _key(x, y, colour, text, strong=False):
    """A legend swatch and its label."""
    sw = (f'<rect x="{x}" y="{y}" width="14" height="14" fill="{colour}"/>' if colour
          else f'<rect x="{x}" y="{y}" width="14" height="14" fill="none" stroke="{RULE}" stroke-width="1"/>')
    return sw + T(x + 24, y + 12, text, "fig-label", CREAM if strong else CREAM_DIM)


def _hbars(rows, y0, labelw=320, maxpx=300, scale_max=100, rowh=50, barh=22, fmt="{}%"):
    """Horizontal bars. rows = [(label, value, highlighted)].

    `fmt` formats the value label. It defaults to a percent because most of these
    figures plot one, but it is NOT always a percent -- pass fmt="{} days" and so
    on. Getting this wrong publishes a unit error in a newsletter whose entire
    claim is that its numbers are checkable.

    Labels sit in a fixed left column; keep them short enough to clear labelw,
    which the width guard enforces."""
    out = []
    for i, (label, pct, hot) in enumerate(rows):
        y = y0 + i * rowh
        wpx = maxpx * (pct / scale_max)
        out.append(T(0, y + barh - 6, label, "fig-label", CREAM if hot else CREAM_DIM))
        out.append(f'<rect x="{labelw}" y="{y}" width="{wpx:.1f}" height="{barh}" fill="{GREEN if hot else RULE}"/>')
        out.append(T(labelw + wpx + 12, y + barh - 5, fmt.format(pct), "fig-value", GREEN if hot else CREAM_DIM))
    return "".join(out)


def _columns(cols, baseline, maxpx, scale_max, x0=140, colw=90, gapx=70):
    """Vertical columns. cols = [(label, value, display, highlighted)]."""
    out = [f'<line x1="0" y1="{baseline}" x2="{W}" y2="{baseline}" stroke="{RULE}" stroke-width="1"/>']
    for i, (label, val, disp, hot) in enumerate(cols):
        x = x0 + i * (colw + gapx)
        h = maxpx * (val / scale_max)
        y = baseline - h
        out.append(f'<rect x="{x}" y="{y:.1f}" width="{colw}" height="{h:.1f}" fill="{GREEN if hot else RULE}"/>')
        out.append(T(x + colw / 2, y - 14, disp, "fig-num", GREEN if hot else CREAM, "middle"))
        out.append(T(x + colw / 2, baseline + 24, label, "fig-label", CREAM_FAINT, "middle"))
    return "".join(out)


# ---------------------------------------------------------------------------
# The figures. One per issue, keyed by the issue slug.
# `cap` is the figcaption: what it shows, and who published the number.
# ---------------------------------------------------------------------------

def _fig_46():
    """Issue 01 -- the impact split. Three published categories, plotted as three
    separate bars rather than one stacked 100% bar: NAR's three figures sum to 96
    and the remainder isn't published, so a stacked bar would invent a denominator."""
    s = _open(250, "Reported impact of AI on business, NAR 2025",
              "Significant positive 17 percent, moderate positive 33 percent, "
              "no noticeable impact 46 percent.")
    s += _eyebrow("REPORTED IMPACT ON THEIR BUSINESS")
    s += _hbars([
        ("Significant positive impact", 17, False),
        ("Moderate positive impact", 33, False),
        ("No noticeable impact", 46, True),
    ], y0=64, scale_max=50, maxpx=360)
    s += (f'<text class="fig-note" x="0" y="232" fill="{CREAM_FAINT}">'
          f'Adoption over the same period: 82% of agents. The argument about whether it '
          f'was coming is finished.</text>')
    return s + "</svg>", ("NAR 2025 REALTORS&reg; Technology Survey, September 2025 &middot; "
                          "1,241 usable responses of 49,233 invited &middot; &plusmn;2.78%")


def _fig_179():
    """Issue 02 -- where the list turns administrative. The numbering is the finding."""
    x0, x1 = 20, 680
    span = x1 - x0
    split = x0 + span * (120 / 179)
    s = _open(230, "NAR's 179-item transaction task list, split at item 120",
              "Items 1 to 120 run up to an accepted offer. Items 121 to 179, "
              "fifty-nine tasks, happen after it.")
    s += _eyebrow("NAR&rsquo;S NUMBERED TRANSACTION TASK LIST &middot; ITEMS 1&ndash;179")
    s += f'<rect x="{x0}" y="70" width="{split - x0:.1f}" height="34" fill="{RULE}"/>'
    s += f'<rect x="{split:.1f}" y="70" width="{x1 - split:.1f}" height="34" fill="{GREEN}"/>'
    # item ticks
    for n in (1, 40, 80, 120, 179):
        tx = x0 + span * ((n - 1) / 178)
        s += f'<line x1="{tx:.1f}" y1="104" x2="{tx:.1f}" y2="112" stroke="{CREAM_FAINT}" stroke-width="1"/>'
        anchor = "start" if n == 1 else ("end" if n == 179 else "middle")
        s += (f'<text class="fig-tick" x="{tx:.1f}" y="128" text-anchor="{anchor}" '
              f'fill="{CREAM_FAINT}">{n}</text>')
    # the split marker
    s += f'<line x1="{split:.1f}" y1="56" x2="{split:.1f}" y2="70" stroke="{GREEN}" stroke-width="2"/>'
    s += (f'<text class="fig-label" x="{split - 10:.1f}" y="52" text-anchor="end" fill="{CREAM_DIM}">'
          f'120 &mdash; offer accepted</text>')
    # bracket under the tail
    s += (f'<path d="M {split:.1f} 148 L {split:.1f} 158 L {x1} 158 L {x1} 148" '
          f'fill="none" stroke="{GREEN}" stroke-width="1"/>')
    s += (f'<text class="fig-num" x="{(split + x1) / 2:.1f}" y="192" text-anchor="middle" '
          f'fill="{GREEN}">59 tasks</text>')
    s += (f'<text class="fig-note" x="{(split + x1) / 2:.1f}" y="214" text-anchor="middle" '
          f'fill="{CREAM_FAINT}">after somebody already said yes</text>')
    return s + "</svg>", ("NAR, <em>179 Ways Agents Who Are REALTORS&reg; Are Worth Every Penny</em> "
                          "&middot; item numbers counted from the PDF, not from a summary")


def _fig_filing_clock():
    """Issue 03 -- two deadlines, same state, ninety days apart."""
    x0, x1 = 60, 660
    span = x1 - x0
    axis_y = 128
    cum = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
    months = "J F M A M J J A S O N D".split()

    def dx(day):
        return x0 + span * (day / 365)

    s = _open(230, "Rent-control registration deadlines, two New Jersey municipalities",
              "New Brunswick registers by April 1. Hoboken registers by June 30. "
              "Ninety days apart in the same state.")
    s += _eyebrow("ANNUAL RENT-CONTROL REGISTRATION DEADLINE")
    s += f'<line x1="{x0}" y1="{axis_y}" x2="{x1}" y2="{axis_y}" stroke="{RULE}" stroke-width="2"/>'
    for i, m in enumerate(months):
        tx = dx(cum[i])
        s += f'<line x1="{tx:.1f}" y1="{axis_y}" x2="{tx:.1f}" y2="{axis_y + 7}" stroke="{RULE}" stroke-width="1"/>'
        s += (f'<text class="fig-tick" x="{dx((cum[i] + cum[i + 1]) / 2):.1f}" y="{axis_y + 26}" '
              f'text-anchor="middle" fill="{CREAM_FAINT}">{m}</text>')
    # the two marks
    for day, town, when, up in ((90, "NEW BRUNSWICK", "APRIL 1", 74), (181, "HOBOKEN", "JUNE 30", 74)):
        tx = dx(day)
        s += f'<line x1="{tx:.1f}" y1="{up}" x2="{tx:.1f}" y2="{axis_y}" stroke="{GREEN}" stroke-width="2"/>'
        s += f'<path d="M {tx:.1f} {axis_y - 7} l 7 7 l -7 7 l -7 -7 z" fill="{GREEN}"/>'
        s += f'<text class="fig-num" x="{tx:.1f}" y="{up - 22}" text-anchor="middle" fill="{CREAM}">{when}</text>'
        s += f'<text class="fig-kicker" x="{tx:.1f}" y="{up - 4}" text-anchor="middle" fill="{GREEN}">{town}</text>'
    # span between
    a, b = dx(90), dx(181)
    s += f'<line x1="{a:.1f}" y1="{axis_y + 44}" x2="{b:.1f}" y2="{axis_y + 44}" stroke="{CREAM_FAINT}" stroke-width="1"/>'
    for e in (a, b):
        s += f'<line x1="{e:.1f}" y1="{axis_y + 39}" x2="{e:.1f}" y2="{axis_y + 49}" stroke="{CREAM_FAINT}" stroke-width="1"/>'
    s += (f'<text class="fig-label" x="{(a + b) / 2:.1f}" y="{axis_y + 70}" text-anchor="middle" '
          f'fill="{CREAM}">90 days apart &middot; 12 miles apart &middot; same state</text>')
    s += (f'<text class="fig-note" x="0" y="{axis_y + 96}" fill="{CREAM_FAINT}">'
          f'More than 100 New Jersey municipalities each set their own.</text>')
    return s + "</svg>", ("City of Hoboken, Rent Leveling and Stabilization Office &middot; "
                          "City of New Brunswick, Rent Control")


def _fig_fare():
    """Issue 04 -- the number every forecast got backwards."""
    s = _open(250, "Signed NYC leases, year over year, after the FARE Act",
              "September up 10 percent, October up 9 percent, November up 22 percent "
              "year over year.")
    s += _eyebrow("SIGNED LEASES, YEAR OVER YEAR &middot; 2025")
    s += _columns([
        ("SEPTEMBER", 10, "+10%", False),
        ("OCTOBER", 9, "+9%", False),
        ("NOVEMBER", 22, "+22%", True),
    ], baseline=196, maxpx=132, scale_max=22)
    s += (f'<text class="fig-note" x="0" y="240" fill="{CREAM_FAINT}">'
          f'The strongest November since 2020. Upfront move-in cost fell from $12,951 to '
          f'$7,537 &mdash; a $5,454 saving at signing.</text>')
    return s + "</svg>", ("StreetEasy, FARE Act market analyses &middot; "
                          "attributable rent effect ~1.1%, about $38/month")


def _fig_shadow():
    """Issue 05 -- the fifty-point gap between bought and running."""
    s = _open(230, "Official AI purchase versus actual staff use",
              "40 percent of companies bought an official AI subscription. "
              "Staff at more than 90 percent use personal AI tools for work.")
    s += _eyebrow("WHAT LEADERSHIP BOUGHT vs WHAT IS ACTUALLY RUNNING")
    s += _hbars([
        ("Bought an official AI subscription", 40, False),
        ("Staff using personal AI tools for work", 90, True),
    ], y0=66, scale_max=100, maxpx=360, rowh=58, barh=26)
    # the gap
    s += f'<line x1="414" y1="66" x2="414" y2="150" stroke="{CREAM_FAINT}" stroke-width="1" stroke-dasharray="3 4"/>'
    s += (f'<text class="fig-num" x="0" y="196" fill="{GREEN}">50 points</text>'
          f'<text class="fig-label" x="130" y="196" fill="{CREAM_DIM}">'
          f'of AI you did not buy, do not govern, and cannot see</text>')
    s += (f'<text class="fig-note" x="0" y="220" fill="{CREAM_FAINT}">'
          f'A ban does not close it. It moves the same activity somewhere you cannot see &mdash; '
          f'which is the state you are already in.</text>')
    return s + "</svg>", ("MIT Project NANDA, <em>The GenAI Divide: State of AI in Business 2025</em> "
                          "&middot; 52 organisations interviewed, 153 senior-leader responses")


def _fig_nineteen():
    """Issue 06 -- how long it stood, against how long it would give you."""
    s = _open(230, "Days the FinCEN residential rule was in force against its filing window",
              "The rule was in force for 19 days. If it returns, the filing window "
              "after each closing is 30 days.")
    s += _eyebrow("DAYS")
    s += _hbars([
        ("In force &mdash; 1 March to 19 March 2026", 19, False),
        ("The filing window, if it returns", 30, True),
    ], y0=66, scale_max=30, maxpx=250, rowh=58, barh=26, fmt="{} days")
    s += (f'<text class="fig-note" x="0" y="190" fill="{CREAM_FAINT}">'
          f'Thirty days is the window to <tspan fill="{CREAM_DIM}">file</tspan> &mdash; not to invent a way '
          f'to collect beneficial-ownership data</text>'
          f'<text class="fig-note" x="0" y="210" fill="{CREAM_FAINT}">'
          f'from a buyer&rsquo;s attorney you have never asked for it before.</text>')
    return s + "</svg>", ("FinCEN Residential Real Estate Rule, 31 CFR 1031.320 &middot; "
                          "<em>Flowers Title Companies v. Bessent</em> (E.D. Tex., 19 March 2026), "
                          "on appeal to the Fifth Circuit")


def _fig_275():
    """Issue 07 -- the trend, not the single year."""
    s = _open(258, "Reported US real estate fraud losses, 2023 to 2025",
              "145.2 million dollars in 2023, 173.6 million in 2024, "
              "275.1 million in 2025.")
    s += _eyebrow("REPORTED REAL ESTATE FRAUD LOSSES &middot; FBI IC3")
    s += _columns([
        ("2023", 145.2, "$145.2M", False),
        ("2024", 173.6, "$173.6M", False),
        ("2025", 275.1, "$275.1M", True),
    ], baseline=202, maxpx=134, scale_max=275.1)
    s += (f'<text class="fig-note" x="0" y="246" fill="{CREAM_FAINT}">'
          f'12,368 complaints in 2025. Business email compromise ran separately at $3.046B &mdash; '
          f'86% of it moving by wire or ACH.</text>')
    return s + "</svg>", ("FBI Internet Crime Complaint Center, <em>2025 Internet Crime Report</em> "
                          "&middot; 1,008,597 complaints, $20.8B total, up 26% year over year")


def _fig_12():
    """Issue 08 -- the denominator, drawn. 100 squares are 100 DELAYED files,
    not 100 contracts. Reading it the other way is the whole error the issue is about."""
    s = _open(268, "Of 100 delayed settlements, the published cause of six",
              "Appraisal issues account for six of every hundred delayed contracts. "
              "NAR publishes no cause for the other ninety-four.")
    s += _eyebrow("100 CONTRACTS THAT <tspan fill=\"" + CREAM + "\">ALREADY SETTLED LATE</tspan>")
    s += _grid100(50, 60, filled=6)
    s += (f'<rect x="50" y="222" width="14" height="14" fill="{GREEN}"/>'
          f'<text class="fig-label" x="74" y="234" fill="{CREAM_DIM}">'
          f'6 &mdash; appraisal issues, the one cause NAR measures</text>')
    s += (f'<rect x="50" y="246" width="14" height="14" fill="none" stroke="{RULE}" stroke-width="1"/>'
          f'<text class="fig-label" x="74" y="258" fill="{CREAM}">'
          f'94 &mdash; no published cause of any kind</text>')
    return s + "</svg>", ("NAR July 2026 REALTORS&reg; Confidence Index, published 11 August 2026 "
                          "&middot; the table reads &ldquo;percent of contracts <em>with a delayed "
                          "settlement</em> that had appraisal issues&rdquo; &mdash; read the denominator")


def _fig_71():
    """Issue 09 -- the comparison the agents already ran."""
    s = _open(248, "Share reporting significant gains, by whose tool they use",
              "17 percent of agents on brokerage-provided tools report significant gains. "
              "33 percent of agents on their own tools do.")
    s += _eyebrow("REPORT <tspan fill=\"" + CREAM + "\">SIGNIFICANT</tspan> PRODUCTIVITY GAINS")
    s += _hbars([
        ("On the tools the brokerage bought", 17, False),
        ("On the tools they picked themselves", 33, True),
    ], y0=66, scale_max=35, maxpx=340, rowh=58, barh=26)
    s += (f'<line x1="0" y1="186" x2="{W}" y2="186" stroke="{RULE}" stroke-width="1"/>')
    s += (f'<text class="fig-num" x="0" y="216" fill="{GREEN}">71%</text>'
          f'<text class="fig-label" x="88" y="216" fill="{CREAM_DIM}">'
          f'use their own tools more than the brokerage&rsquo;s &middot; 10% primarily the '
          f'brokerage&rsquo;s &middot; 19% an even split</text>')
    s += (f'<text class="fig-note" x="0" y="240" fill="{CREAM_FAINT}">'
          f'Self-reported, and the agents who go find their own tools skew motivated to begin '
          f'with. Part of that gap is selection, not causation.</text>')
    return s + "</svg>", ("Inman Intel Index, fielded 22 April &ndash; 5 May 2026 &middot; "
                          "n=435 real estate professionals")


def _fig_5():
    """Issue 10 -- the 95, and the 5 worth studying."""
    s = _open(268, "Enterprise generative-AI deployments by measurable return",
              "Ninety-five of every hundred enterprise generative-AI pilots produced no "
              "measurable return. Five did.")
    s += _eyebrow("100 ENTERPRISE GENERATIVE-AI DEPLOYMENTS")
    s += _grid100(50, 60, filled=5)
    s += (f'<rect x="50" y="222" width="14" height="14" fill="{GREEN}"/>'
          f'<text class="fig-label" x="74" y="234" fill="{CREAM}">'
          f'5 &mdash; bought externally &middot; aimed at back-office friction &middot; '
          f'measured workflow change</text>')
    s += (f'<rect x="50" y="246" width="14" height="14" fill="none" stroke="{RULE}" stroke-width="1"/>'
          f'<text class="fig-label" x="74" y="258" fill="{CREAM_DIM}">'
          f'95 &mdash; no measurable business return</text>')
    return s + "</svg>", ("MIT Project NANDA, <em>The GenAI Divide: State of AI in Business 2025</em> "
                          "&middot; 300+ public initiatives reviewed &middot; preliminary, not "
                          "peer-reviewed; MIT states the partnership correlation does not prove causation")



def _fig_filing_clock_footprint():
    """Issue 03 -- the footprint, drawn. 47 x 12 is exactly 564: the grid IS New
    Jersey's municipality count, so the denominator can't be rounded or fudged.
    131 filled = Bergen 70 + Morris 39 + Essex 22, the three-county office the
    issue describes. The point is the closing line: you don't need 564, you need
    yours."""
    cols, size, gap = 47, 9, 3
    pitch = size + gap
    x0 = (W - (cols * pitch - gap)) / 2
    y0 = 56
    s = _open(292, "A three-county footprint against every New Jersey municipality",
              "New Jersey has 564 municipalities. Bergen, Morris and Essex together "
              "are 131 of them.")
    s += _eyebrow("EVERY MUNICIPALITY IN NEW JERSEY &middot; ONE SQUARE EACH")
    s += _gridn(x0, y0, total=564, filled=131, cols=cols, size=size, gap=gap)
    rows = -(-564 // cols)
    ly = y0 + rows * pitch + 18
    s += (f'<rect x="{x0:.1f}" y="{ly}" width="14" height="14" fill="{GREEN}"/>'
          + T(x0 + 24, ly + 12, "131 &mdash; Bergen 70, Morris 39, Essex 22", "fig-label", CREAM))
    s += (f'<rect x="{x0:.1f}" y="{ly + 24}" width="14" height="14" fill="none" '
          f'stroke="{RULE}" stroke-width="1"/>'
          + T(x0 + 24, ly + 36, "433 &mdash; every other New Jersey municipality", "fig-label", CREAM_DIM))
    s += T(0, ly + 66, "You do not need 564 rulebooks. You need the 131 you actually work.",
           "fig-note", CREAM_FAINT)
    return s + "</svg>", ("Bergen County, Morris County and Essex County municipal directories "
                          "&middot; statewide total per NJ Division of Taxation county/municipality "
                          "codes &middot; 564 municipalities")


def _fig_filing_clock_standard():
    """Issue 03 -- the resale certificate, split by who sets it. One line is the
    state's; four are the town's. No dollar figures: the issue publishes none, and
    inventing one here would be exactly the failure the newsletter sells against."""
    s = _open(268, "The New Jersey resale certificate, by who sets the rule",
              "New Jersey sets the smoke, carbon-monoxide and fire-extinguisher "
              "certificate statewide. Whether a full certificate of continued "
              "occupancy is required, which form, what fee and how far ahead the "
              "inspection must be scheduled are all set by each municipality.")
    s += _eyebrow("WHAT THE STATE SETS ONCE &middot; WHAT EACH TOWN SETS ITSELF")
    s += f'<rect x="0" y="52" width="14" height="14" fill="{GREEN}"/>'
    s += T(24, 64, "SET ONCE, STATEWIDE", "fig-kicker", GREEN)
    s += T(24, 88, "Smoke, carbon-monoxide and fire-extinguisher certificate",
           "fig-label", CREAM)
    s += f'<line x1="0" y1="112" x2="{W}" y2="112" stroke="{RULE}" stroke-width="1"/>'
    s += f'<rect x="0" y="134" width="14" height="14" fill="none" stroke="{RULE}" stroke-width="1"/>'
    s += T(24, 146, "SET BY EACH MUNICIPALITY", "fig-kicker", CREAM_FAINT)
    s += _lines(24, 170, [
        "Whether a full certificate of continued occupancy is required at all",
        "Which form",
        "What fee",
        "How far ahead the inspection has to be scheduled",
    ], "fig-label", CREAM_DIM, lh=22)
    s += f'<line x1="0" y1="242" x2="{W}" y2="242" stroke="{RULE}" stroke-width="1"/>'
    s += T(0, 262, "One of the five is the same in every town. The other four change at the town line.",
           "fig-note", CREAM_FAINT)
    return s + "</svg>", ("New Jersey statewide smoke/CO/fire-extinguisher certificate requirement "
                          "&middot; municipal variance in continuing certificate of occupancy "
                          "practice &middot; market research on file, July 2026")
# ---------------------------------------------------------------------------

FIGURES = {
    "the-46-percent":     _fig_46,
    "the-179":            _fig_179,
    "the-filing-clock":   _fig_filing_clock,
    "filing-clock-standard":  _fig_filing_clock_standard,
    "filing-clock-footprint": _fig_filing_clock_footprint,
    "the-fare-act-year":  _fig_fare,
    "shadow-ai":          _fig_shadow,
    "nineteen-days":      _fig_nineteen,
    "the-275-million":    _fig_275,
    "the-12-percent":     _fig_12,
    "the-71-percent":     _fig_71,
    "the-5-percent":      _fig_5,
}


def check_widths(limit=W, slack=0.5):
    """Every <text> that runs past the viewBox, as (figure, string, left, right).

    SVG text does not wrap and does not error: an over-long string just runs off
    the edge or clips, and the generator reports success either way. T() records
    every string's measured extent; this is the thing that reads those records.
    Approximate by design -- it uses an average character advance, so it is a
    tripwire for strings that are clearly too long, not a typesetter."""
    return [(fig, s, l, r) for (fig, s, l, r) in _AUDIT
            if r > limit + slack or l < -slack]


def render(name):
    """Return the full <figure> block for `name`, or raise if it isn't defined."""
    try:
        fn = FIGURES[name]
    except KeyError:
        raise SystemExit(
            f"figures: unknown figure {name!r}. Defined: {', '.join(sorted(FIGURES))}"
        )
    _CURRENT[0] = name
    svg, caption = fn()
    return (
        '<div class="fig-scroll">\n'
        '<figure class="fig">\n'
        f'{svg}\n'
        f'<figcaption>{caption}</figcaption>\n'
        '</figure>\n'
        '</div>'
    )


if __name__ == "__main__":
    for k in FIGURES:
        render(k)
    over = check_widths()
    for fig, s, l, r in over:
        print(f"figures: OVERFLOW in {fig}: {r - W:.0f}px past the edge -- {s!r}")
    if over:
        raise SystemExit(f"figures: {len(over)} string(s) run off the canvas")
    print(f"figures: {len(FIGURES)} rendered OK, {len(_AUDIT)} strings within {W}px")
