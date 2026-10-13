"""Build Kenneth's STRL slides 9-12 into a copy of the team deck, in the deck's own template.

Every number comes from deck/numbers.json, which build_numbers.py reads from the model of record
(STRL_PE_Comps_DCF_v7.xlsx, recalculated; Street inputs = Bloomberg as of 10/7/26).

Input : deck/2026-10-13-team-deck-snapshot-2311.pptx (read-only copy of Nicholas's deck), deck/numbers.json
Output: deck/2026-10-13-Sterling-Pitchdeck-Ken-9-12.pptx (full deck, only slides 9-12 changed)
        deck/2026-10-13-Ken-slides-9-12-only.pptx (the four slides alone, for Reuse Slides)
Run   : py build_numbers.py && py build_slides.py
"""
import json
import os

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_THEME_COLOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '2026-10-13-team-deck-snapshot-2311.pptx')
OUT = os.path.join(HERE, '2026-10-13-Sterling-Pitchdeck-Ken-9-12.pptx')
OUT4 = os.path.join(HERE, '2026-10-13-Ken-slides-9-12-only.pptx')
N = json.load(open(os.path.join(HERE, 'numbers.json'), encoding='utf-8'))

NAVY, BLUE, LBLUE, GRAY, ORANGE = '003263', '0060A9', '51AADF', '8D9093', 'F15D22'
TBL_BODY, TBL_ALT, SALMON, PALE, MEANROW = 'E7EAF1', 'F3F5F9', 'FCDFD3', 'D6EBFF', 'D9DEE8'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'

# Template panel fills (slide 7) and the shape style they share.
FILL_P1 = ('tx2', 10000, 90000)       # D6EBFF
FILL_P2 = ('accent2', 40000, 60000)   # B9DDF2
FILL_P3 = ('tx2', 25000, 75000)       # 99CCFF
STYLE_XML = ('<p:style xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="%s">'
             '<a:lnRef idx="2"><a:schemeClr val="accent2"><a:shade val="15000"/></a:schemeClr></a:lnRef>'
             '<a:fillRef idx="1"><a:schemeClr val="accent2"/></a:fillRef>'
             '<a:effectRef idx="0"><a:schemeClr val="accent2"/></a:effectRef>'
             '<a:fontRef idx="minor"><a:schemeClr val="lt1"/></a:fontRef></p:style>') % A
MINUS = '−'


# ---------------------------------------------------------------- formatting
def fx(v, d=1):
    return ('%.' + str(d) + 'fx') % v


def fpct(v, d=1, sign=False):
    s = ('%+.' + str(d) + 'f%%') if sign else ('%.' + str(d) + 'f%%')
    return (s % (v * 100)).replace('-', MINUS)


def spct(v, d=1):
    return fpct(v, d, sign=True)


def fusd(v, d=0):
    s = ('$%s' % ('{:,.%df}' % d).format(abs(v)))
    return (MINUS + s) if v < 0 else s


def pts(v, d=1):
    return (('%+.' + str(d) + 'f pts') % (v * 100)).replace('-', MINUS)


def mm(v):
    return '{:,.0f}'.format(v)


# ---------------------------------------------------------------- shape helpers
def _remove_fills(spPr):
    for tag in ('a:solidFill', 'a:noFill', 'a:gradFill', 'a:pattFill', 'a:blipFill'):
        for el in spPr.findall(qn(tag)):
            spPr.remove(el)


def _scheme_fill(val, lum_mod=None, lum_off=None):
    sf = etree.Element(qn('a:solidFill'))
    sc = etree.SubElement(sf, qn('a:schemeClr'), val=val)
    if lum_mod is not None:
        etree.SubElement(sc, qn('a:lumMod'), val=str(lum_mod))
        etree.SubElement(sc, qn('a:lumOff'), val=str(lum_off))
    return sf


def _rgb_fill(hexv):
    sf = etree.Element(qn('a:solidFill'))
    etree.SubElement(sf, qn('a:srgbClr'), val=hexv)
    return sf


def _insert_fill(spPr, fill_el):
    _remove_fills(spPr)
    spPr.find(qn('a:prstGeom')).addnext(fill_el)


def _template_style(sp):
    old = sp.find(qn('p:style'))
    if old is not None:
        sp.remove(old)
    sp.find(qn('p:spPr')).addnext(etree.fromstring(STYLE_XML))


def add_run(p, text, size, bold=False, italic=False, color=None, theme=None):
    r = p.add_run()
    r.text = text
    f = r.font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    if theme is not None:
        f.color.theme_color = theme
    elif color is not None:
        f.color.rgb = RGBColor.from_string(color)
    return r


def bullet(p, marL=228600):
    pPr = p._p.get_or_add_pPr()
    pPr.set('marL', str(marL))
    pPr.set('indent', str(-marL))
    for tag in ('a:buNone', 'a:buChar', 'a:buFontTx', 'a:buAutoNum'):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    etree.SubElement(pPr, qn('a:buFontTx'))
    etree.SubElement(pPr, qn('a:buChar'), char='-')


def no_bullet(p):
    etree.SubElement(p._p.get_or_add_pPr(), qn('a:buNone'))


