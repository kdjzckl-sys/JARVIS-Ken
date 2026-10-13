"""Render every static image the founder launch kit posts. Class C, PIL only, no network.

  py -I os/forge/distribution/founder-launch/assets/render.py          # all
  py -I os/forge/distribution/founder-launch/assets/render.py banner   # one group

Groups: banner (X header 1500x500), chart (X 1600x900), muster (IG cards 1080x1350),
warrant (IG carousel slides + single cards 1080x1350).

Tokens (written down before building, per document-layout-extras rule 1):
  MUSTER   ground #08090b panel #101214 line #1f2326 ink #ece8df dim #8b8f8c flare #ff5a36
           (os/forge/ventures/defense-intel/brand/tokens.css)
  WARRANT  bg #0b141d surface #111d29 line #25374a text #eef2f5 muted #9aabba signal #f2a33a
           (os/forge/ventures/warrant/launch/brand/tokens.md)
  Fonts    brand display faces (Barlow Condensed, Big Shoulders Display) and IBM Plex are not
           installed here. Substitutes, chosen from each brand's own fallback list:
           display = Arial Narrow Bold, body = Segoe UI, mono = Consolas.
Layout rule: every block is placed from the previous block's MEASURED bottom; containment
and sibling-overlap assertions fail the build (rules 3-5). The per-image slack report is printed.
Every number drawn here is in checks/CHECKS.md with its source.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
FD = "C:/Windows/Fonts/"
F_DISP, F_BODY, F_BODYB, F_MONO = FD + "ARIALNB.TTF", FD + "segoeui.ttf", FD + "segoeuib.ttf", FD + "consola.ttf"
_fc = {}


def font(path, size):
    k = (path, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# ---------------------------------------------------------------- text primitives
def tracked_width(text, f, track=0):
    """Advance width INCLUDING tracking (rule 4): tracking is added per character gap."""
    if not text:
        return 0
    return f.getlength(text) + track * (len(text) - 1)


def wrap(text, f, maxw, track=0):
    out = []
    for para in text.split("\n"):
        words, line = para.split(" "), ""
        for w in words:
            cand = (line + " " + w).strip()
            if tracked_width(cand, f, track) <= maxw:
                line = cand
            else:
                if line:
                    out.append(line)
                if tracked_width(w, f, track) > maxw:
                    raise AssertionError("single word wider than box: %r" % w)
                line = w
        out.append(line)
    return out


class Canvas:
    def __init__(self, name, w, h, bg):
        self.name, self.w, self.h = name, w, h
        self.im = Image.new("RGB", (w, h), hexrgb(bg))
        self.d = ImageDraw.Draw(self.im)
        self.boxes = []  # (label, x0, y0, x1, y1) of every drawn content block

    def text(self, x, y, s, f, color, track=0, label=None, anchor_right=False):
        if anchor_right:
            x = x - tracked_width(s, f, track)
        if track:
            cx = x
            for ch in s:
                self.d.text((cx, y), ch, font=f, fill=hexrgb(color))
                cx += f.getlength(ch) + track
        else:
            self.d.text((x, y), s, font=f, fill=hexrgb(color))
        asc, desc = f.getmetrics()
        box = (label or s[:24], x, y, x + tracked_width(s, f, track), y + asc + desc)
        self.boxes.append(box)
        return box[4]

    def block(self, x, y, s, f, color, maxw, lh=1.18, track=0, label=None):
        """Wrapped paragraph. Returns the measured bottom."""
        lines = wrap(s, f, maxw, track)
        asc, desc = f.getmetrics()
        step = int((asc + desc) * lh)
        cy = y
        for ln in lines:
            if track:
                cx = x
                for ch in ln:
                    self.d.text((cx, cy), ch, font=f, fill=hexrgb(color))
                    cx += f.getlength(ch) + track
            else:
                self.d.text((x, cy), ln, font=f, fill=hexrgb(color))
            cy += step
        bottom = y + step * (len(lines) - 1) + asc + desc
        wmax = max(tracked_width(ln, f, track) for ln in lines)
        self.boxes.append((label or s[:24], x, y, x + wmax, bottom))
        return bottom

    def rect(self, xy, color):
        self.d.rectangle(xy, fill=hexrgb(color))

    def check(self, safe, furniture=()):
        """Containment in the safe box and no sibling overlap. Fails the build on any breach."""
        sx0, sy0, sx1, sy1 = safe
        for b in self.boxes:
            lab, x0, y0, x1, y1 = b
            assert x0 >= sx0 - 0.5 and y0 >= sy0 - 0.5 and x1 <= sx1 + 0.5 and y1 <= sy1 + 0.5, \
                "%s: %r outside safe box %r" % (self.name, b, safe)
        bs = self.boxes
        for i in range(len(bs)):
            for j in range(i + 1, len(bs)):
                a, b = bs[i], bs[j]
                if a[1] < b[3] and b[1] < a[3] and a[2] < b[4] and b[2] < a[4]:
                    raise AssertionError("%s: overlap %r vs %r" % (self.name, a[0], b[0]))
        for fx in furniture:
            for b in bs:
                if fx[0] < b[3] and b[1] < fx[2] and fx[1] < b[4] and b[2] < fx[3]:
                    raise AssertionError("%s: %r crosses furniture %r" % (self.name, b[0], fx))
        lowest = max(b[4] for b in bs)
        return round(sy1 - lowest)

    def save(self, slack):
        p = os.path.join(OUT, self.name + ".png")
        self.im.save(p, optimize=True)
        print("%-34s %dx%d  slack-to-safe-bottom %4dpx" % (self.name, self.w, self.h, slack))
        return p


# ---------------------------------------------------------------- banner
def banner():
    G, INK, DIM, LINE, FL, AM = "#0a0c10", "#ece8df", "#8b8f8c", "#23272c", "#ff5a36", "#f2a33a"
    c = Canvas("x-banner-1500x500", 1500, 500, G)
    # X overlays the avatar on the lower left (desktop: about x 40-375, y 333-500 at this scale)
    AVATAR = (0, 300, 420, 500)
    c.text(80, 64, "KENNETH LIONEL", font(F_MONO, 26), DIM, track=4, label="eyebrow")
    y = c.block(80, 100, "Demand first.\nThen build.", font(F_DISP, 62), INK, 440, lh=1.02, label="thesis")
    c.block(80, y + 12, "Two ventures, tested in public.", font(F_BODY, 22), DIM, 440, label="thesis-sub")
    x0, x1 = 600, 1420
    c.rect((x0 - 40, 96, x0 - 38, 404), LINE)  # hairline between thesis and lanes
    # lane 1
    y = 96
    y = c.text(x0, y, "MUSTER", font(F_DISP, 54), FL, track=8, label="muster-mark")
    y = c.block(x0, y + 6, "Who got paid. Defense contract dollars, traced to the company.",
                font(F_BODY, 26), INK, x1 - x0, label="muster-line")
    c.rect((x0, y + 26, x1, y + 27), LINE)
    y += 44
    y = c.text(x0, y, "WARRANT", font(F_DISP, 54), AM, track=8, label="warrant-mark")
    y = c.block(x0, y + 6, "24 hours to warn. 14 days to prove it's fixed. EU Cyber Resilience Act.",
                font(F_BODY, 26), INK, x1 - x0, label="warrant-line")
    c.text(x1, 428, "RESEARCH STAGE  /  A SOURCE ON EVERY NUMBER", font(F_MONO, 20), DIM, track=2,
           label="foot", anchor_right=True)
    slack = c.check((60, 50, 1440, 460), furniture=(AVATAR,))
    c.save(slack)


# ---------------------------------------------------------------- chart (GD 90-day split)
def chart():
    import json
    G, PANEL, LINE, INK, DIM = "#08090b", "#101214", "#1f2326", "#ece8df", "#8b8f8c"
    HIDE, NAME = "#f0603c", "#5a96d6"   # validated: dataviz validate_palette.js --mode dark --surface #08090b, all PASS
    gd = json.load(open(os.path.join(HERE, "..", "checks", "recheck_gd.json"), encoding="utf-8"))
    rows = gd["top_recipients"]
    c = Canvas("x-chart-gd-1600x900", 1600, 900, G)
    y = c.block(80, 60, "General Dynamics: $8.7B or $2.8B, depending on name matching",
                font(F_DISP, 54), INK, 1440, label="title")
    y = c.block(80, y + 10, "DoD contract obligations, 12 Apr to 10 Jul 2026. Totals cover all %d recipients the search "
                "returns; the top 8 are shown." % gd["recipients"], font(F_BODY, 26), DIM, 1440, label="subtitle")
    # legend (always present for 2 series), text in ink, swatch carries identity
    ly = y + 22
    lf = font(F_BODY, 24)
    c.rect((80, ly + 7, 104, ly + 31), NAME)
    lx = c.text(116, ly, "Legal name says General Dynamics", lf, INK, label="legend-a")
    c.rect((560, ly + 7, 584, ly + 31), HIDE)
    c.text(596, ly, "Name doesn't (matched through USAspending's parent field)", lf, INK, label="legend-b")
    top = ly + 64
    lab_f, val_f = font(F_BODY, 24), font(F_MONO, 24)
    labx, barx, barmax = 80, 560, 820
    vmax = max(r["amount"] for r in rows)
    bh, gap = 38, 14
    names = {"ELECTRIC BOAT CORPORATION": "Electric Boat", "BATH IRON WORKS CORPORATION": "Bath Iron Works",
             "NATIONAL STEEL AND SHIPBUILDING COMPANY": "NASSCO", "GENERAL DYNAMICS LAND SYSTEMS INC.": "GD Land Systems",
             "GENERAL DYNAMICS OTS (WILKES BARRE), LLC": "GD OTS (Wilkes-Barre)",
             "GENERAL DYNAMICS INFORMATION TECHNOLOGY, INC.": "GD Information Technology",
             "METRO MACHINE CORP.": "Metro Machine", "GENERAL DYNAMICS MISSION SYSTEMS, INC.": "GD Mission Systems"}
    cy = top
    for r in rows:
        col = NAME if "GENERAL DYNAMICS" in r["name"].upper() else HIDE
        w = max(4, int(barmax * r["amount"] / vmax))
        c.text(labx, cy + 6, names.get(r["name"], r["name"].title()), lab_f, INK, label="lab-" + r["name"][:10])
        c.d.rounded_rectangle((barx, cy, barx + w, cy + bh), radius=4, fill=hexrgb(col))
        c.boxes.append(("bar-" + r["name"][:10], barx, cy, barx + w, cy + bh))
        c.text(barx + w + 14, cy + 7, "$%.2fB" % (r["amount"] / 1e9), val_f, INK, label="val-" + r["name"][:10])
        cy += bh + gap
    c.rect((barx - 1, top - 6, barx, cy - gap + 6), LINE)  # baseline
    c.block(80, cy + 20, "Source: USAspending.gov API, spending_by_category/recipient, DoD, award types A-D, "
            "search 'General Dynamics', queried 13 Oct 2026. USAspending posts DoD data about 90 days late. "
            "Not investment advice.", font(F_MONO, 20), DIM, 1440, label="source")
    slack = c.check((60, 40, 1540, 860))
    c.save(slack)


# ---------------------------------------------------------------- MUSTER IG cards
MUSTER_CARDS = [
    ("muster-d01-gd", "GENERAL DYNAMICS  /  90 DAYS TO 10 JUL 2026",
     [("$8.7B", "counting its shipyards, matched through USAspending's parent field"),
      ("$2.8B", "counting only recipients with \"General Dynamics\" in the legal name")],
     "Same company. Same window. A 3x gap made by one matching choice.",
     "Source: usaspending.gov, DoD awards A-D, 12 Apr to 10 Jul 2026, queried 13 Oct 2026."),
    ("muster-d03-lmt", "LOCKHEED MARTIN  /  29 MAY 2026  /  W31P4Q25F0080  /  MOD P00006",
     [("$0", "line one"), ("$1.17B", "line two: GMLRS and practice rockets, FY25 lot")],
     "Same award, same day, same mod number. A tape that grabs the first line reports nothing happened.",
     "Source: usaspending.gov transactions for W31P4Q25F0080, re-checked 13 Oct 2026."),
    ("muster-d05-ba", "BOEING  /  27 MAY 2026  /  N0001924C0025  /  MOD PZ0001",
     [("$3.03B", "one line: P-8A Lot 13 definitization")],
     "Aircraft for Canada, Germany, the US Navy and Singapore, plus an option aircraft for Norway. The largest single line in my 90-day pull.",
     "Source: usaspending.gov award N0001924C0025, re-checked 13 Oct 2026."),
    ("muster-d07-avav", "AEROVIRONMENT  /  3 JUN 2026  /  W58RGZ26F0334",
     [("5.9%", "of a fiscal year's revenue, in one Army order"),
      ("$117.3M", "order, TUAS battalion reconnaissance UAV")],
     "Revenue for the year ended 30 Apr 2026: $1.98B. For a company this size one line can matter.",
     "Source: usaspending.gov W58RGZ26F0334; SEC 10-K, FY ended 30 Apr 2026. Both re-checked 13 Oct 2026."),
    ("muster-d09-noc", "NORTHROP GRUMMAN  /  16 JUN 2026  /  SPRPA119FE31N  /  MOD P00022",
     [("$438.3M", "obligated on this modification")],
     "The record's description: \"Admin modification to change DCMA name.\" Either the text is stale or the money rode along unexplained. The public record doesn't say which.",
     "Source: usaspending.gov SPRPA119FE31N, re-checked 13 Oct 2026."),
    ("muster-d11-ddg", "6 MAY 2026  /  TWO DDG 51 DESTROYER MODS",
     [("$2.84B", "in one day, to two shipyards"),
      ("$1.51B", "Bath Iron Works (General Dynamics), N0002423C2305"),
      ("$1.32B", "Huntington Ingalls, N0002423C2307")],
     "Obligation is the Navy committing money. Revenue arrives over years of construction.",
     "Source: usaspending.gov, both awards re-checked 13 Oct 2026."),
    ("muster-d13-lag", "THE CATCH  /  MEASURED 13 OCT 2026",
     [("~90 days", "how far behind the public DoD contract record runs")],
     "On 13 Oct the newest actions for most of the 20 companies I track were dated around 10 Jul. Anything built on this data has to print its as-of date.",
     "Source: usaspending.gov, newest action date per company, pulled 13 Oct 2026."),
]


def muster_cards():
    G, INK, DIM, FL, LINE = "#08090b", "#ece8df", "#8b8f8c", "#ff5a36", "#1f2326"
    L, R = 90, 990
    big_for = lambda stats: 190 if len(stats) == 1 else (150 if len(stats) == 2 else 112)

    def content(c, y, stats, take):
        big = big_for(stats)
        for i, (val, lab) in enumerate(stats):
            y = c.text(L, y, val, font(F_DISP, big), INK if i else FL, label="stat%d" % i)
            y = c.block(L, y + 4, lab, font(F_BODY, 34), DIM, R - L, label="lab%d" % i) + 28
        c.rect((L, y + 4, L + 120, y + 6), LINE)
        return c.block(L, y + 34, take, font(F_BODY, 38), INK, R - L, lh=1.25, label="take")

    for name, eyebrow, stats, take, src in MUSTER_CARDS:
        c = Canvas(name, 1080, 1350, G)
        c.rect((L, 96, R, 102), FL)
        c.text(L, 128, "MUSTER", font(F_DISP, 40), FL, track=6, label="mark")
        top = c.block(L, 186, eyebrow, font(F_MONO, 26), DIM, R - L, label="eyebrow") + 40
        foot_top = 1350 - 200
        # measure pass on scratch, then centre the content block between eyebrow and footer (rule 2, rule 5)
        h = content(Canvas("scratch", 1080, 1350, G), 0, stats, take)
        y0 = max(top, top + (foot_top - 40 - top - h) // 2)
        y = content(c, y0, stats, take)
        c.block(L, foot_top, src + " Not investment advice.", font(F_MONO, 22), DIM, R - L, lh=1.3, label="src")
        assert y < foot_top - 30, "%s: body runs into the source block (%d >= %d)" % (name, y, foot_top - 30)
        slack = c.check((80, 90, 1000, 1290))
        c.save(slack)


# ---------------------------------------------------------------- WARRANT slides
CRA = "Reg. (EU) 2024/2847 via the European Commission's CRA summary"
SRP = "ENISA, Single Reporting Platform FAQ, items 9 and 15"
WARRANT_DECKS = {
    "warrant-A-clock": [
        ("24 hours to warn. 14 days to prove it's fixed.", "The EU Cyber Resilience Act reporting clock, in six slides.", None, "24 hours"),
        ("Since 11 September 2026 it applies.", "Article 14 reporting, for makers of products with software sold into the EU.", CRA, "11 September 2026"),
        ("24 hours", "Early warning of an actively exploited vulnerability or a severe incident the maker becomes aware of.", CRA, "24 hours"),
        ("72 hours", "The main notification.", CRA, "72 hours"),
        ("14 days", "Final report for a vulnerability, due no later than 14 days after a fix or mitigation is available.", CRA, "14 days"),
        ("The rest of the law lands 11 December 2027.", "Reporting came first. Full application follows.", CRA, "11 December 2027"),
        ("Concept stage. No customers yet.", "I'm building WARRANT around this clock, in public. Get notified: link in bio.", None, "Get notified"),
    ],
    "warrant-B-who-files": [
        ("The EU reporting platform has no API.", "At launch, per ENISA. So who files?", SRP, "no API"),
        ("People do.", "Reports go in through EU Login accounts, which are personal.", SRP, "People"),
        ("EU Login + MFA.", "Multi-factor sign-in is required.", SRP, "MFA"),
        ("1 primary. Up to 20 secondary.", "That's how many representatives a maker can name.", SRP, "20"),
        ("So write down your chain.", "Who is aware at 2am? How fast does that reach someone who can log in? (A design prompt, not a legal requirement.)", None, "chain"),
        ("Your representatives file. WARRANT never does.", "WARRANT is a concept, being built to prepare the call and the draft. Get notified: link in bio.", None, "never"),
    ],
    "warrant-D-drill": [
        ("Run a 24-hour drill this week.", "Six questions. Thirty minutes. No tools.", None, "24-hour"),
        ("Pick a public vulnerability.", "One real, known-exploited flaw in a component you plausibly ship. Public information only.", "CISA Known Exploited Vulnerabilities catalog", "public"),
        ("Start the stopwatch at the alert.", "Not at the meeting. At the alert.", None, "alert"),
        ("Who was supposed to see it?", "Write down who actually did.", None, "supposed"),
        ("Is the component in the shipped build?", "Can you answer from your own records, without guessing?", None, "shipped build"),
        ("Can your representative file at 6am?", "EU Login and MFA working, access confirmed.", SRP, "6am"),
        ("Your time is the result.", "That gap is what WARRANT is being built for. Concept stage, nothing running yet. Get notified: link in bio.", None, "result"),
    ],
    "warrant-d10-245": [
        ("245", "known-exploited vulnerabilities CISA added to its catalog in 2025, across 99 vendors. My read, not a measurement: a given maker faces a few build checks a year, not a flood.",
         "CISA KEV JSON feed, entries dated 2025, counted 13 Oct 2026 (catalog 2026.10.13)", "245"),
    ],
    "warrant-d14-wrong": [
        ("What would prove me wrong",
         "1. Makers say a cheap workflow tool plus an occasional consultant is enough.\n2. Nobody will put a price on it.\n3. The people who could run it well don't want to.\n4. The rule gets read so narrowly that almost nobody files.",
         None, "wrong"),
    ],
}


def warrant_slides():
    BG, TEXT, MUTED, SIG, LINE = "#0b141d", "#eef2f5", "#9aabba", "#f2a33a", "#25374a"
    for deck, slides in WARRANT_DECKS.items():
        n = len(slides)
        for i, (head, body, src, accent) in enumerate(slides, 1):
            name = "%s-%d" % (deck, i) if n > 1 else deck
            c = Canvas(name, 1080, 1350, BG)
            L, R = 90, 990
            c.text(L, 110, "WARRANT", font(F_MONO, 28), MUTED, track=6, label="mark")
            if n > 1:
                c.text(R, 110, "%d/%d" % (i, n), font(F_MONO, 28), MUTED, label="count", anchor_right=True)
            hsize = 200 if len(head) <= 4 else (120 if len(head) <= 14 else 92)
            # the ONE amber use per slide: the headline if it is the figure, else a rule
            hcol = SIG if (accent and accent == head) or head.isdigit() or len(head) <= 9 else TEXT

            def content(cv, y):
                y = cv.block(L, y, head, font(F_DISP, hsize), hcol, R - L, lh=1.05, label="head")
                if hcol != SIG:
                    cv.rect((L, y + 30, L + 140, y + 36), SIG)
                return cv.block(L, y + 70, body, font(F_BODY, 40), TEXT if hcol == SIG else MUTED, R - L,
                                lh=1.3, label="body")

            foot_top = 1350 - 230
            top = 200
            h = content(Canvas("scratch", 1080, 1350, BG), 0)
            y = content(c, max(top, top + (foot_top - 60 - top - h) // 2))
            if src:
                c.rect((L, foot_top - 18, R, foot_top - 17), LINE)
                c.block(L, foot_top, "Source: " + src, font(F_MONO, 24), MUTED, R - L, lh=1.3, label="src")
            c.text(L, 1350 - 120, "Concept stage. Not legal advice.", font(F_MONO, 22), MUTED, label="status")
            assert y < foot_top - 40, "%s: body runs into the footer (%d)" % (name, y)
            slack = c.check((80, 100, 1000, 1290))
            c.save(slack)


if __name__ == "__main__":
    want = set(sys.argv[1:]) or {"banner", "chart", "muster", "warrant"}
    if "banner" in want: banner()
    if "chart" in want: chart()
    if "muster" in want: muster_cards()
    if "warrant" in want: warrant_slides()
