"""Build the LA Gathering run-of-show deck (.pptx) and one-page program (pamphlet) for Thu Nov 19, 2026.

    py build.py            # both
    py build.py slides     # just the deck
    py build.py pamphlet   # just the program

Modelled on the Soho House NY pair in Downloads (Unity Sohohouse NY.pptx, NY_ Unity Schedule.pdf), in the LA
type system. Reuses ../build.py: embedded static fonts, the layout probe, the lockup contrast check.

The deck's slides are rendered from slides.tpl.html and placed full-bleed, because none of the brand fonts
(Cormorant Garamond, Poppins, Inter) are installed on this box or likely on the presenting laptop, and live
PowerPoint text would fall back to Calibri. To change a slide, edit the template and rebuild. Each slide's text
is in its speaker notes.

Fails, and copies nothing to Downloads, on overflow, overlap, a weak lockup, a missing or Type 3 font, the wrong
page count or size, or any food word (Kenneth 11-15: no dinner or food anywhere).
"""
import importlib.util, json, os, re, shutil, sys, tempfile
import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
SUMMIT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("summit_build", os.path.join(SUMMIT, "build.py"))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

STEM = "Unity-LA-Gathering"
# The fund site's Bentonville video (2:35). Gitignored there, so a repo restore loses it: re-download from the
# Frame.io share (Download > Proxy > 1920x1080), per donate/README.md.
FILM = os.path.join(SUMMIT, "donate", "assets", "unity-summit-bentonville-1080.mp4")
FILM_URI = "https://unity-leadership-fund.vercel.app/#film"
# Kenneth 11-19: "when I actually click it I want the video to play on the PowerPoint". python-pptx's add_movie only
# writes the bare media node, so the video plays from its control bar alone. This is the timing PowerPoint writes for
# Playback > Start: When Clicked On: an interactive sequence triggered by a click ON the video shape that toggles
# play/pause (cancelBubble, so the click doesn't also advance the slide), plus the media node.
CLICK_TO_PLAY = (
    '<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:tnLst><p:par>'
    '<p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
    '<p:seq concurrent="1" nextAc="seek">'
    '<p:cTn id="2" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq">'
    '<p:stCondLst><p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cond></p:stCondLst>'
    '<p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync>'
    '<p:childTnLst><p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
    '<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
    '<p:par><p:cTn id="5" presetID="2" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="clickEffect">'
    '<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
    '<p:cmd type="call" cmd="togglePause"><p:cBhvr><p:cTn id="6" dur="1" fill="hold"/>'
    '<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:cmd>'
    '</p:childTnLst></p:cTn></p:par>'
    '</p:childTnLst></p:cTn></p:par>'
    '</p:childTnLst></p:cTn></p:par></p:childTnLst>'
    '</p:cTn>'
    '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cond></p:nextCondLst>'
    '</p:seq>'
    '<p:video><p:cMediaNode vol="80000"><p:cTn id="7" fill="hold" display="0">'
    '<p:stCondLst><p:cond delay="indefinite"/></p:stCondLst></p:cTn>'
    '<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cMediaNode></p:video>'
    '</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'
)


def click_to_play(slide, movie):
    """Swap python-pptx's bare media timing for PowerPoint's 'When Clicked On' trigger on this movie."""
    from lxml import etree
    from pptx.oxml.ns import qn
    sld = slide._element
    new = etree.fromstring(CLICK_TO_PLAY.format(spid=movie.shape_id))
    old = sld.find(qn("p:timing"))
    if old is not None:
        i = list(sld).index(old)
        sld.remove(old)
        sld.insert(i, new)
    else:  # schema order: cSld, clrMapOvr, transition, timing, extLst
        ext = sld.find(qn("p:extLst"))
        (ext.addprevious(new) if ext is not None else sld.append(new))
FOOD = re.compile(r"\b(dinner|food|meal|reception|cocktails?|drinks|catered|refreshments|appetizers|hors)\b", re.I)


