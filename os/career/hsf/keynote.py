# -*- coding: utf-8 -*-
"""HSF KEYNOTE template -- the Apple-design deck type.

The third HSF template. Where `workshop.py` teaches with structure (cards, rails,
tables), this one teaches with TYPE AND SPACE. It is Apple's design language applied
honestly to a fixed 16:9 slide, per the `apple-design` skill family.

WHAT THE SKILL ACTUALLY SAYS, AND WHAT IT CHANGED HERE
------------------------------------------------------
The failure mode the skill warns about first is not "not enough Apple" -- it is too
many effects. Every rule below is a thing this template DOES NOT DO.

* LIGHT BY DEFAULT.  apple.com marketing is #f5f5f7, not a dark hero. A dark-by-default
  deck reads as generic dark-SaaS. The HSF navy is kept -- but as INK, not as a field.
  Exactly ONE slide in a deck may go dark, and it has to earn it (`dark_moment`).
* ONE ACCENT.  systemBlue, and nothing else. No second accent, no warn-red, no tinted
  panels. The `WARN` colour that `workshop.py` uses for do/don't is deliberately absent.
* TYPE AND SPACE CARRY HIERARCHY.  Not boxes, not borders, not fills. There is no
  `card()` in this template. The one ruled surface (`spec`) uses hairlines only.
  Marketing scale: the headline is 5-6x the body, which is how priority reads before a
  word does.
* TRACKING IS INVERSE TO SIZE.  Display type gets NEGATIVE tracking (-0.03em) so it
  feels solid; small labels get positive tracking. Getting this backwards is the single
  most common violation of Apple's type system.
* WHITESPACE IS THE FEATURE.  Margins are 1.0in, not 0.72in. When a slide feels thin,
  the answer is fewer words, not another element.
* NO GLASS.  Apple uses glass on CHROME -- nav bars, sheets, sidebars. A slide has no
  chrome, so a glass panel here would be pure decoration. The restraint pass removes it.
* ONE IDEA PER SLIDE.  The marketing reveal cadence. This makes the deck LONGER and each
  slide simpler, which is the trade Apple makes every time.

THE FONT, HONESTLY
------------------
SF Pro is Apple's face and it is not on this machine, nor is it licensable as a drop-in.
The skill's own rule is "use the system font stack" -- so this uses the SYSTEM font of
the platform the deck is presented on: Segoe UI, which like SF is a humanist sans with a
full display range (Light / Semilight / Regular / Semibold / Bold / Black). That is the
faithful translation. Faking SF with Arial would not be.

A deck built with this template will substitute fonts if opened on a Mac. Present it
from Windows, or export the PDF.
"""
from pptx.util import Inches
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor

from pptx.util import Inches as _In

from hsftheme import (
    NAVY, W, H, ASSET, LOGO_A,
    deck, txt, block, rect, hline,
    text_h, text_w, fit, fit_w,
    notes as _notes,
)

# ---------------------------------------------------------------- palette
# Apple's marketing neutrals. INK is HSF navy rather than Apple's #1d1d1f -- near-black
# at this value, so it reads as Apple's ink while keeping the fund's hue. Ink is not an
# accent, so this does not break the one-accent rule.
BG = RGBColor(0xF5, 0xF5, 0xF7)      # apple.com marketing grey
SURF = RGBColor(0xFF, 0xFF, 0xFF)    # the rare elevated surface
INK = NAVY                           # #1D2C3C
INK2 = RGBColor(0x6E, 0x6E, 0x73)    # Apple secondary label
INK3 = RGBColor(0x8E, 0x8E, 0x93)    # tertiary
BLUE = RGBColor(0x00, 0x71, 0xE3)    # systemBlue, marketing -- THE ONLY ACCENT
HAIR = RGBColor(0xD2, 0xD2, 0xD7)    # Apple separator
DARK = RGBColor(0x1D, 0x2C, 0x3C)    # the one dark moment
D_INK = RGBColor(0xFF, 0xFF, 0xFF)
D_INK2 = RGBColor(0x98, 0xA4, 0xB0)
D_HAIR = RGBColor(0x37, 0x48, 0x5A)

