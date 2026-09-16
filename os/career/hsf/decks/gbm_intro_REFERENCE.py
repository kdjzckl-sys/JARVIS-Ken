# -*- coding: utf-8 -*-
"""Hall Street Fund - First General Body Meeting deck builder."""
import copy, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import ImageFont, Image

SP   = os.path.dirname(os.path.abspath(__file__))
ASSET= os.path.join(SP, "assets")
OUT  = r"C:\Users\lionelke\Downloads\Welcome to HSF Meeting Slides - REVISED.pptx"
OUT  = os.environ.get("HSF_OUT") or OUT   # staged builds

# ---------------------------------------------------------------- palette
NAVY   = RGBColor(0x1D, 0x2C, 0x3C)
NAVY_2 = RGBColor(0x27, 0x3A, 0x4D)   # raised panel on navy
BLUE   = RGBColor(0x32, 0x6E, 0x8F)
BLUE_L = RGBColor(0x7F, 0xA9, 0xC4)   # accent on navy
PAPER  = RGBColor(0xF1, 0xF1, 0xF3)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
INK    = RGBColor(0x16, 0x20, 0x2B)
MUTED  = RGBColor(0x5B, 0x66, 0x72)
MUTE_D = RGBColor(0x9F, 0xAD, 0xB9)   # muted on navy
RULE   = RGBColor(0xD3, 0xD7, 0xDC)
RULE_D = RGBColor(0x3A, 0x4C, 0x5F)
FONT   = "Arial"

W, H   = 13.333, 7.5
M      = 0.72
CW     = W - 2 * M
FOOT_Y = 6.90

prs = Presentation()
prs.slide_width  = Inches(W)
prs.slide_height = Inches(H)
BLANK = prs.slide_layouts[6]

LOGO_P = os.path.join(ASSET, "logo_paper.png")   # flattened on PAPER
LOGO_N = os.path.join(ASSET, "logo_navy.png")    # flattened on NAVY
QR     = os.path.join(ASSET, "p19_x90.jpeg")
LOGOS = {
    "costco": (os.path.join(ASSET, "costco_t.png"), 3.54),
    "tesla":  (os.path.join(ASSET, "tesla_t.png"),  0.77),
    "jpm":    (os.path.join(ASSET, "jpm_t.png"),    4.78),
    "lilly":  (os.path.join(ASSET, "lilly_t.png"),  1.83),
}

# ---------------------------------------------------------------- helpers
SMART_Q = True
def smart(text):
    """Typewriter punctuation -> typographic, applied at the single point runs are written."""
    if not SMART_Q or not text:
        return text
    out, in_dq = [], False
    for i, ch in enumerate(text):
        if ch == "'":
            out.append("’")                      # the deck has no single-quote pairs
        elif ch == '"':
            out.append("“" if not in_dq else "”")
            in_dq = not in_dq
        else:
            out.append(ch)
    return "".join(out)

def spc(run, val):
    """character spacing in 1/100 pt"""
    run.font._rPr.set('spc', str(int(val)))