def rounded(slide, x, y, w, h, fill=None, rgb=None, name=None, adj=9000):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        shp.name = name
    sp = shp._element
    spPr = sp.find(qn('p:spPr'))
    _insert_fill(spPr, _rgb_fill(rgb) if rgb else _scheme_fill(*fill))
    _template_style(sp)
    av = spPr.find(qn('a:prstGeom')).find(qn('a:avLst'))
    for g in av.findall(qn('a:gd')):
        av.remove(g)
    etree.SubElement(av, qn('a:gd'), name='adj', fmla='val %d' % adj)
    return shp


def panel(slide, x, y, w, h, fill, header=None, bullets=(), head_size=15, body_size=13.5, rgb=None, name=None):
    """Rounded panel in the deck's pillar-slide style: left-aligned header + '-' bullets, navy text."""
    shp = rounded(slide, x, y, w, h, fill=fill, rgb=rgb, name=name)
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = Inches(0.16)
    tf.margin_top = Inches(0.10)
    tf.margin_bottom = Inches(0.08)
    tf.paragraphs[0].alignment = PP_ALIGN.LEFT
    first = True
    if header:
        p = tf.paragraphs[0]
        no_bullet(p)
        add_run(p, header, head_size, bold=True, theme=MSO_THEME_COLOR.TEXT_2)
        first = False
    for b in bullets:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = PP_ALIGN.LEFT
        bullet(p)
        p.space_before = Pt(5)
        add_run(p, b, body_size, theme=MSO_THEME_COLOR.TEXT_2)
    return shp