# ---------------------------------------------------------------- type
# Segoe UI as the system face. Weight is carried by FAMILY NAME, not by bold=True --
# faux-bolding a light weight is the other half of the optical-size mistake.
LIGHT = "Segoe UI Light"
SEMIL = "Segoe UI Semilight"
REG = "Segoe UI"
SEMIB = "Segoe UI Semibold"
BOLD = "Segoe UI"        # with bold=True

# Marketing scale. Headline / body ~= 5-6x, per apple.com.
T_HERO = 132.0    # the single giant figure
T_DISP = 72.0     # the statement slide
T_TITLE = 46.0
T_HEAD = 30.0
T_LEDE = 21.0
T_BODY = 16.5
T_CAP = 12.5
T_EYE = 11.0

# Tracking in 1/100 pt. NEGATIVE on display, POSITIVE on small labels.
def trk(size, em):
    """Convert an em-based tracking value to python-pptx's 1/100 pt `spc`."""
    return int(round(size * em * 100))


TR_HERO = trk(T_HERO, -0.040)
TR_DISP = trk(T_DISP, -0.032)
TR_TITLE = trk(T_TITLE, -0.026)
TR_HEAD = trk(T_HEAD, -0.020)
TR_EYE = trk(T_EYE, 0.090)

# ---------------------------------------------------------------- grid
# 8-point grid. Generous margins -- whitespace is the feature.
PT8 = 8 / 72.0
M = 1.0                     # 72pt side margin
CW = W - 2 * M              # 11.333in column
TOP = 0.94
BASE = 6.56                 # nothing sits below this


def sp(n):
    """n steps of the 8pt grid, in inches."""
    return n * PT8


