# -*- coding: utf-8 -*-
"""HSF design system -- the shared visual language behind every Hall Street Fund deck.

Extracted from the Fall 2026 GBM intro deck (`decks/gbm_intro_REFERENCE.py`) so a second
template type can inherit the same palette, type scale, grid and measurement helpers
instead of re-deriving them. Nothing in here is deck-specific.

Palette, grid and measurement are FROZEN. A new template type extends this module with
new archetypes (see `workshop.py`); it does not fork the palette.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets")

# ---------------------------------------------------------------- palette
NAVY = RGBColor(0x1D, 0x2C, 0x3C)
NAVY_2 = RGBColor(0x27, 0x3A, 0x4D)   # raised panel on navy
NAVY_3 = RGBColor(0x16, 0x22, 0x2E)   # recessed panel on navy
BLUE = RGBColor(0x32, 0x6E, 0x8F)
BLUE_L = RGBColor(0x7F, 0xA9, 0xC4)   # accent on navy
BLUE_P = RGBColor(0xE9, 0xEF, 0xF4)   # blue tint on paper
PAPER = RGBColor(0xF1, 0xF1, 0xF3)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x16, 0x20, 0x2B)
MUTED = RGBColor(0x5B, 0x66, 0x72)
MUTE_D = RGBColor(0x9F, 0xAD, 0xB9)   # muted on navy
RULE = RGBColor(0xD3, 0xD7, 0xDC)
RULE_D = RGBColor(0x3A, 0x4C, 0x5F)
HAIR = RGBColor(0xE2, 0xE5, 0xE9)     # card border on paper
GHOST = RGBColor(0x24, 0x35, 0x47)    # oversized numeral on navy
WARN = RGBColor(0x9E, 0x4B, 0x3E)     # the one non-navy accent: "don't" / risk
WARN_P = RGBColor(0xF4, 0xEC, 0xEA)   # warn tint on paper
FONT = "Arial"

# ---------------------------------------------------------------- grid
W, H = 13.333, 7.5
M = 0.72
CW = W - 2 * M
FOOT_Y = 6.90

LOGO_P = os.path.join(ASSET, "logo_paper.png")
LOGO_N = os.path.join(ASSET, "logo_navy.png")
# Transparent mark, recovered by prep_logo.py. Composites on ANY field --
# the flattened pair above each carry their own background baked in.
LOGO_A = os.path.join(ASSET, "logo_alpha.png")


def deck():
    """A blank 16:9 presentation at the HSF canvas size."""
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    return prs


# ---------------------------------------------------------------- text
SMART_Q = True


def smart(text):
    """Typewriter punctuation -> typographic, applied where runs are written."""
    if not SMART_Q or not text:
        return text
    out, in_dq = [], False
    for ch in text:
        if ch == "'":
            out.append(u"\u2019")
        elif ch == '"':
            out.append(u"\u201c" if not in_dq else u"\u201d")
            in_dq = not in_dq
        else:
            out.append(ch)
    return "".join(out)


def spc(run, val):
    """Character spacing in 1/100 pt."""
    run.font._rPr.set('spc', str(int(val)))


def txt(slide, x, y, w, h, text, size=12.5, bold=False, color=INK,
        align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.2, tracking=0,
        italic=False, font=FONT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, ln in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line
        r = p.add_run()
        r.text = smart(ln)
        f = r.font
        f.name = font
        f.size = Pt(size)
        f.bold = bold
        f.italic = italic
        f.color.rgb = color
        if tracking:
            spc(r, tracking)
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
        if d.get("space_after"):
            p.space_after = Pt(d["space_after"])
        if d.get("space_before"):
            p.space_before = Pt(d["space_before"])
        r = p.add_run()
        r.text = smart(d["text"])
        f = r.font
        f.name = d.get("font", FONT)
        f.size = Pt(d.get("size", 12.5))
        f.bold = d.get("bold", False)
        f.italic = d.get("italic", False)
        f.color.rgb = d.get("color", INK)
        if d.get("tracking"):
            spc(r, d["tracking"])
    return tb


# ---------------------------------------------------------------- shapes
def rect(slide, x, y, w, h, fill=None, line=None, lw=0.75, shape=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(lw)
    s.shadow.inherit = False
    if s.has_text_frame:
        s.text_frame.word_wrap = True
    return s


def hline(slide, x, y, w, color=RULE, lw=0.75):
    return rect(slide, x, y, w, 0.014, fill=color)


def vline(slide, x, y, h, color=RULE):
    return rect(slide, x, y, 0.014, h, fill=color)


def card(slide, x, y, w, h, dark=False, accent=True, fill=None):
    f = fill if fill else (NAVY_2 if dark else WHITE)
    ln = RULE_D if dark else HAIR
    s = rect(slide, x, y, w, h, fill=f, line=ln, lw=0.75)
    if accent:
        rect(slide, x, y, w, 0.035, fill=(BLUE_L if dark else BLUE))
    return s


# ---------------------------------------------------------------- presenter notes
NOTE_SIZE = 12.5


def notes(slide, text, size=NOTE_SIZE):
    """Write the talk track into a slide's notes page.

    Presenter view is the only surface in the deck the room never sees, so it is the
    only place the actual teaching lives -- what to say, what to ask, when to stop.
    A deck without it is a file; a deck with it is a session someone else could run.

    Plain paragraphs, one font, no layout: presenter view reflows it anyway, and
    anything fancier just gets harder to read at a glance under lights. A blank line
    in `text` stays blank, which is what makes the block scannable.

    Notes live on `slide.notes_slide`, a separate part from the slide itself -- they
    add nothing to the canvas and audit.py does not see them.
    """
    tf = slide.notes_slide.notes_text_frame
    tf.clear()
    # smart() the whole block BEFORE splitting: its open/close quote state is per call,
    # so quoting line by line would open a quotation on one line and open it again on
    # the line that should close it.
    lines = smart(str(text)).strip("\n").split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run()
        r.text = ln.rstrip()
        r.font.size = Pt(size)
        r.font.name = FONT
    return slide


def logo(slide, x=None, y=0.50, w=1.02, dark=False):
    if x is None:
        x = W - M - w
    slide.shapes.add_picture(LOGO_N if dark else LOGO_P,
                             Inches(x), Inches(y), width=Inches(w))


# ---------------------------------------------------------------- measurement
_FCACHE = {}
_K = 10  # px per pt, for measurement precision

# (pptx family name, bold, italic) -> the file PowerPoint will actually render.
# Measurement has to load the SAME file, or every wrap count is wrong: Segoe UI Light
# is ~8% narrower than Segoe UI Regular at the same point size.
_WF = r"C:\Windows\Fonts"
_FILES = {
    ("Arial", False, False): "arial.ttf",
    ("Arial", True, False): "arialbd.ttf",
    ("Arial", False, True): "ariali.ttf",
    ("Arial", True, True): "arialbi.ttf",
    ("Segoe UI", False, False): "segoeui.ttf",
    ("Segoe UI", True, False): "segoeuib.ttf",
    ("Segoe UI", False, True): "segoeuii.ttf",
    ("Segoe UI", True, True): "segoeuiz.ttf",
    ("Segoe UI Light", False, False): "segoeuil.ttf",
    ("Segoe UI Light", False, True): "seguili.ttf",
    ("Segoe UI Semilight", False, False): "segoeuisl.ttf",
    ("Segoe UI Semilight", False, True): "seguisli.ttf",
    ("Segoe UI Semibold", False, False): "seguisb.ttf",
    ("Segoe UI Semibold", False, True): "seguisbi.ttf",
    ("Segoe UI Black", False, False): "seguibl.ttf",
}


def _font(size, bold=False, italic=False, family=FONT):
    key = (family, round(size, 2), bold, italic)
    if key not in _FCACHE:
        f = (_FILES.get((family, bold, italic))
             or _FILES.get((family, False, italic))
             or _FILES.get((family, False, False))
             or _FILES[("Arial", bold, italic)])
        _FCACHE[key] = ImageFont.truetype(os.path.join(_WF, f), int(round(size * _K)))
    return _FCACHE[key]


def text_w(text, size, bold=False, italic=False, track=0, font=FONT):
    """Rendered single-line width in inches, character spacing included."""
    f = _font(size, bold, italic, font)
    tr = (track / 100.0) * _K
    s = smart(str(text))
    return (f.getlength(s) + tr * len(s)) / (72.0 * _K)


def wrap_lines(text, w_in, size, bold=False, italic=False, track=0, font=FONT):
    """Exact wrapped line count for Arial at `size` pt inside `w_in` inches.

    `track` is in 1/100 pt, matching spc(). Ignoring it silently under-measures every
    tracked label and lets the next block land on top of it -- the bug that cost the
    intro deck a rebuild round.
    """
    f = _font(size, bold, italic, font)
    limit = w_in * 72.0 * _K
    tr = (track / 100.0) * _K
    n = 0
    for para in str(text).split("\n"):
        words, cur, c = para.split(), "", 1
        for word in words:
            trial = word if not cur else cur + " " + word
            if f.getlength(smart(trial)) + tr * len(trial) <= limit or not cur:
                cur = trial
            else:
                c += 1
                cur = word
        n += c
    return max(1, n)


def text_h(text, w_in, size, line=1.2, bold=False, italic=False, track=0,
           font=FONT):
    """Rendered height in inches."""
    return wrap_lines(text, w_in, size, bold, italic, track, font) * size * line / 72.0


def fit(text, w_in, h_in, size, line=1.2, bold=False, italic=False, floor=7.5,
        step=0.25, font=FONT, track=0):
    """Largest size <= `size` whose wrapped text fits `h_in` inches. Returns the size."""
    s = size
    while s > floor and text_h(text, w_in, s, line, bold, italic, track, font) > h_in:
        s -= step
    return s


def fit_w(text, w_in, size, bold=False, italic=False, floor=7.5, step=0.5,
          font=FONT, track=0):
    """Largest size <= `size` at which `text` fits on ONE line inside `w_in`.

    Height-based fit() is the wrong tool for a display figure: a value that wraps still
    "fits" its box and then lands on the label underneath it. Anything that must stay on
    one line -- a stat value, a headline number -- sizes with this.
    """
    s = size
    while s > floor and text_w(text, s, bold, italic, track, font) > w_in:
        s -= step
    return s