def textbox(slide, x, y, w, h, lines, size=10, italic=True, color=None, align=PP_ALIGN.LEFT, bold=False,
            anchor=MSO_ANCHOR.TOP, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    for i, line in enumerate(lines if isinstance(lines, (list, tuple)) else [lines]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        segs = line if isinstance(line, (list, tuple)) else [(line,)]
        for seg in segs:
            txt = seg[0]
            sz = seg[1] if len(seg) > 1 else size
            bd = seg[2] if len(seg) > 2 else bold
            col = seg[3] if len(seg) > 3 else color
            add_run(p, txt, sz, bold=bd, italic=italic, color=col, theme=None if col else MSO_THEME_COLOR.TEXT_2)
    return tb


def note_box(slide, x, y, w, h, lines, size=11):
    """Slide 7's italic note box: pale slate fill, navy outline."""
    tb = textbox(slide, x, y, w, h, lines, size=size, italic=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    spPr = tb._element.find(qn('p:spPr'))
    _insert_fill(spPr, _scheme_fill('accent5', 20000, 80000))
    ln = etree.SubElement(spPr, qn('a:ln'))
    ln.append(_scheme_fill('tx2'))
    return tb


def _cell_lines(tc, color='FFFFFF', w=12700):
    tcPr = tc.get_or_add_tcPr()
    for tag in ('a:lnL', 'a:lnR', 'a:lnT', 'a:lnB'):
        for el in tcPr.findall(qn(tag)):
            tcPr.remove(el)
    for i, tag in enumerate(('a:lnL', 'a:lnR', 'a:lnT', 'a:lnB')):
        ln = etree.Element(qn(tag), w=str(w), cap='flat', cmpd='sng', algn='ctr')
        ln.append(_rgb_fill(color))
        etree.SubElement(ln, qn('a:prstDash'), val='solid')
        tcPr.insert(i, ln)


def table(slide, x, y, col_w, row_h, data, header_fill=BLUE, size=11, head_size=11, fills=None, bold_rows=(),
          bold_cells=(), cell_fills=None, text_colors=None, name=None, head_h=None):
    rows, cols = len(data), len(data[0])
    total_h = (head_h or row_h) + row_h * (rows - 1)
    gf = slide.shapes.add_table(rows, cols, Inches(x), Inches(y), Inches(sum(col_w)), Inches(total_h))
    if name:
        gf.name = name
    tbl = gf.table
    tbl.first_row = False
    tbl.horz_banding = False
    for j, wv in enumerate(col_w):
        tbl.columns[j].width = Inches(wv)
    for i in range(rows):
        tbl.rows[i].height = Inches(head_h if (i == 0 and head_h) else row_h)
        for j in range(cols):
            c = tbl.cell(i, j)
            c.margin_left = c.margin_right = Inches(0.06)
            c.margin_top = c.margin_bottom = Inches(0.02)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = c.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
            txt = data[i][j]
            if i == 0:
                fill = header_fill
                add_run(p, txt, head_size, bold=True, color='FFFFFF')
            else:
                fill = fills[i] if (fills and i in fills) else (TBL_BODY if i % 2 else TBL_ALT)
                if cell_fills and (i, j) in cell_fills:
                    fill = cell_fills[(i, j)]
                add_run(p, txt, size, bold=(i in bold_rows) or ((i, j) in bold_cells),
                        color=(text_colors or {}).get((i, j), '333132'))
            c.fill.solid()
            c.fill.fore_color.rgb = RGBColor.from_string(fill)
            _cell_lines(c._tc)
    return gf


def set_title(slide, text):
    # The deck's title placeholder has idx 100, so shapes.title (idx 0) can't see it.
    t = [s for s in slide.placeholders if s.placeholder_format.type == 1][0]
    t.left, t.top, t.width, t.height = Inches(0.60), Inches(0.14), Inches(12.13), Inches(0.57)
    p = t.text_frame.paragraphs[0]
    runs = p.runs
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    for extra in t.text_frame.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)


def body_placeholders(slide):
    return [s for s in slide.placeholders if s.placeholder_format.type == 2]


def set_source(slide, text):
    src = [s for s in body_placeholders(slide) if s.top > Inches(6.5)][0]
    p = src.text_frame.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    p.add_run().text = text


def clear_brief(slide):
    for s in list(slide.shapes):
        if s.shape_type == 13:  # picture: Nicholas's pasted brief on slide 9
            s._element.getparent().remove(s._element)
    for s in body_placeholders(slide):
        if s.top < Inches(6.5):
            s._element.getparent().remove(s._element)


def operator(slide, x, y, w, h, ch):
    return textbox(slide, x, y, w, h, [ch], size=26, italic=False, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def stat_box(slide, x, y, w, h, big, small, emphasize=False):
    shp = rounded(slide, x, y, w, h, fill=('accent1', None, None) if emphasize else FILL_P1)
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.06)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_run(p, big, 26, bold=True, color='FFFFFF' if emphasize else None, theme=None if emphasize else MSO_THEME_COLOR.TEXT_2)
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    add_run(p2, small, 11, color='FFFFFF' if emphasize else None, theme=None if emphasize else MSO_THEME_COLOR.TEXT_2)
    return shp


def style_chart(ch, title):
    ch.font.size = Pt(10)
    ch.font.name = 'Calibri'
    ch.font.color.rgb = RGBColor.from_string('595959')
    ch.has_title = True
    ch.chart_title.text_frame.text = title
    for r in ch.chart_title.text_frame.paragraphs[0].runs:
        r.font.size = Pt(13)
        r.font.bold = False
        r.font.color.rgb = RGBColor.from_string('595959')
    va = ch.value_axis
    va.has_major_gridlines = False
    va.visible = False
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(11)
    ca.tick_labels.font.color.rgb = RGBColor.from_string('333132')
    ca.format.line.color.rgb = RGBColor.from_string('BFBFBF')
    ca.has_major_gridlines = False


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ---------------------------------------------------------------- data
price, ke, target = N['price'], N['ke'], N['target']
o, best, eq, dcf = N['ours'], N['best'], N['eqrv'], N['dcf']
comps = {c['ticker']: c for c in N['comps']}
strl, eme, mtz, fix = comps['STRL'], comps['EME'], comps['MTZ'], comps['FIX']
mean, vs = N['mean'], N['vs_mean']
cross = {c['key']: c for c in N['cross']}
scen = {s['name']: s for s in N['scenarios']}
alt = {a['label'].split(' (')[0]: a for a in N['alt_probs']}
roll = 1 + ke
wage10 = [w for w in N['wage']['shocks'] if abs(w['rate'] - 0.10) < 1e-9][0]
pe_mean27 = mean['pe27']
growth_rank = sorted([c['eps_g'] for c in N['comps']], reverse=True).index(strl['eps_g']) + 1
growth_word = {1: 'Fastest', 2: 'Second-fastest', 3: 'Third-fastest'}.get(growth_rank, 'Top-half')

prs = Presentation(SRC)
s9, s10, s11, s12 = [prs.slides[i] for i in (8, 9, 10, 11)]
for s in (s9, s10, s11, s12):
    clear_brief(s)

# ================================================================ SLIDE 9: comps with EMCOR
set_title(s9, 'Comps – Priced Like EMCOR, Growing Twice as Fast')
label = {'STRL': 'Sterling (STRL)', 'EME': 'EMCOR (EME)', 'FIX': 'Comfort Systems (FIX)', 'IESC': 'IES Holdings (IESC)',
         'MYRG': 'MYR Group (MYRG)', 'MTZ': 'MasTec (MTZ)'}
data = [['', 'P/E 2026E', 'P/E 2027E', 'EV/EBITDA 2026E', 'EV/EBITDA 2027E', 'EPS Growth ’26–’27E', 'PEG 2027E',
         'LTM EBITDA Margin']]
for c in N['comps']:
    data.append([label[c['ticker']], fx(c['pe26']), fx(c['pe27']), fx(c['ev26']), fx(c['ev27']), fpct(c['eps_g']),
                 '%.2f' % c['peg'], fpct(c['ebitda_m'])])
data.append(['Peer mean (excl. STRL)', fx(mean['pe26']), fx(mean['pe27']), fx(mean['ev26']), fx(mean['ev27']), fpct(mean['eps_g']),
             '%.2f' % mean['peg'], fpct(mean['ebitda_m'])])
data.append(['STRL vs. peer mean', spct(vs['pe26']), spct(vs['pe27']), spct(vs['ev26']), spct(vs['ev27']), pts(vs['eps_g_pts']),
             spct(vs['peg']), pts(strl['ebitda_m'] - mean['ebitda_m'])])
fills = {1: PALE, 2: SALMON, 7: MEANROW, 8: MEANROW}
table(s9, 0.60, 0.92, [1.96, 0.82, 0.82, 0.92, 0.92, 0.92, 0.80, 1.00], 0.31, data, size=11.5, head_size=10.5, fills=fills,
      bold_rows=(1, 7, 8), head_h=0.50, name='Comps table')
textbox(s9, 0.60, 3.98, 8.16, 0.42,
        'P/E: Bloomberg BEst (IESC calendarized to December). EV/EBITDA: model EV at the 10/7 close, JV partners at market value, over '
        'BEst EBITDA; Bloomberg’s own screen shows STRL at 13.98x vs. a 14.33x mean. EPS growth = 2026E ÷ 2027E P/E − 1.',
        size=9.5)

panel(s9, 9.00, 0.92, 3.73, 3.02, FILL_P3, header='Sterling vs. EMCOR, 2027E', name='EMCOR panel')
mini = [['', 'STRL', 'EME'],
        ['P/E', fx(strl['pe27']), fx(eme['pe27'])],
        ['EV/EBITDA', fx(strl['ev27']), fx(eme['ev27'])],
        ['EPS growth', fpct(strl['eps_g']), fpct(eme['eps_g'])],
        ['EBITDA margin', fpct(strl['ebitda_m']), fpct(eme['ebitda_m'])]]
table(s9, 9.16, 1.40, [1.35, 1.01, 1.01], 0.30, mini, size=12, head_size=11, fills={i: 'FFFFFF' for i in range(1, 5)},
      bold_cells={(i, 1) for i in range(1, 5)}, name='EMCOR mini table')
textbox(s9, 9.10, 3.02, 3.53, 0.80, [[('Same P/E, ', 15, True), ('%.1fx' % (strl['eps_g'] / eme['eps_g']), 15, True, BLUE),
                                     (' the EPS growth', 15, True)]], italic=False, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

panel(s9, 0.60, 4.48, 5.95, 2.30, FILL_P1, header='Cheapest Growth in the Set', bullets=[
    '%s below the peer mean on 2027E P/E (%s vs. %s)' % (fpct(-vs['pe27']), fx(strl['pe27']), fx(mean['pe27'])),
    '%s EPS growth in the set: %s vs. a %s mean' % (growth_word, fpct(strl['eps_g']), fpct(mean['eps_g'])),
    'PEG of %.2f vs. a %.2f mean; only MasTec (%.2f) is lower' % (strl['peg'], mean['peg'], mtz['peg']),
    'At %s, STRL trades at %s our 2027E EPS of %s' % (fusd(price, 2), fx(N['pe_on_our_eps_at_price']), fusd(o['eps27'], 2)),
], body_size=13, name='Takeaway 1')
panel(s9, 6.78, 4.48, 5.95, 2.30, FILL_P2, header='The EV/EBITDA Premium Is Margin', bullets=[
    '%s above the mean on 2027E EV/EBITDA (%s vs. %s), counting the JV partners at market value' % (
        fpct(vs['ev27']), fx(strl['ev27']), fx(mean['ev27'])),
    'EBITDA margin of %s vs. %s for peers explains the premium' % (
        fpct(strl['ebitda_m']), fpct(mean['ebitda_m'])),
    'STRL’s forward P/E premium to Bloomberg’s broad comps is %.1f%%, '
    'below its 2-year average of %.1f%%' % (eq['bf_pe_prem'], eq['bf_pe_prem_2y']),
], body_size=13, name='Takeaway 2')
set_source(s9, 'Source: Bloomberg BI Peers, BEst and EQRV as of 10/7/2026; team model v7 (Comps); LTM margins from company filings. '
               'Peer mean = EME, FIX, IESC, MYRG, MTZ.')
notes(s9, (
    'Message: on Bloomberg 2027E estimates, Sterling trades at EMCOR’s P/E while growing EPS about twice as fast.\n'
    '- P/E 2027E %s vs EMCOR %s; the peer mean is %s, so STRL sits %s below it.\n'
    '- Growth %s vs %s for EMCOR (Bloomberg FY1/FY2). PEG %.2f vs %.2f.\n'
    'EV/EBITDA question: on our EV, which values the JV partners’ stake at market, STRL is %s vs a %s mean (a %s premium). '
    'On Bloomberg’s screen, which uses book NCI, it is 13.98x vs 14.33x, a 2.4%% discount. Either way the gap is small, and STRL’s '
    'EBITDA margin (%s vs %s) explains it.\n'
    'The target assumes no re-rating. STRL’s premium to Bloomberg’s broad comp set is %.1f%% vs a %.1f%% 2-year average '
    '(EQRV), which is why the target holds STRL at the peer-mean multiple.\n'
    'Slide 7 quotes blended-forward P/E from EQRV (%.1fx vs %.1fx for EMCOR); this slide uses calendar 2027E. Same conclusion.') % (
    fx(strl['pe27'], 2), fx(eme['pe27'], 2), fx(mean['pe27'], 2), fpct(-vs['pe27']), fpct(strl['eps_g']), fpct(eme['eps_g']),
    strl['peg'], eme['peg'], fx(strl['ev27']), fx(mean['ev27']), fpct(vs['ev27']), fpct(strl['ebitda_m']), fpct(mean['ebitda_m']),
    eq['bf_pe_prem'], eq['bf_pe_prem_2y'], eq['strl_bf_pe'], eq['eme_bf_pe']))

# ================================================================ SLIDE 10: our 2027 estimates
set_title(s10, 'Our 2027 Estimates – Ahead of the Street on Revenue, In Line on EPS')
ar = N['adj_ratio']
eb = (o['ebitda26'] * ar, o['ebitda27'] * ar)
d10 = [['', '2026E Ours', '2026E BEst', 'Diff.', '2027E Ours', '2027E BEst', 'Diff.'],
       ['Revenue ($mm)', mm(o['rev26']), mm(best['rev26']), spct(o['rev26'] / best['rev26'] - 1), mm(o['rev27']), mm(best['rev27']),
        spct(o['rev27'] / best['rev27'] - 1)],
       ['Gross margin', fpct(o['gm26'], 2), fpct(best['gm26'], 2), pts(o['gm26'] - best['gm26'], 2), fpct(o['gm27'], 2),
        fpct(best['gm27'], 2), pts(o['gm27'] - best['gm27'], 2)],
       ['Adj. EBITDA ($mm)†', mm(eb[0]), mm(best['ebitda26']), spct(eb[0] / best['ebitda26'] - 1), mm(eb[1]), mm(best['ebitda27']),
        spct(eb[1] / best['ebitda27'] - 1)],
       ['Adj. EPS', fusd(o['eps26'], 2), fusd(best['eps26'], 2), spct(o['eps26'] / best['eps26'] - 1), fusd(o['eps27'], 2),
        fusd(best['eps27'], 2), spct(o['eps27'] / best['eps27'] - 1)]]
cf = {(i, j): PALE for i in range(1, 5) for j in (1, 4)}
table(s10, 0.60, 0.92, [1.75, 0.95, 0.95, 0.90, 0.95, 0.95, 0.90], 0.42, d10, size=12, head_size=11, cell_fills=cf,
      bold_cells={(i, j) for i in range(1, 5) for j in (1, 4)}, name='Estimates table')
textbox(s10, 0.60, 3.08, 7.35, 0.42,
        '† BEst EBITDA is company-adjusted (FY25: $%.0fmm adjusted vs. $%.0fmm GAAP). The model’s GAAP EBITDA (EBIT + D&A) '
        'is shown on that basis (× %.3f).' % (o['adj_ebitda25'], o['gaap_ebitda25'], ar), size=9.5)

cd = CategoryChartData()
cd.categories = ['2025A', '2026E', '2027E']
cd.add_series('Team model', (o['rev25'], o['rev26'], o['rev27']))
cd.add_series('Bloomberg BEst', (o['rev25'], best['rev26'], best['rev27']))
gfc = s10.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(8.20), Inches(0.80), Inches(4.55), Inches(2.75), cd)
gfc.name = 'Revenue chart'
ch = gfc.chart
style_chart(ch, 'Revenue ($mm)')
ch.has_legend = True
ch.legend.position = XL_LEGEND_POSITION.BOTTOM
ch.legend.include_in_layout = False
ch.legend.font.size = Pt(10)
pl = ch.plots[0]
pl.gap_width = 60
pl.overlap = -8
pl.has_data_labels = True
dl = pl.data_labels
dl.number_format = '#,##0'
dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size = Pt(10)
ch.value_axis.maximum_scale = 6200
ch.value_axis.minimum_scale = 0
for s_, col in zip(pl.series, (BLUE, '9FB4C7')):
    s_.format.fill.solid()
    s_.format.fill.fore_color.rgb = RGBColor.from_string(col)

sh26, sh27 = o['einfra26'] / o['rev26'], o['einfra27'] / o['rev27']
panel(s10, 0.60, 3.68, 3.86, 3.10, FILL_P1, header='Backlog Burn Drives Revenue', bullets=[
    'E-Infrastructure grows %d%% in 2026E and %d%% in 2027E, rising from %d%% to %d%% of revenue' % (
        round(o['einfra_g26'] * 100), round(o['einfra_g27'] * 100), round(sh26 * 100), round(sh27 * 100)),
    'Starts from $%.2fB of remaining performance obligations at 6/30, %.2fx LTM revenue' % (o['rpo'] / 1000, o['rpo_x_ltm_rev']),
    'Signed backlog converts at Sterling’s ~29% quarterly average (slide 6)',
    '2027E revenue %s above BEst is the core of our variant view' % fpct(o['rev27'] / best['rev27'] - 1),
], body_size=13, name='Driver 1')
panel(s10, 4.73, 3.68, 3.86, 3.10, FILL_P2, header='Mix Sets the Margin', bullets=[
    'Gross margin %s in 2026E (guide midpoint) and %s in 2027E as E-Infra’s share grows' % (fpct(o['gm26'], 2), fpct(o['gm27'], 2)),
    'At or below BEst (%s), so the beat comes from volume' % fpct(best['gm27'], 2),
    'Segment margins held at FY25 levels, so CEC margin gains (+300-500 bps, slide 7) are upside',
    'Each 1 pt of 2027–30E gross margin is worth ~$%d/share in our DCF' % round(dcf['gm_sens']),
], body_size=13, name='Driver 2')
panel(s10, 8.86, 3.68, 3.87, 3.10, FILL_P3, header='Labor Is Priced In', bullets=[
    'G&A steps up from %s to %s of revenue in 2027E, above the Street’s ~5.2%%' % (fpct(o['ga26']), fpct(o['ga27'])),
    'EBIT margin still widens, %s → %s' % (fpct(o['ebit_m26']), fpct(o['ebit_m27'])),
    'Even after slide 8’s 10%% wage shock (−%s), 2027E EPS is %s' % (
        fusd(wage10['eps_hit'], 2), fusd(wage10['eps_after'], 2)),
    'A bigger shock sits in our bear case (slide 12)',
], body_size=13, name='Driver 3')
set_source(s10, 'Source: Bloomberg BEst consensus as of 10/7/2026 (Financial Statements export; EBITDA and gross margin estimates); '
                'team model v7; FY2025 10-K (2025A revenue).')
notes(s10, (
    'Message: the edge is volume from signed backlog; margins sit at or below the Street. 2027E revenue is %s above Bloomberg; adjusted EPS only %s.\n'
    'Q&A trap, "revenue +5%% but EPS +1%%?": the extra revenue comes in at E-Infra margins and we run G&A at 6.0%% of revenue against '
    'the Street’s ~5.2%% (Bloomberg financial statements, 10/7). On GAAP operating EPS we sit below the Street ($%.2f vs ~$23.81); '
    'adjusted EPS lands in line through the amortization add-back ($%.2f) and interest income on net cash ($%.2f). The JV partners’ '
    'share (~%.1f%% of earnings) also comes out before EPS. We would rather be conservative on overhead.\n'
    'EBITDA basis: Bloomberg’s FY25 EBITDA ($%.0fmm) is the company’s adjusted figure; the model builds GAAP EBITDA ($%.0fmm). '
    'We gross ours up by the FY25 ratio so the comparison is like for like.\n'
    'Gross margin: ours %s (2027E) vs Bloomberg %s.') % (
    fpct(o['rev27'] / best['rev27'] - 1), fpct(o['eps27'] / best['eps27'] - 1), o['gaap_eps27_ex_nii'], o['adj_gap'], o['nii27'],
    o['nci_s'] * 100, o['adj_ebitda25'], o['gaap_ebitda25'], fpct(o['gm27'], 2), fpct(best['gm27'], 2)))

# ================================================================ SLIDE 11: valuation
set_title(s11, 'Valuation – Peer P/E on Our 2027E EPS Gives a %s Target' % fusd(target))
bw, ow, y0, bh = 2.05, 0.47, 0.88, 1.12
xs = [0.60]
for _ in range(4):
    xs.append(xs[-1] + bw + ow)
stat_box(s11, xs[0], y0, bw, bh, fusd(o['eps27'], 2), 'Our 2027E adj. EPS')
operator(s11, xs[0] + bw, y0, ow, bh, '×')
stat_box(s11, xs[1], y0, bw, bh, fx(pe_mean27), 'Peer-mean 2027E P/E (Bloomberg)')
operator(s11, xs[1] + bw, y0, ow, bh, '=')
stat_box(s11, xs[2], y0, bw, bh, fusd(N['today27']), 'Value today')
operator(s11, xs[2] + bw, y0, ow, bh, '×')
stat_box(s11, xs[3], y0, bw, bh, '%.3f' % roll, 'One year at the %.1f%% cost of equity' % (ke * 100))
operator(s11, xs[3] + bw, y0, ow, bh, '=')
stat_box(s11, xs[4], y0, bw, bh, fusd(target), '12-month target, %s' % spct(N['upside']), emphasize=True)

panel(s11, 0.60, 2.22, 5.80, 1.72, FILL_P1, header='Why P/E at the Peer Mean', bullets=[
    'This group is priced on earnings; P/E is the yardstick on slides 7 and 9',
    'Mean of EME, FIX, IESC, MYRG, MTZ: no premium for Sterling’s faster growth',
    '%s uses our EPS only and sits %s below the Street’s $822' % (fusd(target), fpct(-N['vs_street_target'], 0)),
], body_size=12, head_size=14, name='Why P/E')

xc = [['Cross-check', 'Value', 'vs. $534']]
for key in ('pe27_today', 'pe26', 'ev27', 'dcf_exit', 'dcf_pgm', 'street'):
    c = cross[key]
    lab = c['label'] + ('†' if key == 'ev27' else '')
    xc.append([lab, fusd(c['value']), spct(c['vs_price'])])
tcol = {(i, 2): 'C00000' for i in range(1, len(xc)) if xc[i][2].startswith(MINUS)}
table(s11, 0.60, 4.07, [3.85, 0.90, 1.05], 0.30, xc, size=11, head_size=11, text_colors=tcol, name='Cross-checks')
textbox(s11, 0.60, 6.20, 5.80, 0.58,
        '† BEst multiples on our GAAP EBITDA; on the same adjusted basis it is %s. The perpetuity-growth DCF is %d%% terminal value '
        'and moves $%d/share per point of WACC, so we treat it as the floor.' % (
            fusd(N['ev27_adj_basis']), round(dcf['tv_share_pgm'] * 100), round(dcf['wacc_sens'])), size=9.5)

gcols = N['grid_cols']
glabels = ['Fixed', '25th pct', 'Median', 'Peer mean', '75th pct', 'Fixed']
grid = [['2027E EPS'] + ['%s\n%s' % (fx(p_), lab) for p_, lab in zip(gcols, glabels)]]
for r_ in N['grid_rows']:
    lab = 'Base' if abs(r_['delta']) < 1e-9 else ('%+.0f%%' % (r_['delta'] * 100)).replace('-', MINUS)
    grid.append(['%s  %s' % (lab, fusd(r_['eps'], 2))] + [fusd(x) for x in r_['cells']])
gfill, gcol, gbold = {}, {}, set()
base_row = [i for i, r_ in enumerate(N['grid_rows'], start=1) if abs(r_['delta']) < 1e-9][0]
mean_col = gcols.index(pe_mean27) + 1
for i, r_ in enumerate(N['grid_rows'], start=1):
    for j, val in enumerate(r_['cells'], start=1):
        if val < price:
            gfill[(i, j)] = SALMON
gfill[(base_row, mean_col)] = BLUE
gcol[(base_row, mean_col)] = 'FFFFFF'
gbold |= {(base_row, j) for j in range(0, 7)}
textbox(s11, 6.70, 2.22, 6.03, 0.32, [[('12-Month Target Sensitivity: 2027E EPS vs. P/E Multiple', 14, True)]], italic=False)
table(s11, 6.70, 2.58, [1.25, 0.80, 0.80, 0.80, 0.80, 0.80, 0.80], 0.42, grid, size=12, head_size=10, cell_fills=gfill,
      text_colors=gcol, bold_cells=gbold, head_h=0.52, name='Sensitivity grid')
floor = min(min(r_['cells']) for r_ in N['grid_rows'])
note_box(s11, 6.70, 5.32, 6.03, 0.80, [
    '%d of 30 cells clear today’s $534. The floor is %s (shaded): EPS 10%% below ours at 20.0x, about Sterling’s own '
    'multiple today on Street EPS (%s).' % (N['grid_count_ok'], fusd(floor), fx(strl['pe27']))], size=11)
set_source(s11, 'Source: Bloomberg BI Peers, BEst and ANR as of 10/7/2026; team model v7 (Summary, Comps, DCF, Scenarios). '
                'Cost of equity %.2f%%. Grid values rounded to $5.' % (ke * 100))
notes(s11, (
    'Build: %s our 2027E adjusted EPS x %s peer-mean 2027E P/E (Bloomberg BI Peers, 10/7) = %s today; x (1 + %.2f%% cost of equity) '
    '= %s, rounded to %s. Upside %s vs %s.\n'
    'Why the target sits above the cross-checks: P/E 2027E is %s today and becomes %s only after rolling one year at the cost of '
    'equity, the standard 12-month convention (no dividend).\n'
    'EV/EBITDA 2027E at the peer mean gives %s on our GAAP EBITDA (%s on Bloomberg’s adjusted basis). STRL’s EV carries the JV '
    'partners’ stake, so EBITDA multiples understate it relative to P/E.\n'
    'DCF: exit %s, perpetuity growth %s. The perpetuity value is %d%% terminal value and moves about $%d per point of WACC; it implies only '
    '%.1fx our 2027E EPS.\n'
    'Street: Bloomberg consensus target $822 (9 Buy / 0 Hold / 0 Sell). We are %s below it.') % (
    fusd(o['eps27'], 2), fx(pe_mean27, 2), fusd(N['today27'], 2), ke * 100, fusd(N['today27'] * roll, 2), fusd(target), spct(N['upside']),
    fusd(price, 2), fusd(N['today27']), fusd(target), fusd(cross['ev27']['value']), fusd(N['ev27_adj_basis']), fusd(cross['dcf_exit']['value']),
    fusd(cross['dcf_pgm']['value']), round(dcf['tv_share_pgm'] * 100), round(dcf['wacc_sens']), dcf['pgm_implied_pe_ours'],
    fpct(-N['vs_street_target'], 0)))

# ================================================================ SLIDE 12: probability-weighted return
set_title(s12, 'Probability-Weighted Return – %s Expected Value, %s' % (fusd(N['expected_price'], 2), spct(N['expected_return'])))
bull_pe = N['grid_cols'][-1]
cards = [
    ('Bear', SALMON, None, ORANGE, [
        'The market prices STRL on our conservative DCF: perpetuity-growth value %s today (3.0%% growth), rolled 12 months' % fusd(scen['Bear']['today']),
        'That is ~%.0fx our 2027E EPS, below every peer (MasTec %s)' % (dcf['pgm_implied_pe_ours'], fx(mtz['pe27'])),
        'Path there: the mix thesis breaks (slide 7) and backlog stops refilling (slide 6)']),
    ('Base', None, FILL_P2, BLUE, [
        'Our 2027E adjusted EPS of %s' % fusd(o['eps27'], 2),
        'Peer-mean 2027E P/E of %s (Bloomberg)' % fx(pe_mean27),
        'Rolled forward one year at the %.1f%% cost of equity' % (ke * 100),
        'Same build as slide 11, with no consensus input']),
    ('Bull', None, FILL_P3, NAVY, [
        'EPS 5%% above ours (%s): CEC margin +300-500 bps (slide 7), which our base excludes' % fusd(o['eps27'] * 1.05, 2),
        'Re-rates to %s (PEG %.2f), still below Comfort Systems’ %s' % (fx(bull_pe), bull_pe / (strl['eps_g'] * 100), fx(fix['pe27'])),
        'New awards keep landing at $1.2–1.7B a quarter (slide 6)']),
]
cx0, cw, cg = 0.60, 3.86, 0.27
for k, (nm, rgb, fill, pcol, bl) in enumerate(cards):
    s_ = scen[nm]
    shp = panel(s12, cx0 + k * (cw + cg), 0.88, cw, 3.12, fill, rgb=rgb, name='%s card' % nm)
    tf = shp.text_frame
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    no_bullet(p)
    add_run(p, '%s Case' % nm, 15, bold=True, theme=MSO_THEME_COLOR.TEXT_2)
    add_run(p, '   |   %d%% probability' % round(s_['prob'] * 100), 13, theme=MSO_THEME_COLOR.TEXT_2)
    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.LEFT
    no_bullet(p)
    p.space_before = Pt(4)
    add_run(p, fusd(s_['price']), 32, bold=True, color=pcol)
    add_run(p, '   %s' % spct(s_['ret']), 16, bold=True, theme=MSO_THEME_COLOR.TEXT_2)
    for b in bl:
        p = tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        bullet(p)
        p.space_before = Pt(5)
        add_run(p, b, 12.5, theme=MSO_THEME_COLOR.TEXT_2)

cd = CategoryChartData()
cd.categories = ['Today', 'Bear', 'Base', 'Bull', 'Expected']
cd.add_series('12-month price', (price, scen['Bear']['price'], scen['Base']['price'], scen['Bull']['price'], N['expected_price']))
gfc = s12.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.60), Inches(4.12), Inches(6.55), Inches(2.68), cd)
gfc.name = 'Scenario chart'
ch = gfc.chart
style_chart(ch, '12-Month Price by Scenario ($)')
ch.has_legend = False
pl = ch.plots[0]
pl.gap_width = 55
pl.vary_by_categories = False
pl.has_data_labels = True
dl = pl.data_labels
dl.number_format = '$#,##0'
dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size = Pt(11)
dl.font.bold = True
ch.value_axis.minimum_scale = 0
ch.value_axis.maximum_scale = 880
ser = pl.series[0]
for i, col in enumerate((GRAY, ORANGE, BLUE, NAVY, LBLUE)):
    pt_ = ser.points[i]
    pt_.format.fill.solid()
    pt_.format.fill.fore_color.rgb = RGBColor.from_string(col)