class Keynote(object):
    """An Apple-design deck. Owns the page counter and the one-dark-slide budget."""

    def __init__(self, title, series="Hall Street Fund", dark_budget=1):
        self.prs = deck()
        self.blank = self.prs.slide_layouts[6]
        self.title = title
        self.series = series
        self.n = 0
        self.dark_budget = dark_budget
        self.darks_used = 0

    # ------------------------------------------------------------ canvas
    def slide(self, dark=False):
        if dark:
            self.darks_used += 1
            if self.darks_used > self.dark_budget:
                raise ValueError(
                    "dark budget exceeded (%d). Apple defaults LIGHT; a dark slide is an "
                    "occasional deliberate moment, not a section style. Raise "
                    "dark_budget only if you can say why this one earns it."
                    % self.dark_budget)
        s = self.prs.slides.add_slide(self.blank)
        rect(s, 0, 0, W, H, fill=(DARK if dark else BG))
        return s

    def page(self):
        self.n += 1
        return self.n

    def notes(self, text, slide=None):
        """Talk track for a slide. Defaults to the one most recently added.

        Archetypes that build their own slide (title_slide, divider, closer) never
        hand one back, so keying off the last slide is what lets every slide type take
        notes the same way -- including from a single talk-track block at the end of a
        deck script, where the whole session reads as one document.
        """
        if slide is None:
            sl = list(self.prs.slides)
            if not sl:
                raise ValueError("notes() called before any slide was added")
            slide = sl[-1]
        return _notes(slide, text)

    def save(self, path):
        self.prs.save(path)
        return path

    # ------------------------------------------------------------ chrome
    def mark(self, slide, dark=False, num=True):
        """The quietest possible footer. Chrome defers to content: no rule, no logo,
        one line of tertiary text at the very bottom."""
        c = D_INK2 if dark else INK3
        txt(slide, M, 6.92, 7.0, 0.22, self.series, size=T_CAP - 2, color=c,
            font=REG, tracking=trk(T_CAP - 2, 0.04))
        if num:
            txt(slide, W - M - 2.0, 6.92, 2.0, 0.22, "%02d" % self.page(),
                size=T_CAP - 2, color=c, align=PP_ALIGN.RIGHT, font=REG)

    def eyebrow(self, slide, y, text, dark=False, accent=False):
        col = BLUE if accent else (D_INK2 if dark else INK2)
        txt(slide, M, y, CW, 0.24, text.upper(), size=T_EYE, color=col,
            font=SEMIB, tracking=TR_EYE)
        return y + sp(4)

    # ------------------------------------------------------------ archetypes
    def statement(self, text, sub=None, eyebrow=None, dark=False, accent_word=None):
        """THE SIGNATURE SLIDE. One idea, very large, on a calm field.

        A large tight-tracked headline on a quiet background out-Apples any amount of
        glass. `accent_word` puts systemBlue on ONE phrase -- use it at most once in a
        deck, or not at all.
        """
        s = self.slide(dark=dark)
        ink = D_INK if dark else INK
        y = TOP + sp(2)
        if eyebrow:
            y = self.eyebrow(s, y, eyebrow, dark=dark)

        # The headline and the sub compete for the same column. Size the headline
        # against what is left AFTER the sub, not against the whole slide -- sizing it
        # first is how a display line pushes its own subtitle off the canvas.
        sw = CW * 0.72
        size, sub_s = T_DISP, T_LEDE
        while True:
            h = text_h(text, CW, size, 1.06, font=LIGHT, track=trk(size, -0.032))
            sh = text_h(sub, sw, sub_s, 1.46, font=REG) if sub else 0.0
            end = y + sp(1) + h + (sp(5) + sh if sub else 0)
            if end <= BASE or size <= 30:
                break
            size -= 2.0
            if size <= 44 and sub_s > 16.0:
                sub_s -= 0.5
        if end > BASE:
            raise ValueError("statement() cannot fit: %r" % text[:60])

        txt(s, M, y + sp(1), CW, h + 0.2, text, size=size, color=ink, line=1.06,
            font=LIGHT, tracking=trk(size, -0.032))
        if sub:
            txt(s, M, y + sp(1) + h + sp(5), sw, sh + 0.1, sub, size=sub_s,
                color=(D_INK2 if dark else INK2), line=1.46, font=REG)
        self.mark(s, dark=dark)
        return s

    def hero_number(self, value, label, sub=None, eyebrow=None, foot=None):
        """One giant figure. Apple's "2x faster" slide.

        The figure is sized to one line by measurement -- a display number that wraps is
        the whole slide failing.
        """
        s = self.slide()
        y = TOP + sp(2)
        if eyebrow:
            y = self.eyebrow(s, y, eyebrow)
        size = fit_w(value, CW, T_HERO, floor=48, step=2.0, font=LIGHT,
                     track=trk(T_HERO, -0.040))
        vh = size * 1.02 / 72.0
        txt(s, M, y + sp(2), CW, vh + 0.2, value, size=size, color=INK, line=1.02,
            font=LIGHT, tracking=trk(size, -0.040))
        yy = y + sp(2) + vh + sp(3)
        lh = text_h(label, CW * 0.80, T_HEAD, 1.24, font=SEMIB, track=TR_HEAD)
        txt(s, M, yy, CW * 0.80, lh + 0.1, label, size=T_HEAD, color=INK, line=1.24,
            font=SEMIB, tracking=TR_HEAD)
        yy += lh + sp(2)
        if sub:
            sw = CW * 0.66
            ss = T_LEDE
            limit = (BASE - 0.30) if foot else BASE
            while ss > 13.0 and yy + text_h(sub, sw, ss, 1.46, font=REG) > limit:
                ss -= 0.5
            sh = text_h(sub, sw, ss, 1.46, font=REG)
            if yy + sh > limit:
                raise ValueError("hero_number() sub does not fit under %r" % label[:50])
            txt(s, M, yy, sw, sh + 0.1, sub, size=ss, color=INK2, line=1.46, font=REG)
            yy += sh
        if foot:
            # Sits with the content it sources, not down by the page mark -- two grey
            # lines at the bottom edge read as one confused footer.
            txt(s, M, min(yy + sp(2.5), BASE), CW, 0.24, foot, size=T_CAP - 1.5,
                color=INK3, font=REG, tracking=trk(T_CAP - 1.5, 0.03))
        self.mark(s)
        return s

    def lede(self, title, body, eyebrow=None, aside=None):
        """Headline plus one paragraph, held to a readable measure.

        Body never runs the full 11.3in column -- Apple keeps a readable content width.
        """
        s = self.slide()
        y = TOP
        if eyebrow:
            y = self.eyebrow(s, y, eyebrow)
        ts = fit(title, CW * 0.86, 1.5, T_TITLE, line=1.10, font=SEMIL, track=TR_TITLE)
        th = text_h(title, CW * 0.86, ts, 1.10, font=SEMIL, track=trk(ts, -0.026))
        txt(s, M, y + sp(1), CW * 0.86, th + 0.15, title, size=ts, color=INK, line=1.10,
            font=SEMIL, tracking=trk(ts, -0.026))
        y = y + sp(1) + th + sp(5)
        bw = CW * 0.62 if aside else CW * 0.72
        bh = text_h(body, bw, T_LEDE, 1.52, font=REG)
        txt(s, M, y, bw, bh + 0.1, body, size=T_LEDE, color=INK2, line=1.52, font=REG)
        if aside:
            ax = M + CW * 0.68
            aw = CW * 0.32
            hline(s, ax, y + 0.06, aw, HAIR)
            ah = text_h(aside, aw, T_BODY, 1.5, font=REG)
            txt(s, ax, y + sp(3), aw, ah + 0.1, aside, size=T_BODY, color=INK2,
                line=1.5, font=REG)
        self.mark(s)
        return s

    def points(self, title, items, eyebrow=None, numbered=True, size=None, cols=None):
        """A short list with air around it. No bullets, no cards, no rules.

        Hierarchy is the number in blue, the label in semibold, the line in grey --
        three type treatments doing what a card would otherwise do with a border.

        COLUMNS. One column is the default because it reads fastest. But this template
        spends a lot of the slide on margin and headline, and four-plus items carrying a
        sentence each will not fit one column at a legible size. Rather than shrink the
        type into unreadability, it reflows to TWO columns -- which is what apple.com
        does with a feature list, and is still type-only. `cols` forces the choice.
        """
        s = self.slide()
        y = TOP
        if eyebrow:
            y = self.eyebrow(s, y, eyebrow)
        ts = fit(title, CW * 0.86, 1.2, T_TITLE, line=1.10, font=SEMIL, track=TR_TITLE)
        th = text_h(title, CW * 0.86, ts, 1.10, font=SEMIL, track=trk(ts, -0.026))
        txt(s, M, y + sp(1), CW * 0.86, th + 0.15, title, size=ts, color=INK, line=1.10,
            font=SEMIL, tracking=trk(ts, -0.026))
        y = y + sp(1) + th + sp(5)
        avail = BASE - y

        num_w = 0.78 if numbered else 0.0
        colgap = sp(7)

        def geom(k):
            cw = (CW - colgap * (k - 1)) / k
            return cw, cw - num_w

        def rows_for(k):
            per = -(-len(items) // k)          # ceil
            return [items[i * per:(i + 1) * per] for i in range(k)]

        def stack(col, ls, bs, g, tw):
            t = 0.0
            for lab, body in col:
                t += text_h(lab, tw, ls, 1.2, font=SEMIB)
                if body:
                    t += sp(1) + text_h(body, tw, bs, 1.45, font=REG)
                t += g
            return t - g if col else 0.0

        def solve(k, ls0, bs0):
            """Largest (label, body, gap) at k columns that fits, or None."""
            cw, tw = geom(k)
            cols_ = rows_for(k)
            ls, bs, g = ls0, bs0, sp(3)
            tall = lambda: max(stack(c, ls, bs, g, tw) for c in cols_)
            while tall() > avail and ls > 15.0:
                ls -= 0.5
                bs = max(12.5, bs - 0.35)
            while tall() > avail and g > sp(1.5):
                g -= sp(0.25)
            if tall() > avail:
                return None
            return ls, bs, g, cw, tw, cols_

        want = cols or (1 if len(items) <= 3 else None)
        plan = None
        for k in ([want] if want else [1, 2]):
            plan = solve(k, size or 22.0, T_BODY)
            if plan:
                break
        if not plan:
            raise ValueError(
                "points() cannot fit %d items under %r at a legible size. Split the "
                "slide -- one idea per slide is the cadence, not a suggestion."
                % (len(items), title[:50]))

        lab_s, body_s, gap, cw, tw, columns = plan
        for ci, col in enumerate(columns):
            cx = M + ci * (cw + colgap)
            cy = y
            base_i = sum(len(c) for c in columns[:ci])
            for j, (lab, body) in enumerate(col):
                if numbered:
                    txt(s, cx, cy + 0.02, 0.7, 0.3, "%02d" % (base_i + j + 1),
                        size=body_s - 2, color=BLUE, font=SEMIB,
                        tracking=trk(body_s - 2, 0.04))
                lx = cx + num_w
                lh = text_h(lab, tw, lab_s, 1.2, font=SEMIB)
                txt(s, lx, cy, tw, lh + 0.1, lab, size=lab_s, color=INK, line=1.2,
                    font=SEMIB, tracking=trk(lab_s, -0.015))
                cy += lh
                if body:
                    cy += sp(1)
                    bh = text_h(body, tw, body_s, 1.45, font=REG)
                    txt(s, lx, cy, tw, bh + 0.1, body, size=body_s, color=INK2,
                        line=1.45, font=REG)
                    cy += bh
                cy += gap
        self.mark(s)
        return s

    def spec(self, title, cols, rows, eyebrow=None):
        """The ONE ruled surface in this template. Hairlines, no fills, no borders.

        Apple ships tables like this on tech-spec pages: a rule under the header, a rule
        between rows, and nothing else. No zebra striping -- that is a fill doing a job
        that whitespace already does.
        """
        s = self.slide()
        y = TOP
        if eyebrow:
            y = self.eyebrow(s, y, eyebrow)
        ts = fit(title, CW * 0.86, 1.1, T_TITLE, line=1.10, font=SEMIL, track=TR_TITLE)
        th = text_h(title, CW * 0.86, ts, 1.10, font=SEMIL, track=trk(ts, -0.026))
        txt(s, M, y + sp(1), CW * 0.86, th + 0.15, title, size=ts, color=INK, line=1.10,
            font=SEMIL, tracking=trk(ts, -0.026))
        y = y + sp(1) + th + sp(5)

        tot = sum(c[1] for c in cols)
        widths = [CW * c[1] / tot for c in cols]
        cx = M
        for (lab, _), wi in zip(cols, widths):
            txt(s, cx, y, wi - 0.28, 0.22, lab.upper(), size=T_EYE - 0.5, color=INK3,
                font=SEMIB, tracking=TR_EYE)
            cx += wi
        y += sp(3)
        hline(s, M, y, CW, HAIR)
        y += sp(2)

        key_s, body_s, pad = 16.0, 14.5, sp(3)

        def table_h(ks, bs, pd):
            t = 0.0
            for row in rows:
                hs = [text_h(c, widths[j] - 0.28, ks if j == 0 else bs, 1.34,
                             font=SEMIB if j == 0 else REG)
                      for j, c in enumerate(row)]
                t += max(hs) + pd
            return t

        while y + table_h(key_s, body_s, pad) > BASE and key_s > 11.5:
            key_s -= 0.5
            body_s -= 0.5
        while y + table_h(key_s, body_s, pad) > BASE and pad > sp(1.75):
            pad -= sp(0.25)
        if y + table_h(key_s, body_s, pad) > BASE:
            raise ValueError(
                "spec() cannot fit %d rows under %r at a legible size. Split the table "
                "across two slides." % (len(rows), title[:50]))

        for r_i, row in enumerate(rows):
            hs = [text_h(c, widths[j] - 0.28, key_s if j == 0 else body_s, 1.34,
                         font=SEMIB if j == 0 else REG)
                  for j, c in enumerate(row)]
            rh = max(hs)
            cx = M
            for j, cell in enumerate(row):
                txt(s, cx, y, widths[j] - 0.28, hs[j] + 0.1, cell,
                    size=(key_s if j == 0 else body_s),
                    color=(INK if j == 0 else INK2), line=1.34,
                    font=(SEMIB if j == 0 else REG))
                cx += widths[j]
            y += rh + pad
            if r_i < len(rows) - 1:
                hline(s, M, y - pad / 2, CW, HAIR)
        self.mark(s)
        return s

    def two_up(self, title, left, right, eyebrow=None):
        """Two columns, type only. (heading, [lines]) each, split by one hairline."""
        s = self.slide()
        y = TOP
        if eyebrow:
            y = self.eyebrow(s, y, eyebrow)
        ts = fit(title, CW * 0.86, 1.1, T_TITLE, line=1.10, font=SEMIL, track=TR_TITLE)
        th = text_h(title, CW * 0.86, ts, 1.10, font=SEMIL, track=trk(ts, -0.026))
        txt(s, M, y + sp(1), CW * 0.86, th + 0.15, title, size=ts, color=INK, line=1.10,
            font=SEMIL, tracking=trk(ts, -0.026))
        y = y + sp(1) + th + sp(5)

        gap = sp(8)
        cw = (CW - gap) / 2
        avail = BASE - y - sp(5)

        def col_h(lines, bs, g):
            t = 0.0
            for ln in lines:
                t += text_h(ln, cw, bs, 1.5, font=REG) + g
            return t - g

        body_s, lgap = T_BODY, sp(2.5)

        def tallest(bs, g):
            return max(col_h(left[1], bs, g), col_h(right[1], bs, g))

        while tallest(body_s, lgap) > avail and body_s > 10.5:
            body_s -= 0.5
        while tallest(body_s, lgap) > avail and lgap > sp(1.0):
            lgap -= sp(0.25)
        if tallest(body_s, lgap) > avail:
            raise ValueError("two_up() cannot fit under %r" % title[:50])

        rect(s, M + cw + gap / 2, y, 0.010,
             sp(5) + tallest(body_s, lgap), fill=HAIR)
        for i, (head, lines) in enumerate((left, right)):
            cx = M + i * (cw + gap)
            txt(s, cx, y, cw, 0.32, head, size=T_HEAD - 6,
                color=(BLUE if i == 0 else INK),
                font=SEMIB, tracking=trk(T_HEAD - 6, -0.018))
            cy = y + sp(5)
            for ln in lines:
                lh = text_h(ln, cw, body_s, 1.5, font=REG)
                txt(s, cx, cy, cw, lh + 0.1, ln, size=body_s, color=INK2, line=1.5,
                    font=REG)
                cy += lh + lgap
        self.mark(s)
        return s

    def dark_moment(self, text, sub=None, eyebrow=None):
        """The ONE dark slide the deck is allowed. Enforced by the dark budget."""
        return self.statement(text, sub=sub, eyebrow=eyebrow, dark=True)

    def cover(self, title, sub, meta, mark_logo=True):
        """Light cover. Product-as-hero translated: the SUBJECT is the hero, set large,
        with nothing competing for it."""
        s = self.slide()
        if mark_logo:
            s.shapes.add_picture(LOGO_A, _In(M), _In(0.86), width=_In(1.34))
        y = 2.66
        ts = fit(title, CW * 0.80, 2.5, 84.0, line=1.02, font=LIGHT,
                 track=trk(84.0, -0.034))
        th = text_h(title, CW * 0.80, ts, 1.02, font=LIGHT, track=trk(ts, -0.034))
        txt(s, M, y, CW * 0.80, th + 0.2, title, size=ts, color=INK, line=1.02,
            font=LIGHT, tracking=trk(ts, -0.034))
        y += th + sp(6)      # descenders need room; a Light face at 84pt has long ones
        sh = text_h(sub, CW * 0.56, T_LEDE, 1.48, font=REG)
        txt(s, M, y, CW * 0.56, sh + 0.1, sub, size=T_LEDE, color=INK2, line=1.48,
            font=REG)
        txt(s, M, 6.92, CW, 0.24, meta, size=T_CAP - 2, color=INK3, font=REG,
            tracking=trk(T_CAP - 2, 0.05))
        return s

    def closing(self, title, lines, eyebrow=None):
        """Light close. A statement and three quiet lines -- no cards."""
        s = self.slide()
        y = TOP + sp(3)
        if eyebrow:
            y = self.eyebrow(s, y, eyebrow)
        ts = fit(title, CW * 0.78, 2.2, T_DISP, line=1.06, font=LIGHT, track=TR_DISP)
        th = text_h(title, CW * 0.78, ts, 1.06, font=LIGHT, track=trk(ts, -0.032))
        txt(s, M, y + sp(1), CW * 0.78, th + 0.2, title, size=ts, color=INK, line=1.06,
            font=LIGHT, tracking=trk(ts, -0.032))
        y = y + sp(1) + th + sp(7)
        gap = sp(7)
        cw = (CW - gap * 2) / 3
        for i, (a, b) in enumerate(lines):
            cx = M + i * (cw + gap)
            txt(s, cx, y, cw, 0.30, a, size=T_BODY + 2, color=INK, font=SEMIB,
                tracking=trk(T_BODY + 2, -0.012))
            bh = text_h(b, cw, T_BODY - 1.5, 1.5, font=REG)
            txt(s, cx, y + sp(4), cw, bh + 0.1, b, size=T_BODY - 1.5, color=INK2,
                line=1.5, font=REG)
        self.mark(s)
        return s