def fill(tpl):
    html = open(os.path.join(HERE, tpl), encoding="utf-8").read()
    subs = {
        "{{FONTS}}": S.font_faces(),
        "{{LOCKUP}}": "data:image/svg+xml;base64," + S.b64(os.path.join(SUMMIT, "assets", "ut-lockup-reversed.svg")),
        "{{QR}}": "data:image/svg+xml;base64," + S.b64(os.path.join(SUMMIT, "donate", "Unity-LA-Donate-QR.svg")),
        "{{PHOTO_A}}": "data:image/jpeg;base64," + S.b64(os.path.join(SUMMIT, "photos", "unity-soho-panel.jpg")),
        "{{PHOTO_B}}": "data:image/jpeg;base64," + S.b64(os.path.join(SUMMIT, "photos", "unity-soho-networking.jpg")),
        "{{UT_INK}}": "data:image/svg+xml;base64," + S.b64(os.path.join(S.SHARED, "assets", "ut-lockup-ink.svg")),
        # Kenneth 11-15: the 3D blue LIONSGATE he linked (deadline.com), cut off its white ground by logos/cut_logo.py
        "{{LIONSGATE}}": "data:image/png;base64," + S.b64(os.path.join(HERE, "logos", "lionsgate-2019.png")),
        # Kenneth 11-16: deck keynote slide, no white plate, blend with the ground; Lionsgate's main (2025) mark in cream
        "{{LIONSGATE_REV}}": "data:image/svg+xml;base64," + S.b64(os.path.join(HERE, "logos", "lionsgate-2025-reversed.svg")),
        # Kenneth 11-16, later: deck keynote slide now carries the official Lionsgate logo he linked (news.cision.com),
        # trimmed to its alpha bounds and scaled to 1600px wide, transparent, no plate
        "{{LIONSGATE_OFFICIAL}}": "data:image/png;base64," + S.b64(os.path.join(HERE, "logos", "lionsgate-official-cision.png")),
        # Kenneth 11-15: the Soho House West Hollywood logo, built by logos/make_soho_lockup.py
        "{{SOHO_INK}}": "data:image/svg+xml;base64," + S.b64(os.path.join(HERE, "logos", "soho-house-west-hollywood-ink.svg")),
        "{{SOHO_REV}}": "data:image/svg+xml;base64," + S.b64(os.path.join(HERE, "logos", "soho-house-west-hollywood-reversed.svg")),
        # Kenneth 11-19: Wade Davis leads the Lab; Netflix wordmark (Wikimedia Commons, logos/SOURCES.md), no plate
        "{{NETFLIX}}": "data:image/svg+xml;base64," + S.b64(os.path.join(HERE, "logos", "netflix-wordmark.svg")),
        # Kenneth 11-19: film slide after the welcome; the fund site's #film cover (CC0, EXIF stripped)
        "{{BENTONVILLE}}": "data:image/jpeg;base64," + S.b64(os.path.join(SUMMIT, "donate", "assets", "bentonville-blue-hour-1920.jpg")),
    }
    for k, v in subs.items():
        html = html.replace(k, v)
    left = re.findall(r"\{\{[^}]+\}\}", html)
    assert not left, f"unfilled template markers {left[:5]}"
    return html


def check(html, window, tmp):
    """Layout probe + lockup contrast. Returns the problem list."""
    probe = os.path.join(tmp, "probe.html")
    open(probe, "w", encoding="utf-8").write(html.replace("</body>", S.PROBE + "</body>"))
    m = None
    for _ in range(3):
        dom = S.chrome("--virtual-time-budget=15000", f"--window-size={window}", "--dump-dom", S.file_url(probe)).stdout
        m = re.search(r'data-probe="([^"]*)"', dom)
        if m:
            break
    if not m:
        return ["layout probe did not run"]
    res = json.loads(m.group(1).replace("&quot;", '"').replace("&amp;", "&"))
    for p in res["pages"]:
        print(f"  p{p['page']}: overflow {p['overflow']}px")
    for page, ratio in S.lockup_contrast(html, res["lockups"], tmp):
        if ratio < S.LOCKUP_MIN_CONTRAST:
            res["problems"].append(f"p{page}: lockup ground too bright, {ratio:.1f}:1")
    return res["problems"]


def print_pdf(html_path, pdf_path, want_pages, want_in, problems):
    S.chrome("--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", S.file_url(html_path))
    doc = fitz.open(pdf_path)
    fonts = {f[0]: f for pg in doc for f in pg.get_fonts()}.values()
    embedded = sorted({f[3].split("+")[-1] for f in fonts if f[3]})
    if any(f[2] == "Type3" for f in fonts):
        problems.append("Type 3 font in the PDF")
    for fam in ("Cormorant", "Poppins", "Inter"):
        if not any(fam in f for f in embedded):
            problems.append(f"{fam} not embedded")
    size = [round(v / 72, 2) for v in (doc[0].rect.width, doc[0].rect.height)]
    print(f"  pdf: {doc.page_count} page(s) @ {size} in")
    if doc.page_count != want_pages:
        problems.append(f"{doc.page_count} pages, want {want_pages}")
    if size != want_in:
        problems.append(f"page size {size} in, want {want_in}")
    text = " ".join(pg.get_text() for pg in doc)
    hits = sorted({h.lower() for h in FOOD.findall(text)})
    if hits:
        problems.append(f"food words in the printed text: {hits}")
    return doc