labels = (fusd(price, 2), fusd(scen['Bear']['price']), fusd(scen['Base']['price']), fusd(scen['Bull']['price']),
          fusd(N['expected_price'], 2))
for i, txt in enumerate(labels):  # label every point: a custom label on some points switches the rest off
    lab = ser.points[i].data_label
    lab.has_text_frame = True
    lab.text_frame.text = txt
    lab.position = XL_LABEL_POSITION.OUTSIDE_END
    for r in lab.text_frame.paragraphs[0].runs:
        r.font.size = Pt(11)
        r.font.bold = True

pnl = panel(s12, 7.42, 4.12, 5.31, 2.68, FILL_P1, name='Expected return panel')
tf = pnl.text_frame
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.LEFT
no_bullet(p)
add_run(p, 'Expected 12-Month Return', 15, bold=True, theme=MSO_THEME_COLOR.TEXT_2)
p = tf.add_paragraph()
p.alignment = PP_ALIGN.LEFT
no_bullet(p)
add_run(p, spct(N['expected_return']), 30, bold=True, color=BLUE)
add_run(p, '   on %s today' % fusd(price, 2), 13, theme=MSO_THEME_COLOR.TEXT_2)
lines = ['25%% × %s + 50%% × %s + 25%% × %s = %s' % (
    fusd(scen['Bear']['price']), fusd(scen['Base']['price']), fusd(scen['Bull']['price']), fusd(N['expected_price'], 2)),
    'Stays positive below a %d%% bear weight (base:bull kept 2:1)' % round(N['bear_breakeven'] * 100)]
