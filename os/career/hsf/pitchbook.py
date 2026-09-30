# -*- coding: utf-8 -*-
"""Pitchbook template -- HSF decks that read like a bank's, not like a generator's.

Built from learning/pitchbook/RULES.md, which measured 191 pages of real bank board decks
filed with the SEC. The template is mostly things it refuses to do: no dark slides, no
cards, no tracked all-caps labels, no full-bleed photos, and one color (HSF navy).

Archetypes:
  cover(...)                        white cover, title block, draft mark
  page(title, subtitle)             title block + rule + footer; returns the slide
  exhibit(slide, x, y, w, h, head)  bold navy title over a thin rule; returns body top y
  table(slide, x, y, w, cols, rows) native, editable table; hairline rules, no zebra
  bullets(slide, x, y, w, items)    body text list
  photos(slide, x, y, w, items)     small captioned product shots inside an exhibit
  figure(slide, x, y, w, h, path, caption, credit)  one contained photo + caption + credit
  source(slide, text)               Source / Note block above the footer rule

Usage:
    pb = Pitchbook("Northrop Grumman Corporation")
    s = pb.page("Company Selection", "Why Northrop over the alternatives we considered")
    ...
    pb.save(path)
"""
import os
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree
from PIL import Image

from hsftheme import (
    deck, txt, block, rect, hline, notes as _notes, text_h, fit,
    NAVY, INK, MUTED, RULE, HAIR, WHITE, BLUE_P, FONT,
    W, H, M, CW, FOOT_Y, LOGO_A, ASSET,
)

TITLE_Y = 0.42
RULE_Y = 1.20          # thin navy rule under the title block
BODY_Y = 1.42          # first exhibit starts here
SRC_BOTTOM = FOOT_Y - 0.22
FOOT_LEFT = "Hall Street Fund Equity Research | Preliminary draft for discussion"


