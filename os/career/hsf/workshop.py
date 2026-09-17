# -*- coding: utf-8 -*-
"""HSF WORKSHOP template -- the teaching-session deck type.

The second HSF template type. The intro/GBM deck (`decks/gbm_intro_REFERENCE.py`) is a
RECRUITING deck: it introduces people, structure and pitch. A workshop deck TEACHES one
method to a room that will be asked to go do it. Different job, different archetypes.

Inherits the frozen HSF design system from `hsftheme` -- same navy/paper/blue palette,
same Arial scale, same 13.333x7.5 grid, same measured layout. What is NEW here:

  * MODULE RAIL     a persistent progress bar under every header: which module of how
                    many, so a 25-slide teaching session never feels shapeless
  * DIVIDER         full-bleed navy section break with an oversized ghost numeral
  * CALLOUT         the rule-of-thumb band; a workshop needs a place to say the one line
  * MATRIX          a real table archetype (source hierarchy, tool comparison)
  * DODONT          paired good/bad columns -- the only place WARN red is allowed
  * STEPS           a numbered horizontal sequence with connectors
  * STATROW         a big-number strip for a worked example
  * FORMULA         a centered decomposition band
  * WORKBOOK        the closing assignment slide

Usage:
    wk = Workshop("How to Research a Company", modules=[...], date_line="...")
    s = wk.slide(); wk.header(s, "Eyebrow", "Title"); ...; wk.footer(s)
    wk.save(path)
"""
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

from hsftheme import (
    NAVY, NAVY_2, NAVY_3, BLUE, BLUE_L, BLUE_P, PAPER, WHITE, INK, MUTED,
    MUTE_D, RULE, RULE_D, HAIR, GHOST, WARN, WARN_P, FONT,
    W, H, M, CW, FOOT_Y, LOGO_N,
    deck, txt, block, rect, hline, vline, card, logo,
    text_h, text_w, fit, fit_w,
    notes as _notes,
)