def build_pamphlet():
    print("[pamphlet]")
    html = fill("pamphlet.tpl.html")
    out_html = os.path.join(HERE, "pamphlet.html")
    open(out_html, "w", encoding="utf-8", newline="\n").write(html)
    pdf = os.path.join(HERE, f"{STEM}-Program.pdf")
    png = os.path.join(HERE, f"{STEM}-Program.png")
    tmp = tempfile.mkdtemp()
    try:
        problems = check(html, "816,1056", tmp)
        doc = print_pdf(out_html, pdf, 1, [8.5, 11.0], problems)
        doc[0].get_pixmap(dpi=200).save(png)
        doc.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return finish(problems, [pdf, png])


def build_slides():
    from pptx import Presentation
    from pptx.util import Emu
    print("[slides]")
    html = fill("slides.tpl.html")
    out_html = os.path.join(HERE, "slides.html")
    open(out_html, "w", encoding="utf-8", newline="\n").write(html)
    pdf = os.path.join(HERE, f"{STEM}-Run-of-Show.pdf")
    pptx = os.path.join(HERE, f"{STEM}-Run-of-Show.pptx")
    n = html.count('<section class="page')
    # slides whose <section> carries data-video get the real MP4 laid over their .reel box (Kenneth 11-19)
    video_pages = {i for i, attrs in enumerate(re.findall(r'<section class="page[^"]*"([^>]*)>', html), 1) if "data-video" in attrs}
    tmp = tempfile.mkdtemp()
    try:
        problems = check(html, "1920,1080", tmp)
        doc = print_pdf(out_html, pdf, n, [20.0, 11.25], problems)
        shots = os.path.join(HERE, "slides")
        os.makedirs(shots, exist_ok=True)
        prs = Presentation()
        prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)  # 13.333 x 7.5 in, 16:9
        blank = prs.slide_layouts[6]
        for i, pg in enumerate(doc, 1):
            png = os.path.join(shots, f"slide-{i:02d}.png")
            pg.get_pixmap(dpi=120).save(png)  # 2400 x 1350
            s = prs.slides.add_slide(blank)
            s.shapes.add_picture(png, 0, 0, prs.slide_width, prs.slide_height)
            if i in video_pages:
                # The .reel box is a link to the fund page's #film; Chrome keeps it as a PDF link, so its rect is the
                # box's exact position. The movie goes there, with that rendered box (cover + play button) as its
                # poster frame. python-pptx adds the timing node that makes PowerPoint play it on click.
                hits = [l["from"] for l in pg.get_links() if l.get("uri", "") == FILM_URI]
                if not hits:
                    problems.append(f"slide {i}: no video box link found in the PDF")
                elif not os.path.exists(FILM):
                    problems.append(f"slide {i}: video file missing: {FILM}")
                else:
                    r = hits[0]
                    sx, sy = prs.slide_width / pg.rect.width, prs.slide_height / pg.rect.height
                    poster = os.path.join(shots, f"slide-{i:02d}-poster.png")
                    pg.get_pixmap(dpi=120, clip=r).save(poster)
                    mv = s.shapes.add_movie(FILM, Emu(int(r.x0 * sx)), Emu(int(r.y0 * sy)), Emu(int(r.width * sx)),
                                            Emu(int(r.height * sy)), poster_frame_image=poster, mime_type="video/mp4")
                    mv.name = "Unity Summit Bentonville video"
                    click_to_play(s, mv)
                    print(f"  video on slide {i}: {r.width:.0f}x{r.height:.0f}pt box, {os.path.getsize(FILM) / 1e6:.1f} MB embedded")
            s.notes_slide.notes_text_frame.text = re.sub(r"[ \t]*\n[ \t]*", "\n", pg.get_text()).strip()
        doc.close()
        prs.save(pptx)
        print(f"  pptx: {len(prs.slides)} slides, 16:9")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return finish(problems, [pptx, pdf])


def finish(problems, files):
    for msg in problems:
        print("  !", msg)
    if problems:
        print("  FAILED checks; nothing copied to Downloads")
        return False
    for f in files:
        shutil.copy(f, os.path.join(S.DOWNLOADS, os.path.basename(f)))
    print("  OK -> Downloads/" + ", ".join(os.path.basename(f) for f in files))
    return True


if __name__ == "__main__":
    jobs = {"pamphlet": build_pamphlet, "slides": build_slides}
    targets = sys.argv[1:] or ["pamphlet", "slides"]
    sys.exit(0 if all([jobs[t]() for t in targets]) else 1)