class Pitchbook:
    def __init__(self, subject, date_line="", footer=FOOT_LEFT):
        self.prs = deck()
        self.footer = footer
        self.subject = subject
        self.date_line = date_line
        self.n = 0
        self._last = None

    # ------------------------------------------------------------ plumbing
    def _slide(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = WHITE
        self.n += 1
        self._last = s
        return s

    def notes(self, text, slide=None):
        _notes(slide or self._last, text)

    def save(self, path):
        stage = path + ".staging.pptx"
        self.prs.save(stage)
        if os.path.exists(path):
            os.remove(path)          # raises if PowerPoint holds the lock -- close the deck
        os.replace(stage, path)
        return path

    # ------------------------------------------------------------ archetypes
    def cover(self, title, sub, meta, draft="Preliminary draft for discussion"):
        s = self._slide()
        s.shapes.add_picture(LOGO_A, Inches(M), Inches(0.55), width=Inches(1.25))
        txt(s, M, 2.55, CW, 0.9, title, size=32, bold=True, color=NAVY, line=1.05)
        txt(s, M, 3.35, CW, 0.5, sub, size=18, color=INK)
        hline(s, M, 4.05, 4.2, NAVY)
        txt(s, M, 4.25, CW, 0.9, meta, size=12, color=MUTED, line=1.35)
        if draft:
            txt(s, M, FOOT_Y, 8.0, 0.22, draft, size=8.5, italic=True, color=MUTED)
        return s

    def page(self, title, subtitle=""):
        s = self._slide()
        txt(s, M, TITLE_Y, CW - 1.3, 0.42, title, size=20, bold=True, color=NAVY)
        if subtitle:
            txt(s, M, TITLE_Y + 0.40, CW - 1.3, 0.3, subtitle, size=12.5, color=MUTED)
        s.shapes.add_picture(LOGO_A, Inches(W - M - 0.95), Inches(0.40), width=Inches(0.95))
        hline(s, M, RULE_Y, CW, NAVY)
        hline(s, M, FOOT_Y - 0.12, CW, RULE)
        txt(s, M, FOOT_Y - 0.04, 8.6, 0.2, self.footer, size=8, color=MUTED)
        txt(s, W - M - 1.0, FOOT_Y - 0.04, 1.0, 0.2, str(self.n), size=8, color=MUTED,
            align=PP_ALIGN.RIGHT)
        return s

    def exhibit(self, s, x, y, w, h, head, units=""):
        """Exhibit title + thin rule over an open body. Returns body-top y."""
        # Bank convention (Evercore, Lazard, Houlihan in the corpus): bold navy exhibit
        # title over a thin navy rule, no frame. A filled bar here stacked on a navy table
        # header reads as two dark bands. `h` is kept so callers still reserve the space.
        txt(s, x, y, w, 0.22, head, size=11, bold=True, color=NAVY)
        hline(s, x, y + 0.27, w, NAVY)
        yy = y + 0.38
        if units:
            txt(s, x + 0.10, yy, w - 0.2, 0.18, units, size=8.5, italic=True, color=MUTED)
            yy += 0.24
        return yy

    def bullets(self, s, x, y, w, items, size=10.5, gap=5):
        paras = []
        for it in items:
            if isinstance(it, tuple):   # (bold lead, rest)
                paras.append({"text": it[0] + " " + it[1], "size": size, "space_after": gap, "_lead": it[0]})
            else:
                paras.append({"text": it, "size": size, "space_after": gap})
        tb = block(s, x, y, w, 3, paras)
        # bold the lead-ins in place (block() writes one run per paragraph)
        for p, d in zip(tb.text_frame.paragraphs, paras):
            lead = d.get("_lead")
            if lead:
                r = p.runs[0]
                full = r.text
                r.text = full[:len(lead)]
                r.font.bold = True
                r2 = p.add_run()
                r2.text = full[len(lead):]
                r2.font.size = Pt(size); r2.font.name = FONT; r2.font.color.rgb = INK
        h = sum(text_h(d["text"], w, size) + d["space_after"] / 72 for d in paras)
        tb.height = Inches(h)
        return y + h

    def table(self, s, x, y, w, cols, rows, widths=None, row_h=0.27, size=9.5,
              highlight=(), align=None, bold_rows=()):
        """Native table. cols: header labels. rows: list of lists of str.
        highlight: row indexes shaded BLUE_P + bold (subject company). align: per-col 'l'/'r'."""
        nr, nc = len(rows) + 1, len(cols)
        gf = s.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr))
        tbl = gf.table
        # strip the default table style so nothing banded or themed leaks in
        tblPr = tbl._tbl.tblPr
        for a in ("bandRow", "firstRow"):
            tblPr.set(a, "0")
        widths = widths or [w / nc] * nc
        for i, cw in enumerate(widths):
            tbl.columns[i].width = Inches(cw)
        align = align or (["l"] + ["r"] * (nc - 1))
        for r in range(nr):
            tbl.rows[r].height = Inches(row_h)
            for c in range(nc):
                cell = tbl.cell(r, c)
                val = cols[c] if r == 0 else rows[r - 1][c]
                cell.margin_left = cell.margin_right = Inches(0.06)
                cell.margin_top = cell.margin_bottom = Inches(0.02)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf = cell.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.alignment = PP_ALIGN.LEFT if align[c] == "l" else PP_ALIGN.RIGHT
                run = p.add_run()
                run.text = val
                f = run.font
                f.name = FONT
                f.size = Pt(size)
                hl = r > 0 and (r - 1) in highlight
                f.bold = r == 0 or hl or (r > 0 and (r - 1) in bold_rows)
                f.color.rgb = WHITE if r == 0 else INK
                cell.fill.solid()
                cell.fill.fore_color.rgb = NAVY if r == 0 else (BLUE_P if hl else WHITE)
                _borders(cell, bottom=(r > 0))
        return y + row_h * nr

    def photos(self, s, x, y, w, items, h=1.25, gap=0.12):
        """items: [(path, caption)]. Pre-cropped to the slot so nothing stretches."""
        n = len(items)
        pw = (w - gap * (n - 1)) / n
        for i, (path, cap) in enumerate(items):
            px = x + i * (pw + gap)
            s.shapes.add_picture(_crop(path, pw / h), Inches(px), Inches(y), Inches(pw), Inches(h))
            txt(s, px, y + h + 0.05, pw, 0.2, cap, size=8.5, color=INK)
        return y + h + 0.28

    def figure(self, s, x, y, w, h, path, caption, credit=""):
        """One contained, captioned photo -- the corpus's only sanctioned photo use.
        Pre-cropped to the slot, hairline frame, caption in ink and the credit in muted
        type directly under it, so the credit travels with the image. Never full-bleed:
        the slot must sit inside the margins. Returns the y below the credit."""
        if x < M - 1e-6 or x + w > W - M + 1e-6:
            raise ValueError("figure() is a contained exhibit; keep it inside the margins")
        pic = s.shapes.add_picture(_crop(path, w / h), Inches(x), Inches(y), Inches(w), Inches(h))
        pic.line.color.rgb = RULE
        pic.line.width = Pt(0.5)
        yy = y + h + 0.05
        txt(s, x, yy, w, 0.2, caption, size=8.5, color=INK)
        yy += text_h(caption, w - 0.05, 8.5)    # measure a hair narrow: a wrap must push, not overlap
        if credit:
            txt(s, x, yy, w, 0.18, credit, size=7.5, color=MUTED)
            yy += text_h(credit, w - 0.05, 7.5)
        return yy

    def source(self, s, text):
        """Source / Note block, bottom-anchored to sit just above the footer rule."""
        hh = text_h(text, CW, 8, line=1.15)
        txt(s, M, SRC_BOTTOM - hh, CW, hh, text, size=8, color=MUTED, line=1.15)


def _borders(cell, bottom=True):
    """Hairline bottom rule only; no verticals, no box."""
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        ln = etree.SubElement(tcPr, qn(tag))
        if tag == "a:lnB" and bottom:
            ln.set("w", "6350")
            sf = etree.SubElement(ln, qn("a:solidFill"))
            c = etree.SubElement(sf, qn("a:srgbClr"))
            c.set("val", "D3D7DC")
        else:
            ln.set("w", "0")
            etree.SubElement(ln, qn("a:noFill"))


def _crop(path, aspect):
    """Center-crop an image to `aspect` (w/h) once, cached beside the source."""
    root, ext = os.path.splitext(path)
    out = "%s_crop%.2f%s" % (root, aspect, ext)
    if not os.path.exists(out):
        im = Image.open(path).convert("RGB")
        iw, ih = im.size
        if iw / ih > aspect:
            nw = int(ih * aspect)
            im = im.crop(((iw - nw) // 2, 0, (iw - nw) // 2 + nw, ih))
        else:
            nh = int(iw / aspect)
            im = im.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
        im.save(out, quality=90)
    return out