class Workshop(object):
    """A workshop-template deck. Owns the page counter and the module rail state."""

    def __init__(self, title, modules=None, date_line="", series="HALL STREET FUND"):
        self.prs = deck()
        self.blank = self.prs.slide_layouts[6]
        self.title = title
        self.modules = modules or []
        self.date_line = date_line
        self.series = series
        self.n = 0            # printed page number
        self.module = None    # active module index (1-based) or None

    # ------------------------------------------------------------ canvas
    def slide(self, dark=False):
        s = self.prs.slides.add_slide(self.blank)
        rect(s, 0, 0, W, H, fill=(NAVY if dark else PAPER))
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
    def rail(self, slide, y=1.72, dark=False):
        """MODULE RAIL -- the signature of this template.

        One segment per module across the full column width. The active module is drawn
        thick in blue; the rest are hairlines. Reads as a progress bar without ever
        needing a word of explanation.
        """
        k = len(self.modules)
        if not k:
            hline(slide, M, y, CW, RULE_D if dark else RULE)
            return
        gap = 0.10
        seg = (CW - gap * (k - 1)) / k
        for i in range(k):
            x = M + i * (seg + gap)
            on = (self.module == i + 1)
            if on:
                rect(slide, x, y - 0.018, seg, 0.050, fill=(BLUE_L if dark else BLUE))
            else:
                rect(slide, x, y, seg, 0.014,
                     fill=(RULE_D if dark else RULE))
        if self.module:
            lbl = "MODULE %02d / %02d" % (self.module, k)
            txt(slide, W - M - 3.0, y - 0.40, 3.0, 0.22, lbl, size=8, bold=True,
                color=(BLUE_L if dark else BLUE), align=PP_ALIGN.RIGHT, tracking=200)

    def header(self, slide, eyebrow, title, dark=False, tsize=32, rail=True):
        c_eye = BLUE_L if dark else BLUE
        c_ttl = WHITE if dark else INK
        txt(slide, M, 0.62, CW - 3.3, 0.24, eyebrow.upper(), size=9.5, bold=True,
            color=c_eye, tracking=280)
        ts = fit(title, CW - 1.5, 0.62, tsize, line=1.0, bold=True)
        txt(slide, M, 0.94, CW - 1.5, 0.66, title, size=ts, bold=True, color=c_ttl,
            line=1.0)
        if rail:
            self.rail(slide, dark=dark)
        logo(slide, dark=dark)
        return 2.14   # content top

    def footer(self, slide, dark=False, n=None):
        c = MUTE_D if dark else (0x9A, 0xA3, 0xAC)
        from pptx.dml.color import RGBColor
        c = MUTE_D if dark else RGBColor(0x9A, 0xA3, 0xAC)
        num = self.page() if n is None else n
        hline(slide, M, FOOT_Y - 0.16, CW, RULE_D if dark else RULE)
        left = "%s  ·  %s" % (self.series, self.title.upper())
        txt(slide, M, FOOT_Y, 8.6, 0.22, left, size=8, color=c, tracking=180)
        txt(slide, W - M - 2.0, FOOT_Y, 2.0, 0.22, "%02d" % num, size=8, color=c,
            align=PP_ALIGN.RIGHT, tracking=150)

    # ------------------------------------------------------------ archetypes
    def title_slide(self, eyebrow, headline, sub, meta):
        """Session opener. Navy, left rail, module list stacked on the right."""
        s = self.slide(dark=True)
        rect(s, 0, 0, 0.16, H, fill=BLUE)
        s.shapes.add_picture(LOGO_N, Inches(M + 0.10), Inches(0.66), width=Inches(1.72))

        LX, LW = M + 0.10, 7.05
        txt(s, LX, 2.62, LW, 0.24, eyebrow.upper(), size=9.5, bold=True,
            color=BLUE_L, tracking=280)
        hline(s, LX, 3.02, 1.35, BLUE_L, 1.5)
        block(s, LX, 3.28, LW, 2.6, [
            dict(text=headline, size=48, bold=True, color=WHITE, line=1.02,
                 space_after=16),
            dict(text=sub, size=14.5, color=MUTE_D, line=1.48),
        ])

        # right column: the session map
        RX = M + LW + 0.72
        RW = CW - LW - 0.72
        txt(s, RX, 2.62, RW, 0.24, "SESSION MAP", size=9, bold=True, color=BLUE_L,
            tracking=220)
        my = 3.02
        for i, m in enumerate(self.modules):
            txt(s, RX, my, 0.44, 0.24, "%02d" % (i + 1), size=10, bold=True,
                color=BLUE_L, tracking=60)
            h = text_h(m, RW - 0.52, 11.5, 1.3, bold=True)
            txt(s, RX + 0.52, my - 0.015, RW - 0.52, h + 0.1, m, size=11.5, bold=True,
                color=WHITE, line=1.3)
            my += max(h, 0.24) + 0.235
            if i < len(self.modules) - 1:
                hline(s, RX, my - 0.115, RW, RULE_D)

        hline(s, LX, 6.42, 11.0, RULE_D)
        txt(s, LX, 6.62, 11.0, 0.26, meta, size=9, bold=True, color=MUTE_D,
            tracking=220)
        return s

    def divider(self, idx, title, sub="", takeaway=""):
        """Section break. Oversized ghost numeral, navy field, no page number."""
        self.module = idx
        s = self.slide(dark=True)
        rect(s, 0, 0, 0.16, H, fill=BLUE)
        logo(s, dark=True)

        # Oversized ghost numeral. The box is sized from the MEASURED glyph width --
        # a fixed width wraps "01" onto two lines at these point sizes.
        gnum = "%02d" % idx
        gsize = 250.0
        gw = text_w(gnum, gsize, bold=True) + 0.30
        txt(s, W - 0.46 - gw, 1.06, gw, 4.4, gnum, size=gsize, bold=True,
            color=GHOST, align=PP_ALIGN.RIGHT, line=0.92)

        LX = M + 0.10
        txt(s, LX, 2.52, 3.0, 0.24, "MODULE %02d" % idx, size=9.5, bold=True,
            color=BLUE_L, tracking=280)
        hline(s, LX, 2.92, 1.35, BLUE_L, 1.5)
        ts = fit(title, 8.4, 1.45, 44, line=1.06, bold=True)
        h = text_h(title, 8.4, ts, 1.06, bold=True)
        txt(s, LX, 3.18, 8.4, h + 0.15, title, size=ts, bold=True, color=WHITE,
            line=1.06)
        y = 3.18 + h + 0.26
        if sub:
            txt(s, LX, y, 7.3, 0.9, sub, size=14, color=MUTE_D, line=1.46)
            y += text_h(sub, 7.3, 14, 1.46) + 0.34
        if takeaway:
            rect(s, LX, y, 0.045, 0.62, fill=BLUE_L)
            txt(s, LX + 0.30, y + 0.02, 7.0, 0.6, takeaway, size=12, bold=True,
                color=BLUE_L, line=1.35)
        self.rail(s, y=6.52, dark=True)
        return s

    def callout(self, slide, x, y, w, label, text_, dark=False, size=14.5):
        """THE RULE-OF-THUMB BAND. Blue left rail, tinted field, one idea."""
        bh = 0.34 + text_h(text_, w - 0.86, size, 1.34, bold=True) + 0.34
        if label:
            bh += 0.30
        rect(slide, x, y, w, bh, fill=(NAVY_2 if dark else BLUE_P),
             line=(RULE_D if dark else None))
        rect(slide, x, y, 0.055, bh, fill=(BLUE_L if dark else BLUE))
        cy = y + 0.30
        if label:
            txt(slide, x + 0.42, cy, w - 0.86, 0.22, label.upper(), size=8.5, bold=True,
                color=(BLUE_L if dark else BLUE), tracking=220)
            cy += 0.30
        txt(slide, x + 0.42, cy, w - 0.86, bh - (cy - y) - 0.2, text_, size=size,
            bold=True, color=(WHITE if dark else INK), line=1.34)
        return y + bh

    def steps(self, slide, x, y, w, items, h=1.62, dark=False, gap=0.30):
        """Numbered horizontal sequence: (label, body). Connectors between cards."""
        k = len(items)
        cw = (w - gap * (k - 1)) / k
        for i, (lab, body) in enumerate(items):
            cx = x + i * (cw + gap)
            card(slide, cx, y, cw, h, dark=dark)
            txt(slide, cx + 0.26, y + 0.28, 0.6, 0.22, "%02d" % (i + 1), size=9.5,
                bold=True, color=(BLUE_L if dark else BLUE), tracking=120)
            ls = fit(lab, cw - 0.52, 0.34, 13.5, line=1.15, bold=True)
            txt(slide, cx + 0.26, y + 0.56, cw - 0.52, 0.42, lab, size=ls, bold=True,
                color=(WHITE if dark else INK), line=1.15)
            bs = fit(body, cw - 0.52, h - 1.18, 10.0, line=1.34)
            txt(slide, cx + 0.26, y + 1.02, cw - 0.52, h - 1.18, body, size=bs,
                color=(MUTE_D if dark else MUTED), line=1.34)
            if i < k - 1:
                txt(slide, cx + cw + 0.02, y + h / 2 - 0.13, gap - 0.04, 0.26,
                    u"▶", size=9, color=(RULE_D if dark else RULE),
                    align=PP_ALIGN.CENTER)
        return y + h

    def matrix(self, slide, x, y, w, cols, rows, dark=False, head=0.40, pad=0.26,
               key=11.0, body=10.0, sub=8.6, line=1.32):
        """Table archetype. cols = [(label, weight)], rows = [[c0, c1, ...], ...].

        Column 0 is the row key, rendered bold. Any cell may be a (main, sub) tuple --
        `sub` renders small and muted beneath it, which is how a formula or a source
        rides along without a column of its own.

        Row height is MEASURED off the real wrapped text. Never pass a fixed height:
        that is exactly how a table silently runs through the footer rule.
        """
        tot = sum(c[1] for c in cols)
        widths = [w * c[1] / tot for c in cols]
        cx = x
        for (lab, _), cwi in zip(cols, widths):
            txt(slide, cx, y, cwi - 0.22, 0.22, lab.upper(), size=8.5, bold=True,
                color=(BLUE_L if dark else BLUE), tracking=200)
            cx += cwi
        hline(slide, x, y + head - 0.14, w, RULE_D if dark else RULE, 1.0)

        cy = y + head
        for r_i, row in enumerate(rows):
            hs = []
            for j, cell in enumerate(row):
                main, subt = cell if isinstance(cell, tuple) else (cell, None)
                bold = (j == 0)
                sz = key if bold else body
                h = text_h(main, widths[j] - 0.22, sz, line, bold=bold)
                if subt:
                    h += text_h(subt, widths[j] - 0.22, sub, 1.26) + 0.04
                hs.append(h)
            rh = max(hs) + pad
            if r_i % 2 == 1:
                rect(slide, x - 0.12, cy - pad / 2.4, w + 0.24, rh,
                     fill=(NAVY_3 if dark else WHITE))
            cx = x
            for j, cell in enumerate(row):
                main, subt = cell if isinstance(cell, tuple) else (cell, None)
                bold = (j == 0)
                sz = key if bold else body
                col = (WHITE if dark else INK) if bold else (MUTE_D if dark else MUTED)
                mh = text_h(main, widths[j] - 0.22, sz, line, bold=bold)
                txt(slide, cx, cy, widths[j] - 0.22, mh + 0.10, main, size=sz,
                    bold=bold, color=col, line=line)
                if subt:
                    txt(slide, cx, cy + mh + 0.02, widths[j] - 0.22, 0.24, subt,
                        size=sub, color=(MUTE_D if dark else MUTED), line=1.26)
                cx += widths[j]
            cy += rh
        return cy

    def dodont(self, slide, x, y, w, good, bad, h=None, dark=False, gap=0.40):
        """Paired columns. The ONLY place the WARN accent is used in this template."""
        cw = (w - gap) / 2
        title_g, items_g = good
        title_b, items_b = bad
        # Measure at the SAME width the text is rendered at. Measuring wider than you
        # draw under-counts the wraps and stacks the next item onto this one.
        iw = cw - 0.96
        if h is None:
            def col_h(items):
                return sum(text_h(i, iw, 10.5, 1.36) + 0.20 for i in items)
            h = 0.96 + max(col_h(items_g), col_h(items_b)) + 0.16
        for i, (ttl, items, accent) in enumerate(
                ((title_g, items_g, BLUE_L if dark else BLUE),
                 (title_b, items_b, WARN))):
            cx = x + i * (cw + gap)
            rect(slide, cx, y, cw, h, fill=(NAVY_2 if dark else WHITE),
                 line=(RULE_D if dark else HAIR))
            rect(slide, cx, y, cw, 0.045, fill=accent)
            txt(slide, cx + 0.34, y + 0.34, cw - 0.68, 0.30, ttl.upper(), size=10.5,
                bold=True, color=accent, tracking=180)
            cy = y + 0.92
            for it in items:
                ih = text_h(it, iw, 10.5, 1.36)
                txt(slide, cx + 0.34, cy, 0.24, 0.22,
                    u"—", size=10.5, color=accent)
                txt(slide, cx + 0.62, cy, iw, ih + 0.12, it, size=10.5,
                    color=(MUTE_D if dark else MUTED), line=1.36)
                cy += ih + 0.20
        return y + h

    def statrow(self, slide, x, y, w, stats, dark=False, gap=0.28, h=None, vmax=30.0):
        """Big-number strip: (value, label, note).

        The value is sized to stay on ONE line (fit_w), the label and note are measured,
        and the card height is the tallest column. A display figure that wraps lands on
        its own label, which is the failure this shape exists to prevent.
        """
        k = len(stats)
        cw = (w - gap * (k - 1)) / k
        iw = cw - 0.68
        vsize = vmax
        lab_h = 0.0
        for st in stats:
            vsize = min(vsize, fit_w(st[0], iw, vmax, bold=True, floor=13, step=0.5))
            lab_h = max(lab_h, text_h(st[1].upper(), iw, 8.5, 1.28, bold=True, track=180))
        vh = vsize * 1.02 / 72.0
        note_h = 0.0
        for st in stats:
            if len(st) > 2 and st[2]:
                note_h = max(note_h, text_h(st[2], iw, 9.5, 1.3))
        if h is None:
            h = 0.24 + vh + 0.14 + lab_h + (0.10 + note_h if note_h else 0) + 0.24

        for i, st in enumerate(stats):
            val, lab = st[0], st[1]
            note = st[2] if len(st) > 2 else ""
            cx = x + i * (cw + gap)
            rect(slide, cx, y, cw, h, fill=(NAVY_2 if dark else WHITE),
                 line=(RULE_D if dark else HAIR))
            rect(slide, cx, y, 0.045, h, fill=(BLUE_L if dark else BLUE))
            txt(slide, cx + 0.34, y + 0.24, iw, vh + 0.1, val, size=vsize, bold=True,
                color=(WHITE if dark else INK), line=1.02)
            ly = y + 0.24 + vh + 0.14
            txt(slide, cx + 0.34, ly, iw, lab_h + 0.1, lab.upper(), size=8.5, bold=True,
                color=(BLUE_L if dark else BLUE), tracking=180, line=1.28)
            if note:
                txt(slide, cx + 0.34, ly + lab_h + 0.10, iw, note_h + 0.1, note,
                    size=9.5, color=(MUTE_D if dark else MUTED), line=1.3)
        return y + h

    def formula(self, slide, x, y, w, parts, dark=False, h=1.05, note=""):
        """Centered decomposition band: ['Revenue', '=', 'Price', 'x', 'Volume']."""
        rect(slide, x, y, w, h, fill=(NAVY_2 if dark else WHITE),
             line=(RULE_D if dark else HAIR))
        rect(slide, x, y, w, 0.035, fill=(BLUE_L if dark else BLUE))
        sizes, widths = [], []
        for p in parts:
            op = p in ("=", "x", "×", "+", "−", "-", "÷", "/")
            sz = 15 if op else 18
            sizes.append((sz, op))
            widths.append(text_w(p, sz, bold=not op) + (0.30 if op else 0.40))
        tot = sum(widths)
        cx = x + (w - tot) / 2
        for p, (sz, op), pw in zip(parts, sizes, widths):
            col = (BLUE_L if dark else BLUE) if op else (WHITE if dark else INK)
            txt(slide, cx, y + (0.34 if not op else 0.37), pw, 0.42, p, size=sz,
                bold=not op, color=col, align=PP_ALIGN.CENTER)
            cx += pw
        if note:
            txt(slide, x + 0.34, y + h - 0.34, w - 0.68, 0.26, note, size=9.5,
                color=(MUTE_D if dark else MUTED), align=PP_ALIGN.CENTER)
        return y + h

    def bullets(self, slide, x, y, w, items, size=11.0, dark=False, line=1.38,
                gap=0.16, indent=0.32):
        """Dash list whose vertical step follows the measured wrapped line count."""
        cy = y
        for b in items:
            h = text_h(b, w - indent, size, line)
            txt(slide, x, cy, 0.24, 0.22, u"—", size=size,
                color=(BLUE_L if dark else BLUE))
            txt(slide, x + indent, cy, w - indent, h + 0.12, b, size=size,
                color=(MUTE_D if dark else MUTED), line=line)
            cy += h + gap
        return cy

    def workbook(self, slide, x, y, w, heading, items, dark=False):
        """Closing assignment: a numbered checklist with a checkbox glyph."""
        txt(slide, x, y, w, 0.28, heading.upper(), size=9.5, bold=True,
            color=(BLUE_L if dark else BLUE), tracking=220)
        cy = y + 0.44
        for i, it in enumerate(items):
            ih = text_h(it, w - 0.62, 12.0, 1.36)
            rect(slide, x + 0.02, cy + 0.045, 0.19, 0.19, fill=None,
                 line=(BLUE_L if dark else BLUE), lw=1.0)
            txt(slide, x + 0.44, cy, w - 0.62, ih + 0.12, it, size=12.0,
                color=(WHITE if dark else INK), line=1.36)
            cy += ih + 0.26
        return cy

    def closer(self, eyebrow, headline, sub, lines=None):
        """Dark closing slide. No module rail -- the session is over."""
        self.module = None
        s = self.slide(dark=True)
        rect(s, 0, 0, 0.16, H, fill=BLUE)
        logo(s, dark=True)
        LX = M + 0.10
        txt(s, LX, 1.58, 6.0, 0.24, eyebrow.upper(), size=9.5, bold=True,
            color=BLUE_L, tracking=280)
        hline(s, LX, 1.98, 1.35, BLUE_L, 1.5)
        ts = fit(headline, 9.8, 2.0, 42, line=1.1, bold=True)
        hh = text_h(headline, 9.8, ts, 1.1, bold=True)
        txt(s, LX, 2.24, 9.8, hh + 0.2, headline, size=ts, bold=True, color=WHITE,
            line=1.1)
        y = 2.24 + hh + 0.34
        txt(s, LX, y, 8.6, 1.0, sub, size=14, color=MUTE_D, line=1.5)
        if lines:
            k = len(lines)
            cw = (CW - 0.34 * (k - 1)) / k
            for i, (a, b) in enumerate(lines):
                cx = M + i * (cw + 0.34)
                card(s, cx, 5.06, cw, 1.36, dark=True)
                txt(s, cx + 0.30, 5.36, cw - 0.6, 0.3, a, size=14.5, bold=True,
                    color=WHITE)
                txt(s, cx + 0.30, 5.74, cw - 0.6, 0.5, b, size=10.5, color=MUTE_D,
                    line=1.35)
        return s