if 'Base-heavy' in alt and 'Bear-heavy' in alt:
    lines.append('Base-heavy 20/60/20: %s; bear-heavy 40/45/15: %s' % (spct(alt['Base-heavy']['ret']), spct(alt['Bear-heavy']['ret'])))
for line in lines:
    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.LEFT
    bullet(p)
    p.space_before = Pt(4)
    add_run(p, line, 13, theme=MSO_THEME_COLOR.TEXT_2)
set_source(s12, 'Source: team model v7 (Scenarios tab); Bloomberg BI Peers, 10/7/2026. Prices rounded to $5; returns vs. $534.13. '
                'Probabilities: team estimates.')
notes(s12, (
    'Three cases, each from a named model method (Scenarios tab), so slide 12 ties to slide 11 and the model.\n'
    '- Bear %s: the market values STRL on our perpetuity-growth DCF (%s today, rolled 12 months), about %.0fx our 2027E EPS, below every peer. '
    'Covers the mix thesis breaking and backlog stalling.\n'
    '- Base %s: our estimate at the peer-mean multiple (the slide 11 target).\n'
    '- Bull %s: CEC margin recovery adds ~5%% to EPS and the multiple moves to %s, still below Comfort Systems. It is a cell in the slide 11 '
    'grid (+5%% EPS, %s).\n'
    'Probabilities 25/50/25 are the team’s judgment, set before computing the return. Expected value %s (%s). The expected return '
    'stays positive unless the bear weight exceeds %d%%, with base and bull keeping their 2:1 ratio (model Scenarios D30). '
    'If the bull stays at 25%% and only the base gives up weight, the break-even is %d%% (D29).') % (
    fusd(scen['Bear']['price']), fusd(scen['Bear']['today'], 2), dcf['pgm_implied_pe_ours'], fusd(scen['Base']['price']),
    fusd(scen['Bull']['price']), fx(bull_pe), fx(bull_pe), fusd(N['expected_price'], 2), spct(N['expected_return']),
    round(N['bear_breakeven'] * 100), round(N['bear_breakeven_bull_held'] * 100)))

prs.save(OUT)

# Four-slide copy for PowerPoint's Reuse Slides
p4 = Presentation(OUT)
lst = p4.slides._sldIdLst
for idx, sldId in reversed(list(enumerate(list(lst)))):
    if idx not in (8, 9, 10, 11):
        p4.part.drop_rel(sldId.rId)
        lst.remove(sldId)
p4.save(OUT4)
print('saved', OUT)
print('saved', OUT4)