def txt(slide, x, y, w, h, text, size=12.5, bold=False, color=INK,
        align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.2, tracking=0,
        italic=False, font=FONT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line
        r = p.add_run(); r.text = smart(ln)
        f = r.font
        f.name = font; f.size = Pt(size); f.bold = bold; f.italic = italic
        f.color.rgb = color
        if tracking: spc(r, tracking)
    return tb

def block(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT):
    """paras = list of dicts: text,size,bold,color,line,space_after,tracking,italic"""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, d in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = d.get("align", align)
        p.line_spacing = d.get("line", 1.2)
        if d.get("space_after"): p.space_after = Pt(d["space_after"])
        if d.get("space_before"): p.space_before = Pt(d["space_before"])
        r = p.add_run(); r.text = smart(d["text"])
        f = r.font
        f.name = d.get("font", FONT); f.size = Pt(d.get("size", 12.5))
        f.bold = d.get("bold", False); f.italic = d.get("italic", False)
        f.color.rgb = d.get("color", INK)
        if d.get("tracking"): spc(r, d["tracking"])
    return tb

def rect(slide, x, y, w, h, fill=None, line=None, lw=0.75, shape=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None: s.fill.background()
    else:
        s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None: s.line.fill.background()
    else:
        s.line.color.rgb = line; s.line.width = Pt(lw)
    s.shadow.inherit = False
    if s.has_text_frame:
        s.text_frame.word_wrap = True
    return s

def hline(slide, x, y, w, color=RULE, lw=0.75):
    return rect(slide, x, y, w, 0.014, fill=color, line=None)

def new(dark=False):
    s = prs.slides.add_slide(BLANK)
    rect(s, 0, 0, W, H, fill=(NAVY if dark else PAPER))
    return s

def logo(slide, x=None, y=0.50, w=1.02, dark=False):
    if x is None: x = W - M - w
    slide.shapes.add_picture(LOGO_N if dark else LOGO_P,
                             Inches(x), Inches(y), width=Inches(w))

def header(slide, eyebrow, title, dark=False, rule=True, tsize=32):
    c_eye = BLUE_L if dark else BLUE
    c_ttl = WHITE if dark else INK
    txt(slide, M, 0.62, CW - 1.4, 0.24, eyebrow.upper(), size=9.5, bold=True,
        color=c_eye, tracking=280)
    txt(slide, M, 0.94, CW - 1.4, 0.66, title, size=tsize, bold=True, color=c_ttl, line=1.0)
    if rule: hline(slide, M, 1.80, CW, RULE_D if dark else RULE)
    logo(slide, dark=dark)

def footer(slide, n, dark=False):
    c = MUTE_D if dark else RGBColor(0x9A, 0xA3, 0xAC)
    hline(slide, M, FOOT_Y - 0.16, CW, RULE_D if dark else RULE)
    txt(slide, M, FOOT_Y, 5.0, 0.22, "HALL STREET FUND", size=8, bold=False,
        color=c, tracking=250)
    txt(slide, W - M - 2.0, FOOT_Y, 2.0, 0.22, f"{n:02d}", size=8, color=c,
        align=PP_ALIGN.RIGHT, tracking=150)

def card(slide, x, y, w, h, dark=False, accent=True, fill=None):
    f = fill if fill else (NAVY_2 if dark else WHITE)
    ln = RULE_D if dark else RGBColor(0xE2, 0xE5, 0xE9)
    s = rect(slide, x, y, w, h, fill=f, line=ln, lw=0.75)
    if accent: rect(slide, x, y, w, 0.035, fill=(BLUE_L if dark else BLUE))
    return s

def numtag(slide, x, y, n, dark=False, size=10):
    txt(slide, x, y, 0.7, 0.22, n, size=size, bold=True,
        color=(BLUE_L if dark else BLUE), tracking=120)

_FCACHE = {}
_FPATH = {(False, False): r"C:\Windows\Fonts\arial.ttf",
          (True,  False): r"C:\Windows\Fonts\arialbd.ttf",
          (False, True):  r"C:\Windows\Fonts\ariali.ttf",
          (True,  True):  r"C:\Windows\Fonts\arialbi.ttf"}
_K = 10  # px per pt, for measurement precision

def _font(size, bold=False, italic=False):
    key = (round(size, 2), bold, italic)
    if key not in _FCACHE:
        _FCACHE[key] = ImageFont.truetype(_FPATH[(bold, italic)], int(round(size * _K)))
    return _FCACHE[key]

def wrap_lines(text, w_in, size, bold=False, italic=False, safety=1.0):
    """Exact wrapped line count for Arial at `size` pt inside `w_in` inches."""
    f = _font(size, bold, italic)
    limit = w_in * 72.0 * _K * safety
    n = 0
    for para in str(text).split("\n"):
        words, cur = para.split(), ""
        c = 1
        for word in words:
            trial = word if not cur else cur + " " + word
            if f.getlength(trial) <= limit or not cur:
                cur = trial
            else:
                c += 1; cur = word
        n += c
    return max(1, n)

def text_h(text, w_in, size, line=1.2, bold=False, italic=False):
    """Rendered height in inches."""
    return wrap_lines(text, w_in, size, bold, italic) * size * line / 72.0

def text_h_tracked(text, w_in, size, line=1.2, bold=False, track=0):
    """Rendered height in inches for text carrying PowerPoint character spacing.

    `track` is in 1/100 pt, matching spc(). Plain wrap_lines() ignores it, which silently
    under-measures every tracked label and lets the next block land on top of it.
    """
    f = _font(size, bold, False)
    limit = w_in * 72.0 * _K
    tr = (track / 100.0) * _K
    n = 0
    for para in str(text).split("\n"):
        words, cur, c = para.split(), "", 1
        for word in words:
            trial = word if not cur else cur + " " + word
            if f.getlength(trial) + tr * len(trial) <= limit or not cur:
                cur = trial
            else:
                c += 1; cur = word
        n += c
    return max(1, n) * size * line / 72.0

def bullets(slide, x, y, w, items, size=11.0, color=INK, dash=BLUE,
            line=1.38, gap=0.16, indent=0.32):
    """Bullet list whose vertical step follows the measured wrapped line count."""
    cy = y
    for b in items:
        h = text_h(b, w - indent, size, line)
        txt(slide, x, cy, 0.24, 0.22, "\u2014", size=size, color=dash)
        txt(slide, x + indent, cy, w - indent, h + 0.12, b, size=size,
            color=color, line=line)
        cy += h + gap
    return cy

N = [0]
def page(dark=False):
    N[0] += 1
    return N[0]

# ================================================================ 01 TITLE
s = new(dark=True)
rect(s, 0, 0, 0.16, H, fill=BLUE)
s.shapes.add_picture(LOGO_N, Inches(M + 0.10), Inches(0.72), width=Inches(1.85))
hline(s, M + 0.10, 3.62, 1.35, BLUE_L, 1.5)
block(s, M + 0.10, 3.86, 10.4, 2.4, [
    dict(text="Welcome to Hall Street", size=54, bold=True, color=WHITE, line=1.0,
         space_after=14),
    dict(text="The research arm of the Student Managed Investment Fund — and the finance\nand investment club of the Stillman School of Business.",
         size=15, color=MUTE_D, line=1.45),
])
hline(s, M + 0.10, 6.42, 11.0, RULE_D)
txt(s, M + 0.10, 6.62, 11.0, 0.26,
    "FALL 2026        ·        FIRST GENERAL BODY MEETING        ·        SETON HALL UNIVERSITY",
    size=9, bold=True, color=MUTE_D, tracking=220)

# ================================================================ 02 AGENDA
s = new(); n = page()
header(s, "Overview", "Today's Agenda")
AG = [
    ("01", "Meet the E-Board", "Who runs the fund, what they study, and what they've done outside the classroom."),
    ("02", "What Is Hall Street Fund", "Our mandate, our structure, and where we sit at Stillman."),
    ("03", "The Member Experience", "Three ways one semester here makes you measurably better."),
    ("04", "Equity Research Analyst Program", "How teams form, what you build, and what we expect."),
    ("05", "The Semester Ahead", "Checkpoints, speakers, and what opens up in the spring."),
    ("06", "Guess the Company", "Three clues. Four companies. Shout it out."),
]
colw = (CW - 0.55) / 2
for i, (num, title, sub) in enumerate(AG):
    cx = M + (i % 2) * (colw + 0.55)
    cy = 2.18 + (i // 2) * 1.52
    txt(s, cx, cy, 0.6, 0.3, num, size=15, bold=True, color=BLUE, tracking=60)
    txt(s, cx + 0.72, cy - 0.03, colw - 0.72, 0.34, title, size=17, bold=True, color=INK)
    txt(s, cx + 0.72, cy + 0.36, colw - 0.72, 0.5, sub, size=11.5, color=MUTED, line=1.35)
    hline(s, cx, cy + 1.10, colw, RULE)
footer(s, n)

# ================================================================ 03 E-BOARD
# Seven seats across two slides on one shared 4-column grid: three leadership seats
# plus a framing block, then the four functional seats.
# Roles and majors come from the E-Board post; experience comes from each member's LinkedIn.
EB = [
    # name, role, major, year, logo key, employer + what they did there.
    # The employer is named in TEXT on every card: two of the seven marks carry no wordmark,
    # so a card that leans on the logo alone never says where the person worked.
    ("Joey Kilgannon", "President", "Finance & Marketing", "Junior", "houlihan",
     "Houlihan Lokey — Winter IB Boot Camp · Bloomberg BMC certified"),
    ("Kayla Carrino", "Co-Vice President", "Finance & Wealth Management", "Senior", "amerx",
     "AmerX — NYSE floor trainee · Sugar Foods — finance intern"),
    ("Kenneth Lionel", "Co-Vice President", "Mathematical Finance", "Sophomore", "acqnet",
     "Acquisition Network — IB intern · WOW Brand — BD intern"),
    ("Alex Kataryniak", "Treasurer", "Finance, Accounting & Wealth Mgmt", "Junior", "cyc",
     "Consult Your Community — senior business analyst, now Co-VP"),
    ("Laura Castagna", "Secretary", "Marketing", "Junior", "mannkind",
     "MannKind — clinical ops, now hiring & staffing intern"),
    ("Nicholas Karpenko", "SMIF Representative", "Mathematical Finance", "Sophomore", "assured",
     "Assured Guaranty — business ops intern · SMIF portfolio director"),
    ("Thomas Huff", "Chief of Marketing", "Finance & Accounting", "Junior", "projdest",
     "Project Destined — real estate PE intern · NJ Senate office"),
]

COLS3  = 4
GAP3   = 0.30
COL3   = (CW - (COLS3 - 1) * GAP3) / COLS3
PAD3   = 0.24
TXT3   = COL3 - 2 * PAD3
PW3    = 1.90                    # headshots are a uniform 0.80 portrait
PH3    = PW3 / 0.80
TOP3   = 1.98
LB3    = 0.46                    # logo band height (square marks fill it)
LW3    = 1.62                    # wordmark max width
LB_WM  = 0.30                    # wordmarks sit shorter than square marks so a row reads evenly

R_SZ, N_SZ, M_SZ, X_SZ = 8.5, 13.5, 9.5, 9.5
_r_h = max(text_h_tracked(r.upper(), TXT3, R_SZ, 1.20, bold=True, track=60) for _, r, _, _, _, _ in EB)
_n_h = max(text_h(nm, TXT3, N_SZ, 1.15, bold=True) for nm, _, _, _, _, _ in EB)
_m_h = max(text_h("%s  ·  %s" % (mj, yr), TXT3, M_SZ, 1.30) for _, _, mj, yr, _, _ in EB)
_x_h = max(text_h(xp, TXT3, X_SZ, 1.32) for _, _, _, _, _, xp in EB)

_y_role = TOP3 + 0.035 + PH3 + 0.12
_y_name = _y_role + _r_h + 0.04
_y_rule = _y_name + _n_h + 0.09
_y_majr = _y_rule + 0.12
_y_logo = _y_majr + _m_h + 0.13
_y_expr = _y_logo + LB3 + 0.08
CARD_H3 = (_y_expr + _x_h + 0.16) - TOP3

def eb_card(slide, cx, member):
    name, role, major, year, logokey, exp = member
    card(slide, cx, TOP3, COL3, CARD_H3)
    # LinkedIn headshots carry the photographer's own backdrop, and two of the seven are
    # near-white -- on a white card their edges disappear. A hairline in the deck's rule
    # colour makes every portrait read as the same deliberate frame.
    _pic = slide.shapes.add_picture(os.path.join(ASSET, "eb_%s.png" % name.split()[0].lower()),
                             Inches(cx + (COL3 - PW3) / 2.0), Inches(TOP3 + 0.035),
                             width=Inches(PW3), height=Inches(PH3))
    _pic.line.color.rgb = RULE
    _pic.line.width = Pt(0.75)
    px = cx + PAD3
    txt(slide, px, _y_role, TXT3, _r_h + 0.06, role.upper(), size=R_SZ, bold=True,
        color=BLUE, tracking=60, line=1.20)
    txt(slide, px, _y_name, TXT3, _n_h + 0.06, name, size=N_SZ, bold=True, color=INK, line=1.15)
    hline(slide, px, _y_rule, 0.50, BLUE, 1.2)
    txt(slide, px, _y_majr, TXT3, _m_h + 0.06, "%s  ·  %s" % (major, year),
        size=M_SZ, color=MUTED, line=1.30)

    # company mark, set to a common height and capped in width so a wide wordmark
    # cannot outrun the card; anything capped is centred in the band instead.
    lp = os.path.join(ASSET, "logo_%s.png" % logokey)
    with Image.open(lp) as _im:
        asp = _im.width / float(_im.height)
    # a square tile and a wide wordmark cannot share one height: matched on height the
    # tile reads tiny, matched on width the wordmark swamps the card. Size by shape.
    lh = LB3 if asp < 1.30 else LB_WM
    lw = lh * asp
    if lw > LW3:
        lw, lh = LW3, LW3 / asp
    slide.shapes.add_picture(lp, Inches(px), Inches(_y_logo + (LB3 - lh) / 2.0),
                             width=Inches(lw), height=Inches(lh))

    txt(slide, px, _y_expr, TXT3, _x_h + 0.06, exp, size=X_SZ, color=INK, line=1.32)

# ---- slide 3: president + the two co-vice presidents, then a framing block
s = new(); n = page()
header(s, "Leadership  —  2026 / 2027", "Meet the E-Board")
for i, m in enumerate(EB[:3]):
    eb_card(s, M + i * (COL3 + GAP3), m)

fx = M + 3 * (COL3 + GAP3) + 0.06
block(s, fx, TOP3 + 0.90, COL3 - 0.12, 2.6, [
    dict(text="THE BOARD", size=8.5, bold=True, color=BLUE, tracking=220, space_after=12),
    dict(text="Seven seats.", size=21, bold=True, color=INK, line=1.10, space_after=12),
    dict(text="Three set direction — President and two Co-Vice Presidents.",
         size=10.5, color=MUTED, line=1.45, space_after=8),
    dict(text="Four run treasury, records, the SMIF seat, and the brand. They're on the next slide.",
         size=10.5, color=MUTED, line=1.45),
])
assert TOP3 + CARD_H3 < FOOT_Y - 0.16, "slide 3 cards cross the footer rule"
footer(s, n)

# ---- slide 4: treasury, records, SMIF, brand
s = new(); n = page()
header(s, "Leadership  —  2026 / 2027", "The Board, Continued")
for i, m in enumerate(EB[3:]):
    eb_card(s, M + i * (COL3 + GAP3), m)
footer(s, n)

# ================================================================ 04 WHAT IS HSF
s = new(dark=True); n = page()
rect(s, 0, 0, 0.16, H, fill=BLUE)
logo(s, dark=True)
hline(s, M + 0.10, 1.70, 1.35, BLUE_L, 1.5)
block(s, M + 0.10, 1.98, 9.6, 2.6, [
    dict(text="Finance stops being a subject\nand becomes something you do.",
         size=40, bold=True, color=WHITE, line=1.12, space_after=18),
    dict(text="You research a real company, build a real thesis, and defend it in front of a room "
              "that asks hard questions. What you produce is a recommendation, judged on whether "
              "the reasoning holds.",
         size=14.5, color=MUTE_D, line=1.5),
])
PILL = [
    ("Research arm", "of the Student Managed Investment Fund"),
    ("The finance club", "of the Stillman School of Business"),
    ("Every background", "no prior finance experience required"),
]
pw = (CW - 2 * 0.34) / 3
for i, (a, b) in enumerate(PILL):
    px = M + i * (pw + 0.34)
    card(s, px, 5.02, pw, 1.42, dark=True)
    txt(s, px + 0.30, 5.34, pw - 0.6, 0.3, a, size=15, bold=True, color=WHITE)
    txt(s, px + 0.30, 5.72, pw - 0.6, 0.55, b, size=10.5, color=MUTE_D, line=1.35)
footer(s, n, dark=True)

# ================================================================ 05 STRUCTURE
s = new(); n = page()
header(s, "Organizational Structure", "How the Fund Is Built")
LX, LW = M, 7.05
TIERS = [
    ("Executive Board", "Seven seats. Sets direction, programming, and standards."),
    ("Senior Sector Analysts", "One per sector. Leads the team, teaches, and owns the thesis."),
    ("Equity Research Analysts", "Two to four per sector. The core of every team — this is you."),
    ("Student Managed Investment Fund", "Where approved pitches go. Real capital, real positions."),
]
ty = 2.14
for i, (t, d) in enumerate(TIERS):
    last = (i == len(TIERS) - 1)
    h = 0.82
    bg = NAVY if last else WHITE
    ln = NAVY if last else RGBColor(0xE2, 0xE5, 0xE9)
    rect(s, LX, ty, LW, h, fill=bg, line=ln)
    rect(s, LX, ty, 0.045, h, fill=(BLUE_L if last else BLUE))
    txt(s, LX + 0.34, ty + 0.17, LW - 0.7, 0.3, t, size=15, bold=True,
        color=(WHITE if last else INK))
    txt(s, LX + 0.34, ty + 0.48, LW - 0.7, 0.26, d, size=10.5,
        color=(MUTE_D if last else MUTED))
    if not last:
        txt(s, LX + LW / 2 - 0.3, ty + h + 0.03, 0.6, 0.28, "▼", size=11,
            color=RGBColor(0xB7, 0xC0, 0xC8), align=PP_ALIGN.CENTER)
    ty += h + 0.28

RX = M + LW + 0.55
RW = CW - LW - 0.55
txt(s, RX, 2.14, RW, 0.28, "THE MEETING SYSTEM", size=9, bold=True, color=BLUE, tracking=220)
MEET = [
    ("General Body Meetings", "Weekly", "Workshops, macro discussions, guest speakers, and alumni panels. The education backbone."),
    ("Sector Meetings", "Set by your Senior Analyst", "Working sessions. Research execution, findings, and building the deck."),
    ("Leadership Roundtable", "E-Board + Senior Analysts", "Alignment across sectors, progress against goals, and course correction."),
]
my = 2.50
for t, cadence, d in MEET:
    card(s, RX, my, RW, 1.28)
    txt(s, RX + 0.28, my + 0.24, RW - 0.56, 0.28, t, size=13.5, bold=True, color=INK)
    txt(s, RX + 0.28, my + 0.55, RW - 0.56, 0.24, cadence.upper(), size=8, bold=True,
        color=BLUE, tracking=160)
    txt(s, RX + 0.28, my + 0.81, RW - 0.56, 0.5, d, size=10, color=MUTED, line=1.32)
    my += 1.28 + 0.18
footer(s, n)

# ================================================================ 06 MEMBER EXPERIENCE
s = new(); n = page()
header(s, "The Member Experience", "One Semester, Three Ways to Grow")
MEMB = [
    ("01", "Equity Research", "Take one public company apart and put it back together as a thesis.",
     ["The business model and how it actually makes money",
      "Financial statements, unit economics, and the numbers behind the story",
      "Thesis, catalysts, risks, and a defensible valuation view"]),
    ("02", "Career Readiness", "The skills that convert a semester of work into an offer.",
     ["Resume and LinkedIn built for finance recruiting",
      "Networking that doesn't feel like a cold call",
      "Technical prep and presenting while you're being questioned"]),
    ("03", "Industry Access", "Rooms you don't get into by applying online.",
     ["Alumni panels and the Hall Street Exchange",
      "Recruiter events hosted on campus",
      "Faculty, the trading room, and a network that graduates ahead of you"]),
]
cw3 = (CW - 2 * 0.36) / 3
for i, (num, t, lead, bul) in enumerate(MEMB):
    cx = M + i * (cw3 + 0.36)
    card(s, cx, 2.14, cw3, 4.32)
    px, pw2 = cx + 0.32, cw3 - 0.64
    txt(s, px, 2.50, pw2, 0.26, num, size=10.5, bold=True, color=BLUE, tracking=140)
    txt(s, px, 2.82, pw2, 0.34, t, size=18, bold=True, color=INK)
    txt(s, px, 3.28, pw2, 0.6, lead, size=11, color=MUTED, line=1.38)
    hline(s, px, 4.02, 0.62, BLUE, 1.2)
    bullets(s, px, 4.24, pw2, bul, size=10.5, gap=0.18, indent=0.28)
footer(s, n)

# ================================================================ 07 SECTORS
s = new(); n = page()
header(s, "Sector Structure", "Four Sectors. One Company Each.")
SEC = [("Technology", "Software, semis, platforms, and the AI capex cycle."),
       ("Healthcare", "Pharma, devices, payors, and the GLP-1 reordering of the industry."),
       ("Energy", "Producers, refiners, utilities, and the power demand story."),
       ("Financial Services", "Banks, insurers, asset managers, and the rate cycle.")]
cw4 = (CW - 3 * 0.30) / 4
for i, (t, d) in enumerate(SEC):
    cx = M + i * (cw4 + 0.30)
    card(s, cx, 2.14, cw4, 2.56)
    px, pw2 = cx + 0.28, cw4 - 0.56
    txt(s, px, 2.48, pw2, 0.24, f"SECTOR {i+1:02d}", size=8, bold=True, color=BLUE, tracking=180)
    txt(s, px, 2.78, pw2, 0.62, t, size=17, bold=True, color=INK, line=1.12)
    txt(s, px, 3.52, pw2, 0.72, d, size=10.5, color=MUTED, line=1.35)
    hline(s, px, 4.24, pw2, RULE)
    txt(s, px, 4.36, pw2, 0.24, "1 SENIOR  ·  2–4 ANALYSTS", size=8.5, bold=True,
        color=BLUE, tracking=120)
rect(s, M, 5.00, CW, 1.60, fill=NAVY)
rect(s, M, 5.00, 0.045, 1.60, fill=BLUE_L)
txt(s, M + 0.36, 5.26, CW - 0.72, 0.30, "HOW YOU GET PLACED", size=9, bold=True,
    color=BLUE_L, tracking=220)
txt(s, M + 0.36, 5.62, CW - 0.72, 0.80,
    "You rank your sector preferences on the analyst application. We place for interest first and "
    "balance second, so teams stay small enough that nobody hides. Sectors flex with membership — "
    "if enough of you want a fifth, we'll open one.",
    size=12.5, color=MUTE_D, line=1.42)
footer(s, n)

# ================================================================ 08 ERAP PIPELINE
s = new(); n = page()
header(s, "Equity Research Analyst Program", "From Application to Pitch")
STEPS = [
    ("01", "Apply", "Submit the analyst application and rank your sectors. No prior finance experience required — the program is built to be accessible and still hard."),
    ("02", "Interview", "A conversation, not a technical grilling. We're testing interest, curiosity, and whether you'll show up. Senior Sector Analyst interviews run in the first two to three weeks."),
    ("03", "Get Placed", "You're assigned to a sector team — two to four analysts under one Senior Sector Analyst who leads, teaches, and researches alongside you."),
    ("04", "Research", "Your team picks one company in week one, splits the work, and builds the thesis together across the semester."),
    ("05", "Pitch", "Three checkpoints, then a formal stock pitch to the general body — with live Q&A from the room."),
]
cw5 = (CW - 4 * 0.24) / 5
for i, (num, t, d) in enumerate(STEPS):
    cx = M + i * (cw5 + 0.24)
    last = (i == 4)
    card(s, cx, 2.14, cw5, 3.16, fill=(NAVY if last else WHITE))
    if last: rect(s, cx, 2.14, cw5, 0.035, fill=BLUE_L)
    px, pw2 = cx + 0.26, cw5 - 0.52
    txt(s, px, 2.48, pw2, 0.42, num, size=26, bold=True,
        color=(BLUE_L if last else RGBColor(0xC6, 0xD1, 0xDA)))
    txt(s, px, 3.00, pw2, 0.30, t, size=15.5, bold=True, color=(WHITE if last else INK))
    hline(s, px, 3.40, 0.5, (BLUE_L if last else BLUE), 1.2)
    txt(s, px, 3.58, pw2, 1.7, d, size=10, color=(MUTE_D if last else MUTED), line=1.42)
    if not last:
        txt(s, cx + cw5 + 0.02, 3.62, 0.2, 0.24, "›", size=15,
            color=RGBColor(0xB7, 0xC0, 0xC8), align=PP_ALIGN.CENTER)
hline(s, M, 5.62, CW, RULE)
txt(s, M, 5.82, CW, 0.60,
    "Two to four analysts per sector. One company per sector. One semester to make the case.",
    size=13.5, bold=True, color=INK)
txt(s, M, 6.20, CW, 0.30,
    "Applications and deadlines are posted in the GroupMe — if you want to lead a sector, move in the first two weeks.",
    size=11, color=MUTED)
footer(s, n)

# ================================================================ 09 TWO ROLES
s = new(); n = page()
header(s, "Roles", "Two Seats, One Team")
ROLES = [
    ("Senior Sector Analyst", "Selected by application and interview",
     ["Leads a sector team through the full semester-long research process",
      "Picks the company with the team in the first week of sector engagement",
      "Owns thesis structure, analytical rigor, and progress against the checkpoints",
      "Teaches — an advanced contributor who researches, not a manager who delegates",
      "Prior equity research experience strongly encouraged, but not required"]),
    ("Equity Research Analyst", "Open to every member",
     ["The core of every sector team — this is where almost everyone starts",
      "No prior finance or research experience required",
      "Researches industry trends and the financial and qualitative story",
      "Owns a piece of the thesis and is expected to defend it",
      "Builds toward the final group stock pitch presentation"]),
]
cw2 = (CW - 0.44) / 2
for i, (t, sub, bul) in enumerate(ROLES):
    cx = M + i * (cw2 + 0.44)
    dark = (i == 0)
    card(s, cx, 2.14, cw2, 4.32, fill=(NAVY if dark else WHITE))
    if dark: rect(s, cx, 2.14, cw2, 0.035, fill=BLUE_L)
    px, pw2 = cx + 0.36, cw2 - 0.72
    txt(s, px, 2.52, pw2, 0.34, t, size=21, bold=True, color=(WHITE if dark else INK))
    txt(s, px, 2.94, pw2, 0.26, sub.upper(), size=8.5, bold=True,
        color=(BLUE_L if dark else BLUE), tracking=180)
    hline(s, px, 3.32, pw2, (RULE_D if dark else RULE))
    bullets(s, px, 3.52, pw2, bul, size=11.5, gap=0.16,
            color=(MUTE_D if dark else INK), dash=(BLUE_L if dark else BLUE))
footer(s, n)

# ================================================================ 10 CHECKPOINTS
s = new(); n = page()
header(s, "Research Process", "One Pitch, Built in Three Stages")
CP = [
    ("OCT 7", "First Review", "Company, industry, and initial thesis direction.",
     "Why this company. What the business actually does. Where the market disagrees with you."),
    ("NOV 5", "Midpoint", "Catalysts, risks, and introductory valuation work.",
     "What moves the stock. What breaks the thesis. A first pass at what it's worth."),
    ("DEC 3", "Final Pitch", "Complete recommendation, valuation, and live Q&A.",
     "The full case, presented to the general body — and defended under questions."),
]
hline(s, M + 0.16, 2.62, CW - 0.32, RULE, 1.0)
cw3 = (CW - 2 * 0.36) / 3
for i, (date, t, lead, detail) in enumerate(CP):
    cx = M + i * (cw3 + 0.36)
    rect(s, cx + cw3 / 2 - 0.075, 2.545, 0.15, 0.15, fill=BLUE, shape=MSO_SHAPE.OVAL)
    txt(s, cx, 2.14, cw3, 0.30, date, size=13, bold=True, color=BLUE,
        align=PP_ALIGN.CENTER, tracking=180)
    card(s, cx, 2.96, cw3, 2.86, accent=False)
    rect(s, cx, 2.96, cw3, 0.035, fill=BLUE)
    px, pw2 = cx + 0.32, cw3 - 0.64
    txt(s, px, 3.30, pw2, 0.26, f"CHECKPOINT {['ONE','TWO','THREE'][i]}", size=8,
        bold=True, color=MUTED, tracking=180)
    txt(s, px, 3.60, pw2, 0.34, t, size=20, bold=True, color=INK)
    txt(s, px, 4.06, pw2, 0.58, lead, size=11.5, color=INK, line=1.38)
    hline(s, px, 4.82, 0.62, BLUE, 1.2)
    txt(s, px, 5.00, pw2, 0.86, detail, size=10.5, color=MUTED, line=1.4)
rect(s, M, 6.06, CW, 0.52, fill=NAVY)
txt(s, M + 0.32, 6.20, CW - 0.64, 0.26,
    "Not formally graded — evaluated by the E-Board and the room. Structured questions follow every pitch.",
    size=11, color=MUTE_D)
footer(s, n)

# ================================================================ 11 EXPECTATIONS
s = new(); n = page()
header(s, "Analyst Expectations", "What We Need From Every Analyst")
EXP = [
    ("Reliability", "The floor, not the bar.",
     ["Show up consistently — GBMs and sector meetings",
      "Meet your team's deadlines, not just the E-Board's",
      "Answer your Senior Analyst",
      "Ask questions early, not the night before"]),
    ("Ownership", "Be a contributor, not an attendee.",
     ["Contribute — don't observe",
      "Understand the whole pitch, not only your slide",
      "Take feedback without defending",
      "Be ready to present and answer for it"]),
    ("Rigor", "This is where credibility comes from.",
     ["Use credible sources — filings, transcripts, primary data",
      "State your assumptions out loud",
      "Say \"I don't know\" instead of guessing",
      "Every number traces back to something real"]),
]
cw3 = (CW - 2 * 0.36) / 3
for i, (t, lead, bul) in enumerate(EXP):
    cx = M + i * (cw3 + 0.36)
    card(s, cx, 2.14, cw3, 3.62)
    px, pw2 = cx + 0.32, cw3 - 0.64
    txt(s, px, 2.50, pw2, 0.34, t, size=20, bold=True, color=INK)
    txt(s, px, 2.94, pw2, 0.26, lead, size=10.5, italic=True, color=BLUE)
    hline(s, px, 3.30, pw2, RULE)
    bullets(s, px, 3.50, pw2, bul, size=11, gap=0.15)
rect(s, M, 5.88, CW, 0.72, fill=NAVY)
rect(s, M, 5.88, 0.045, 0.72, fill=BLUE_L)
txt(s, M + 0.36, 6.02, CW - 0.72, 0.26, "THE REAL COMMITMENT", size=8.5, bold=True,
    color=BLUE_L, tracking=200)
txt(s, M + 0.36, 6.28, CW - 0.72, 0.26,
    "One general body meeting. One sector meeting. Independent research in between. Consistency beats intensity.",
    size=12, color=WHITE)
footer(s, n)

# ================================================================ 12 SMIF
s = new(dark=True); n = page()
rect(s, 0, 0, 0.16, H, fill=BLUE)
logo(s, dark=True)

HEAD12 = ("The best pitch doesn't end with applause.\n"
          "It ends in the portfolio.")
BODY12 = ("With approval from the Executive Board and faculty, exceptional stock pitches are "
          "promoted to the Student Managed Investment Fund — where the company you researched "
          "may actually be added to the fund. That is the difference between a class project "
          "and a real recommendation.")

X12, W12 = M + 0.10, 11.0
HD_SZ, BD_SZ = 33.0, 13.5
hd_h = text_h(HEAD12, W12, HD_SZ, 1.14, bold=True)
bd_h = text_h(BODY12, 10.0, BD_SZ, 1.50)

txt(s, X12, 1.30, 10.0, 0.26, "WHERE THE BEST WORK GOES", size=9.5, bold=True,
    color=BLUE_L, tracking=280)
hline(s, X12, 1.66, 1.35, BLUE_L, 1.5)
txt(s, X12, 1.94, W12, hd_h + 0.10, HEAD12, size=HD_SZ, bold=True, color=WHITE, line=1.14)

y_body = 1.94 + hd_h + 0.30
txt(s, X12, y_body, 10.0, bd_h + 0.10, BODY12, size=BD_SZ, color=MUTE_D, line=1.50)

FLOW = [("Pitched", "by a student sector team"),
        ("Reviewed", "by the E-Board and faculty"),
        ("Held", "in the Student Managed Investment Fund")]
pw = (CW - 2 * 0.34) / 3
fh = 1.40
fy = y_body + bd_h + 0.52
for i, (a, b) in enumerate(FLOW):
    px = M + i * (pw + 0.34)
    card(s, px, fy, pw, fh, dark=True)
    txt(s, px + 0.30, fy + 0.32, pw - 0.6, 0.32, a, size=17, bold=True, color=WHITE)
    txt(s, px + 0.30, fy + 0.74, pw - 0.6, 0.5, b, size=10.5, color=MUTE_D, line=1.34)
    if i < 2:
        txt(s, px + pw + 0.05, fy + 0.58, 0.24, 0.26, "›", size=16, color=BLUE_L,
            align=PP_ALIGN.CENTER)

assert y_body + bd_h < fy, "slide 12 body text runs into the flow cards"
assert fy + fh < FOOT_Y - 0.16, "slide 12 flow cards cross the footer rule"
footer(s, n, dark=True)

# ================================================================ 13 SPRING TRACKS
s = new(); n = page()
header(s, "What's Next  —  Spring 2027", "Equity Research Is the Foundation")
txt(s, M, 2.16, 4.30, 0.28, "WHY WE START HERE", size=9, bold=True, color=BLUE, tracking=220)
block(s, M, 2.52, 4.30, 3.6, [
    dict(text="Equity research teaches the one skill every finance seat is built on: take a "
              "business apart, form a view, and defend it with evidence.", size=13, color=INK,
         line=1.48, space_after=14),
    dict(text="Once you can do that, the rest of the Street opens up. Next semester we widen "
              "the track — the same sector teams and the same standard, pointed at the other "
              "ways capital actually moves.", size=13, color=MUTED, line=1.48),
])
rect(s, M, 5.62, 4.30, 0.88, fill=NAVY)
rect(s, M, 5.62, 0.045, 0.88, fill=BLUE_L)
txt(s, M + 0.30, 5.78, 3.7, 0.5, "The foundation, not the ceiling.\nSame standard, wider aperture.", size=13.5,
    bold=True, color=WHITE, line=1.3)

TRACKS = [
    ("Mergers & Acquisitions", "How deals get valued, financed, and fought over — and what a banker actually does at 2 a.m."),
    ("Sales & Trading", "Markets, risk, and the discipline of making a price when you have to."),
    ("Leveraged Finance", "Debt as the engine: structuring, covenants, and credit that has to survive a cycle."),
    ("Private Credit", "The fastest-growing corner of the buyside, and why it took the banks' lunch."),
    ("Private Equity", "Buy it, build it, sell it. The LBO in practice, not on a whiteboard."),
]
TX = M + 4.30 + 0.50
TW = CW - 4.30 - 0.50
txt(s, TX, 2.16, TW, 0.28, "SPRING 2027 — THE WIDER TRACK", size=9, bold=True,
    color=BLUE, tracking=220)
ty = 2.46
for i, (t, d) in enumerate(TRACKS):
    rect(s, TX, ty, TW, 0.68, fill=WHITE, line=RGBColor(0xE2, 0xE5, 0xE9))
    rect(s, TX, ty, 0.04, 0.68, fill=BLUE)
    txt(s, TX + 0.28, ty + 0.11, 2.9, 0.26, t, size=13.5, bold=True, color=INK)
    txt(s, TX + 0.28, ty + 0.39, TW - 0.56, 0.26, d, size=10.5, color=MUTED)
    ty += 0.68 + 0.16
footer(s, n)

# ================================================================ 14 SPEAKERS
s = new(); n = page()
header(s, "Speaker Series", "Who We're Working On Bringing to Campus")
rect(s, M, 2.14, CW, 1.86, fill=NAVY)
rect(s, M, 2.14, 0.045, 1.86, fill=BLUE_L)
txt(s, M + 0.40, 2.44, CW - 0.80, 0.44,
    "Conversations with the firms you're actually trying to work for.", size=25,
    bold=True, color=WHITE)
txt(s, M + 0.40, 3.02, CW - 0.80, 0.72,
    "We're building a speaker slate for this year with bulge-bracket banking, top-tier consulting, "
    "and buyside firms. Nothing below is confirmed yet — when a date locks, it goes to the GroupMe first.",
    size=12, color=MUTE_D, line=1.42)
FIRMS = ["J.P. Morgan", "Goldman Sachs", "McKinsey & Company", "And more to come"]
fw = (CW - 3 * 0.26) / 4
for i, f in enumerate(FIRMS):
    fx = M + i * (fw + 0.26)
    last = (i == 3)
    rect(s, fx, 4.24, fw, 1.02, fill=WHITE,
         line=(RULE if last else RGBColor(0xE2, 0xE5, 0xE9)))
    if not last: rect(s, fx, 4.24, fw, 0.035, fill=BLUE)
    txt(s, fx + 0.2, 4.62, fw - 0.4, 0.32, f, size=15 if not last else 13,
        bold=True, color=(INK if not last else MUTED), align=PP_ALIGN.CENTER)
txt(s, M, 5.44, CW, 0.26, "IN THE WORKS  ·  NOT YET CONFIRMED  ·  STAY TUNED", size=9,
    bold=True, color=BLUE, tracking=240, align=PP_ALIGN.CENTER)
hline(s, M, 5.86, CW, RULE)
txt(s, M, 6.02, CW, 0.26, "ALREADY ON THE CALENDAR", size=8.5, bold=True, color=MUTED,
    tracking=200)
txt(s, M, 6.30, CW, 0.40,
    "Hank D'Alessandro (Sept 17)   ·   Prudential Networking Night (Sept 23)   ·   "
    "EY Recruiter Event with ALPFA (Sept 24)   ·   The Hall Street Exchange alumni evening",
    size=11.5, color=INK)
footer(s, n)

# ================================================================ 15 SEPTEMBER
s = new(); n = page()
header(s, "Semester at a Glance", "September Outlook")
CAL = [
    ("SEP 16", "Resume / LinkedIn Workshop", "The Trading Room", "Time TBD", False),
    ("SEP 17", "Intro to Careers: Finance — Hank D'Alessandro", "Walsh Library", "", True),
    ("SEP 17", "GBM: How to Research & Network", "A&S 109", "5:30 PM", False),
    ("SEP 23", "Prudential Networking Event", "JH Atrium", "5:30 – 7:30 PM", False),
    ("SEP 24", "Careers Summit", "Bethany Hall", "10:30 AM – 3:30 PM", True),
    ("SEP 24", "EY Recruiter Event — co-sponsored with ALPFA", "The Trading Room", "4:00 PM", False),
]
ry = 2.14
RH = 0.62
for date, title, loc, when, ext in CAL:
    rect(s, M, ry, CW, RH, fill=WHITE, line=RGBColor(0xE4, 0xE7, 0xEA))
    rect(s, M, ry, 1.12, RH, fill=(RGBColor(0xE7, 0xEC, 0xF0) if ext else NAVY))
    txt(s, M, ry + 0.20, 1.12, 0.26, date, size=11, bold=True,
        color=(MUTED if ext else WHITE), align=PP_ALIGN.CENTER, tracking=80)
    txt(s, M + 1.36, ry + 0.11, 6.5, 0.28, title, size=13, bold=True,
        color=(MUTED if ext else INK))
    txt(s, M + 1.36, ry + 0.37, 6.5, 0.24, loc, size=10, color=MUTED)
    txt(s, W - M - 2.6, ry + 0.20, 2.3, 0.26, when, size=11.5, bold=True,
        color=(MUTED if ext else BLUE), align=PP_ALIGN.RIGHT)
    ry += RH + 0.10
txt(s, M, 6.48, CW, 0.28,
    "Shaded rows are not Hall Street Fund events — they're still worth your time.",
    size=10, italic=True, color=MUTED)
footer(s, n)

# ================================================================ 16 HOW TO JOIN
s = new(); n = page()
header(s, "Next Steps", "How to Join")
JOIN = [
    ("01", "Join the GroupMe", "Scan the code on the last slide. Every deadline, room change, and application link goes there first."),
    ("02", "Submit the analyst application", "Rank your sector preferences. No prior finance experience required. The link drops in the GroupMe."),
    ("03", "Show up to the next GBM", "Sept 17 · 5:30 PM · A&S 109 — How to Research & Network."),
]
cw3 = (CW - 2 * 0.36) / 3
# heights measured, not assumed: card 02's heading wraps to two lines and used to be
# struck through by a rule sitting at a literal y, then to push its body off the card.
_jt_h = max(text_h(t, cw3 - 0.64, 17, 1.2, bold=True) for _, t, _ in JOIN)
_jb_h = max(text_h(d, cw3 - 0.64, 11, 1.4) for _, _, d in JOIN)
_j_rule = 3.04 + _jt_h + 0.14
_j_body = 3.04 + _jt_h + 0.32
_j_card_h = (_j_body + _jb_h + 0.24) - 2.14
for i, (num, t, d) in enumerate(JOIN):
    cx = M + i * (cw3 + 0.36)
    card(s, cx, 2.14, cw3, _j_card_h)
    px, pw2 = cx + 0.32, cw3 - 0.64
    txt(s, px, 2.48, pw2, 0.44, num, size=28, bold=True, color=RGBColor(0xC6, 0xD1, 0xDA))
    txt(s, px, 3.04, pw2, _jt_h + 0.06, t, size=17, bold=True, color=INK, line=1.2)
    hline(s, px, _j_rule, 0.6, BLUE, 1.2)
    txt(s, px, _j_body, pw2, _jb_h + 0.06, d, size=11, color=MUTED, line=1.4)
assert 2.14 + _j_card_h < 4.94, "slide 16 cards run into the sector-lead block"
rect(s, M, 4.94, CW, 1.62, fill=NAVY)
rect(s, M, 4.94, 0.045, 1.62, fill=BLUE_L)
txt(s, M + 0.40, 5.22, CW - 0.80, 0.30, "IF YOU WANT TO LEAD A SECTOR", size=9, bold=True,
    color=BLUE_L, tracking=220)
txt(s, M + 0.40, 5.56, CW - 0.80, 0.80,
    "Senior Sector Analyst applications and interviews run inside the first two to three weeks of the "
    "semester. It's competitive, prior research experience isn't required, and it's the fastest way to "
    "learn this material — you'll be teaching it. Don't wait for the reminder.",
    size=12.5, color=MUTE_D, line=1.45)
footer(s, n)

# ================================================================ 17 GTC DIVIDER
s = new(dark=True); n = page()
rect(s, 0, 0, 0.16, H, fill=BLUE)
s.shapes.add_picture(LOGO_N, Inches(M + 0.10), Inches(1.30), width=Inches(1.60))
hline(s, M + 0.10, 3.30, 1.35, BLUE_L, 1.5)
block(s, M + 0.10, 3.56, 9.6, 2.2, [
    dict(text="Guess the Company", size=52, bold=True, color=WHITE, line=1.0, space_after=16),
    dict(text="Three clues per company. They get easier. Shout it out — the earlier you get it, "
              "the more it counts.", size=15, color=MUTE_D, line=1.45),
])
txt(s, M + 0.10, 6.30, 11.0, 0.26, "FOUR COMPANIES  ·  THREE CLUES EACH  ·  NO PHONES",
    size=9, bold=True, color=MUTE_D, tracking=220)
footer(s, n, dark=True)

# ---------------------------------------------------------------- GTC pages
def clue_slide(idx, clues):
    s = new(); n = page()
    header(s, "Guess the Company", f"Company #{idx}")
    cw3 = (CW - 2 * 0.36) / 3
    for i, c in enumerate(clues):
        cx = M + i * (cw3 + 0.36)
        card(s, cx, 2.24, cw3, 3.50)
        px, pw2 = cx + 0.34, cw3 - 0.68
        txt(s, px, 2.62, pw2, 0.26, f"CLUE {i+1:02d}", size=8.5, bold=True, color=BLUE,
            tracking=200)
        hline(s, px, 3.00, 0.6, BLUE, 1.2)
        txt(s, px, 3.24, pw2, 2.2, c, size=14, color=INK, line=1.5)
    txt(s, M, 6.06, CW, 0.30, "HARDEST FIRST  ·  EASIEST LAST", size=9, bold=True,
        color=MUTED, tracking=220, align=PP_ALIGN.CENTER)
    footer(s, n)

def reveal_slide(key, name, ticker, takeaway, box_w=4.6, box_h=1.95):
    s = new(); n = page()
    logo(s)
    txt(s, M, 0.62, 6.0, 0.26, "THE ANSWER", size=9.5, bold=True, color=BLUE, tracking=280)
    rect(s, M, 1.36, CW, 3.20, fill=WHITE, line=RGBColor(0xE4, 0xE7, 0xEA))
    path, ar = LOGOS[key]
    lw = min(box_w, box_h * ar); lh = lw / ar
    pic = s.shapes.add_picture(path, Inches(0), Inches(0), width=Inches(lw))
    pic.left = Emu(int(Inches(W / 2).emu - pic.width / 2))
    pic.top  = Emu(int(Inches(1.36 + 3.20 / 2).emu - pic.height / 2))
    txt(s, M, 4.86, CW, 0.46, name, size=32, bold=True, color=INK, align=PP_ALIGN.CENTER)
    txt(s, M, 5.40, CW, 0.28, ticker, size=11, bold=True, color=BLUE,
        align=PP_ALIGN.CENTER, tracking=200)
    hline(s, W / 2 - 0.6, 5.84, 1.2, RULE)
    txt(s, M + 1.6, 6.06, CW - 3.2, 0.56, takeaway, size=13, color=MUTED,
        align=PP_ALIGN.CENTER, line=1.4, italic=True)
    footer(s, n)

clue_slide(1, [
    "This company releases monthly sales updates, so investors receive performance data far more "
    "frequently than they do from most public companies.",
    "A significant portion of its operating profit comes from recurring membership fees rather "
    "than from the products on its shelves.",
    "It is known for warehouse stores — and for a $1.50 hot dog-and-soda combo it has refused "
    "to reprice in four decades.",
])
reveal_slide("costco", "Costco Wholesale", "COST  ·  NASDAQ",
             "Membership economics: the fee is the profit, the merchandise is the traffic.")

clue_slide(2, [
    "Its stock often reacts sharply to quarterly delivery figures, which investors treat as an "
    "early read on revenue and demand.",
    "Its operations span electric vehicles, battery storage, solar energy, and charging "
    "infrastructure.",
    "Led by Elon Musk, it produces the Model 3, Model Y, and Cybertruck.",
])
reveal_slide("tesla", "Tesla", "TSLA  ·  NASDAQ",
             "One operating metric can move an entire equity story.", 4.6, 1.85)

clue_slide(3, [
    "Investors treat this company's earnings as a read on the entire banking industry — and on "
    "the health of the U.S. economy.",
    "Its present form resulted from the 2000 merger of two historic financial institutions.",
    "Led by Jamie Dimon, it is the largest U.S. bank by total assets.",
])
reveal_slide("jpm", "JPMorgan Chase", "JPM  ·  NYSE",
             "Earnings season starts here — which is why the read-through matters more than the print.")

clue_slide(4, [
    "Two products accounted for roughly 65% of this company's revenue in the first half of 2026 — "
    "a striking dependence on a single therapeutic market.",
    "This Indianapolis-based pharmaceutical company has historically been one of the world's "
    "major producers of insulin.",
    "It manufactures the blockbuster GLP-1 drugs Mounjaro and Zepbound.",
])
reveal_slide("lilly", "Eli Lilly and Company", "LLY  ·  NYSE",
             "Concentration cuts both ways: it is the growth story and the risk section.")

# ================================================================ CLOSING
s = new(dark=True); n = page()
rect(s, 0, 0, 0.16, H, fill=BLUE)
s.shapes.add_picture(LOGO_N, Inches(M + 0.10), Inches(0.90), width=Inches(1.85))
hline(s, M + 0.10, 2.68, 1.35, BLUE_L, 1.5)
block(s, M + 0.10, 2.94, 6.2, 2.2, [
    dict(text="Join the GroupMe.", size=46, bold=True, color=WHITE, line=1.05, space_after=16),
    dict(text="Every deadline, room change, and application link lands there before it lands "
              "anywhere else.", size=14, color=MUTE_D, line=1.45),
])
hline(s, M + 0.10, 5.06, 6.2, RULE_D)
block(s, M + 0.10, 5.28, 6.2, 1.3, [
    dict(text="NEXT GENERAL BODY MEETING", size=8.5, bold=True, color=BLUE_L,
         tracking=200, space_after=6),
    dict(text="Sept 17  ·  5:30 PM  ·  A&S 109", size=16, bold=True, color=WHITE, space_after=12),
    dict(text="Instagram @hallstreetfund        LinkedIn  Hall Street Fund", size=11,
         color=MUTE_D),
])
qw = 2.90
_qx = W - M - (qw + 0.60)                 # plate right edge sits on the margin, not past it
rect(s, _qx, 2.16, qw + 0.60, qw + 0.60, fill=WHITE)
s.shapes.add_picture(QR, Inches(_qx + 0.30), Inches(2.46), width=Inches(qw))
txt(s, _qx, 5.86, qw + 0.60, 0.28, "SCAN TO JOIN", size=9, bold=True,
    color=MUTE_D, tracking=240, align=PP_ALIGN.CENTER)
# typed fallback: a QR is unusable from a printout, a shared PDF, or the back of the room
txt(s, _qx, 6.18, qw + 0.60, 0.24,
    "groupme.com/join_group/117087805/YcXFR9Bf", size=8.5, color=MUTE_D,
    align=PP_ALIGN.CENTER)
footer(s, n, dark=True)

cp = prs.core_properties
cp.title    = "Welcome to Hall Street Fund — First General Body Meeting"
cp.author   = "Hall Street Fund — Seton Hall University"
cp.last_modified_by = "Hall Street Fund"
cp.comments = "Hall Street Fund E-Board, 2026-2027."
cp.category = "Presentation"
cp.keywords = "Hall Street Fund; Seton Hall; Stillman; equity research; SMIF"

prs.save(OUT)
print("saved:", OUT, "slides:", len(prs.slides.__iter__.__self__._sldIdLst))
