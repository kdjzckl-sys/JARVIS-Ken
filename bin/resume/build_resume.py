# -*- coding: utf-8 -*-
"""Render Kenneth Lionel's resume variants to .docx, matching the original's look:
Garamond, letter, 0.2" top/bottom + 0.5" side margins, small-caps bold section
headers with a bottom rule, right-tabbed dates, hanging bullets."""
import copy, os, re, time
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Garamond"
BODY_PT = 10.5          # tuned per-variant by caller
# right tab is derived per-instance from the live margin (see Resume.right_tab)


def _set_font(run, size, bold=False, italic=False, smallcaps=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._r.get_or_add_rPr()
    for tag in ("w:rFonts",):
        el = rPr.find(qn(tag))
        if el is None:
            el = OxmlElement(tag); rPr.append(el)
        for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            el.set(qn(attr), FONT)
    if smallcaps:
        sc = OxmlElement("w:smallCaps"); rPr.append(sc)


# Bold every number on the page (Kenneth, 2026-09-02: "bold all numbers across resumes").
# A metric token is a digit-led figure with its own unit glued on: 300+, 100+, 1,100+, 10–15,
# 70–100, $59.5 billion, $64.5 billion, $1.1M, 3.9, 4.0, 2x, 200 (in "200-share"), 61, 8.
# NOT bolded: four-digit years (2025/2026 inside a bullet are dates, not metrics), digits
# attached to letters (Point72, V1, LI), and the header contact line (phone). Dates in the
# right column and section leads are already bold by their own rule.
_NUM = re.compile(
    r"(?<![A-Za-z\d])"                       # not glued to a letter/digit on the left
    r"\$?\d[\d,]*(?:\.\d+)?"                # $59.5  1,100  3.9  300
    r"(?:\+|x|%|[MBK])?"                     # 300+  2x  $1.1M
    r"(?:\s(?:billion|million))?"            # $59.5 billion
    r"(?:\s?[–-]\s?\$?\d[\d,]*(?:\.\d+)?\+?)?"  # 10–15  70–100
    r"(?![A-Za-z\d])")
_YEAR = re.compile(r"^(?:19|20)\d\d$")


_MARK = re.compile(r"\*\*(.+?)\*\*")


def _runs(p, text, size, italic=False):
    """Emit `text` as runs, bolding every metric token. Text wrapped in **double
    asterisks** is bolded whole (added 2026-11-03 for MASTER's Projects: Kenneth, "bold
    things in the projects that are necessary"). No other content uses the marker."""
    if "**" in text:
        pos = 0
        for mk in _MARK.finditer(text):
            if mk.start() > pos:
                _runs(p, text[pos:mk.start()], size, italic=italic)
            _set_font(p.add_run(mk.group(1)), size, bold=True, italic=italic)
            pos = mk.end()
        if pos < len(text):
            _runs(p, text[pos:], size, italic=italic)
        return
    pos = 0
    for mt in _NUM.finditer(text):
        tok = mt.group(0)
        if _YEAR.match(tok):
            continue
        if mt.start() > pos:
            _set_font(p.add_run(text[pos:mt.start()]), size, italic=italic)
        _set_font(p.add_run(tok), size, bold=True, italic=italic)
        pos = mt.end()
    if pos < len(text):
        _set_font(p.add_run(text[pos:]), size, italic=italic)


def _tight(p, before=0, after=0, line=1.0):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    pf.widow_control = True


def _bottom_rule(p):
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bot = OxmlElement("w:bottom")
    bot.set(qn("w:val"), "single"); bot.set(qn("w:sz"), "4")
    bot.set(qn("w:space"), "1"); bot.set(qn("w:color"), "000000")
    bdr.append(bot); pPr.append(bdr)


def _bullet(p, num_id):
    pPr = p._p.get_or_add_pPr()
    numPr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl"); ilvl.set(qn("w:val"), "0")
    nid = OxmlElement("w:numId"); nid.set(qn("w:val"), str(num_id))
    numPr.append(ilvl); numPr.append(nid); pPr.append(numPr)


def make_numbering(doc):
    """Define a single-level bullet list; return its numId."""
    numbering = doc.part.numbering_part.numbering_definitions._numbering
    abs_id = 900
    an = OxmlElement("w:abstractNum"); an.set(qn("w:abstractNumId"), str(abs_id))
    lvl = OxmlElement("w:lvl"); lvl.set(qn("w:ilvl"), "0")
    for tag, val in (("w:start", "1"), ("w:numFmt", "bullet"),
                     ("w:lvlText", "•"), ("w:lvlJc", "left")):
        e = OxmlElement(tag); e.set(qn("w:val"), val); lvl.append(e)
    pPr = OxmlElement("w:pPr"); ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), "245"); ind.set(qn("w:hanging"), "173")
    pPr.append(ind); lvl.append(pPr)
    rPr = OxmlElement("w:rPr"); rf = OxmlElement("w:rFonts")
    # Garamond carries U+2022 correctly; Symbol does not map it and renders a box.
    rf.set(qn("w:ascii"), FONT); rf.set(qn("w:hAnsi"), FONT)
    rf.set(qn("w:hint"), "default")
    rPr.append(rf); lvl.append(rPr)
    an.append(lvl)
    numbering.insert(0, an)
    num_id = 900
    n = OxmlElement("w:num"); n.set(qn("w:numId"), str(num_id))
    ai = OxmlElement("w:abstractNumId"); ai.set(qn("w:val"), str(abs_id))
    n.append(ai); numbering.append(n)
    return num_id


class Resume:
    def __init__(self, body_pt=10.5, name_pt=22, head_pt=11.5,
                 vmargin=0.35, hmargin=0.50):
        self.doc = Document()
        self.body_pt, self.name_pt, self.head_pt = body_pt, name_pt, head_pt
        self.hmargin = hmargin
        # Vertical rhythm scales with the type size, so a refit keeps the same
        # visual proportion instead of re-cramming at a smaller point size.
        self.gap_section = round(body_pt * 0.72, 2)
        self.gap_entry = round(body_pt * 0.38, 2)
        s = self.doc.sections[0]
        s.page_width, s.page_height = Inches(8.5), Inches(11)
        # 0.2" top/bottom ran the text to the physical page edge. 0.35" is the
        # widest that costs nothing: MASTER caps at 9.25pt anywhere in 0.30-0.40,
        # because its limit is a page-break block, not continuous vertical space.
        s.top_margin = s.bottom_margin = Inches(vmargin)
        s.left_margin = s.right_margin = Inches(hmargin)
        st = self.doc.styles["Normal"]
        st.font.name = FONT; st.font.size = Pt(body_pt)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        _tight(self.doc.styles["Normal"].paragraph_format and self.doc.add_paragraph(), 0, 0)
        self.doc.paragraphs[-1]._p.getparent().remove(self.doc.paragraphs[-1]._p)
        self.num_id = make_numbering(self.doc)

    @property
    def right_tab(self):
        return Inches(8.5 - 2 * self.hmargin)

    # -- blocks ------------------------------------------------------------
    def header(self, name, contact):
        p = self.doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _tight(p, 0, 0)
        _set_font(p.add_run(name), self.name_pt, bold=True)
        p2 = self.doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _tight(p2, 0, 3)
        _set_font(p2.add_run(contact), self.body_pt)

    def section(self, title):
        p = self.doc.add_paragraph(); _tight(p, self.gap_section, 2.5)
        _set_font(p.add_run(title), self.head_pt, bold=True, smallcaps=True)
        _bottom_rule(p)

    def entry(self, left, right, subtitle=None):
        p = self.doc.add_paragraph(); _tight(p, self.gap_entry, 0)
        p.paragraph_format.tab_stops.add_tab_stop(self.right_tab, WD_TAB_ALIGNMENT.RIGHT)
        _set_font(p.add_run(left), self.body_pt, bold=True)
        if right:
            _set_font(p.add_run("\t" + right), self.body_pt, bold=True)
        if subtitle:
            q = self.doc.add_paragraph(); _tight(q, 0, 0)
            _runs(q, subtitle, self.body_pt, italic=True)   # GPA 3.9 / 4.0 goes bold-italic

    def entry_split(self, org, loc, subtitle, dates):
        """Banking-template header (MASTER, 2026-11-03, Kenneth: "move the location to far
        right where the dates are"): org left + location right on line 1, title left + dates
        right on line 2. Same two lines as entry() with a subtitle, so it costs no height."""
        p = self.doc.add_paragraph(); _tight(p, self.gap_entry, 0)
        p.paragraph_format.tab_stops.add_tab_stop(self.right_tab, WD_TAB_ALIGNMENT.RIGHT)
        _set_font(p.add_run(org), self.body_pt, bold=True)
        if loc:
            _set_font(p.add_run("\t" + loc), self.body_pt, bold=True)
        q = self.doc.add_paragraph(); _tight(q, 0, 0)
        q.paragraph_format.tab_stops.add_tab_stop(self.right_tab, WD_TAB_ALIGNMENT.RIGHT)
        _runs(q, subtitle or "", self.body_pt, italic=True)
        if dates:
            _set_font(q.add_run("\t" + dates), self.body_pt, bold=True)

    def line(self, text, bold=False, italic=False, lead=None):
        p = self.doc.add_paragraph(); _tight(p, 0, 0)
        if lead:
            _set_font(p.add_run(lead), self.body_pt, bold=True)
        if bold:
            _set_font(p.add_run(text), self.body_pt, bold=True, italic=italic)
        else:
            _runs(p, text, self.body_pt, italic=italic)

    def bullets(self, items):
        for t in items:
            p = self.doc.add_paragraph(); _tight(p, 0, 0)
            _bullet(p, self.num_id)
            p.paragraph_format.left_indent = Pt(12.25)
            p.paragraph_format.first_line_indent = Pt(-8.65)
            _runs(p, t, self.body_pt)

    def bullets_lead(self, pairs):
        """pairs = [(bold_lead, rest), ...]"""
        for lead, rest in pairs:
            p = self.doc.add_paragraph(); _tight(p, 0, 0)
            _bullet(p, self.num_id)
            p.paragraph_format.left_indent = Pt(12.25)
            p.paragraph_format.first_line_indent = Pt(-8.65)
            _set_font(p.add_run(lead), self.body_pt, bold=True)
            _runs(p, rest, self.body_pt)

    def save(self, path):
        # Retry on a transient lock. fit.py re-saves the SAME path once per size step
        # and opens it in Word between steps to count pages; Word's Close is not always
        # synchronous, so the next save can land while the handle is still held and
        # python-docx raises PermissionError. It is a race, not a real conflict -- the
        # file is free again within a second. Word genuinely open on the file (Kenneth
        # reading a variant) outlasts the retries and still raises, which is correct:
        # that one needs a human to close it, and the message says which file.
        last = None
        for attempt in range(6):
            try:
                self.doc.save(path)
                return path
            except PermissionError as e:
                last = e
                time.sleep(0.4 * (attempt + 1))
        raise PermissionError(
            "%s is locked after 6 attempts -- close it in Word and re-run" % path) from last
