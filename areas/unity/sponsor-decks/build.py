"""Build the Unity sponsor decks: <deck>.tpl.html -> <deck>.html -> PDF (+ PNG previews).

    python build.py                    # every deck
    python build.py journey-sponsor    # one deck

Splices embedded fonts (fonts/*.woff2), the shared stylesheet (_deck.css), the Unity
wordmarks (assets/) and the advisory board into each template. Then it renders a US Letter
PDF through headless Chrome and checks three things before calling it done:
  1. no page overflows (each .page is a fixed 11in box with overflow:hidden, so overflow is
     silently CLIPPED, not flowed: the Bentonville template's page 4 had zero slack),
  2. the PDF has the page count DECKS expects (4 for decks, 2 for the student sheet),
  3. Poppins and Inter are embedded (a fetched-font fallback once shipped a wrong flyer).
Copies each PDF to Downloads/. Never hand-edit the generated .html files.
"""
import base64, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DOWNLOADS = os.path.join(os.path.expanduser("~"), "Downloads")
CHROME = next(p for p in (
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
) if os.path.exists(p))

# deck -> (PDF name, expected page count)
DECKS = {
    "nasdaq": ("Unity-Trendsetters-Markets-Half-Day-Sponsorship.pdf", 4),
    "la": ("Unity-Trendsetters-LA-Sponsorship.pdf", 4),
    "journey-sponsor": ("Unity-x-Seton-Hall-The-Journey-Sponsorship.pdf", 5),  # p5 = benefit matrix (2026-10-16)
    "journey-students": ("Unity-x-Seton-Hall-The-Journey-Student-Program.pdf", 2),
}

# Verbatim from the PepsiCo x Unity deck and the Bentonville template (Unity's own board list).
BOARD = [
    ("John Gaiters", "Founder<br>Unity Brands Management"),
    ("Myron Frazier", "Chief Merchant Officer<br>Sam&rsquo;s Club"),
    ("Marc S. Pritchard", "Chief Brand Officer<br>Procter and Gamble"),
    ("Wade Davis", "Global Vice President, Inclusion Strategy<br>Netflix"),
    ("Bob Sauerberg", "Vice Chairman<br>Reddit"),
    ("Kelvin Buncum", "Former Executive Vice President<br>Neighborhood Markets, Walmart"),
    ("Bob J. Nash", "Former Personnel Director<br>White House, Clinton Administration"),
    ("Matt Waller", "Former Dean, Sam Walton Business College<br>University of Arkansas"),
    ("Rob Apple", "Co-Founder<br>Ropeswing"),
    ("Janis F. Kearney", "Founder<br>Celebrate! Maya Project"),
    ("Anne Reynolds Robertson", "Co-Founder<br>Toxic Free Future for Our Children"),
    ("Ed Wilson", "Founder<br>Dreamcatcher Media"),
]

# Runs inside Chrome on --dump-dom: records any page whose children are taller than the page.
OVERFLOW_PROBE = """<script>
addEventListener('load',()=>{document.fonts.ready.then(()=>{
  const bad=[...document.querySelectorAll('.page')].map((p,i)=>{
    const used=[...p.children].reduce((s,c)=>s+c.getBoundingClientRect().height,0);
    return {i:i+1,over:Math.round(used-p.clientHeight)};}).filter(r=>r.over>0);
  document.body.setAttribute('data-overflow',JSON.stringify(bad));
  document.body.setAttribute('data-fonts',[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight).join('|'));
});});
</script>"""


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


def font_faces():
    faces = [("Inter", "400 700", "inter-var.woff2")]
    faces += [("Poppins", w, f"poppins-{w}.woff2") for w in (400, 500, 600, 700, 800)]
    return "\n".join(
        f"  @font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};"
        f"src:url(data:font/woff2;base64,{b64(os.path.join(HERE, 'fonts', f))}) format('woff2')}}"
        for fam, w, f in faces)


def board_html():
    cells = "\n".join(f'      <div><div class="n">{n}</div><div class="t">{t}</div></div>' for n, t in BOARD)
    return f'    <div class="board">\n{cells}\n    </div>'


def file_url(path):
    return "file:///" + path.replace("\\", "/")


def chrome(*args, timeout=120):
    # Own throwaway profile: on the default one, headless Chrome hands off to (or waits on)
    # the desktop Chrome Kenneth has open, and the probe hangs until the timeout.
    profile = tempfile.mkdtemp(prefix="deck-chrome-")
    try:
        return subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                               "--hide-scrollbars", "--no-first-run", f"--user-data-dir={profile}", *args],
                              capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def build(deck):
    pdf_name, want_pages = DECKS[deck]
    tpl = open(os.path.join(HERE, f"{deck}.tpl.html"), encoding="utf-8").read()
    html = (tpl.replace("{{FONTS}}", font_faces())
               .replace("{{CSS}}", open(os.path.join(HERE, "_deck.css"), encoding="utf-8").read())
               .replace("{{LOGO_INK}}", "data:image/png;base64," + b64(os.path.join(HERE, "assets", "unity-ink.png")))
               .replace("{{LOGO_REV}}", "data:image/png;base64," + b64(os.path.join(HERE, "assets", "unity-reversed.png")))
               # Unity Trendsetters route-04 cuts (prep_ut_logos.py), used by the journey-* pieces
               .replace("{{UT_LOCKUP}}", "data:image/svg+xml;base64," + b64(os.path.join(HERE, "assets", "ut-lockup-ink.svg")))
               .replace("{{UT_LOCKUP_REV}}", "data:image/svg+xml;base64," + b64(os.path.join(HERE, "assets", "ut-lockup-reversed.svg")))
               .replace("{{UT_WORDMARK}}", "data:image/svg+xml;base64," + b64(os.path.join(HERE, "assets", "ut-wordmark.svg")))
               .replace("{{BOARD}}", board_html()))
    left = re.findall(r"\{\{[A-Z_]+\}\}", html)
    assert not left, f"{deck}: unfilled placeholders {left}"
    out_html = os.path.join(HERE, f"{deck}.html")
    open(out_html, "w", encoding="utf-8", newline="\n").write(html)

    tmp = tempfile.mkdtemp()
    try:
        # 1. overflow + font probe
        probe = os.path.join(tmp, "probe.html")
        open(probe, "w", encoding="utf-8").write(html.replace("</body>", OVERFLOW_PROBE + "</body>"))
        dom = chrome("--virtual-time-budget=8000", "--window-size=816,1056", "--dump-dom", file_url(probe)).stdout
        over = re.search(r'data-overflow="([^"]*)"', dom)
        fonts = re.search(r'data-fonts="([^"]*)"', dom)
        over = over.group(1).replace("&quot;", '"') if over else "PROBE DID NOT RUN"
        print(f"  overflow: {over}")
        print(f"  fonts loaded: {fonts.group(1) if fonts else '?'}")

        # 2. PDF
        pdf = os.path.join(HERE, pdf_name)
        chrome("--no-pdf-header-footer", f"--print-to-pdf={pdf}", file_url(out_html))
        raw = open(pdf, "rb").read().decode("latin1")
        pages = len(re.findall(r"/Type\s*/Page[^s]", raw))
        embedded = sorted(set(re.findall(r"/FontName\s*/[A-Z]{6}\+([A-Za-z0-9-]+)", raw)))
        print(f"  pdf: {pages} pages, {len(raw)//1024} KB, fonts {embedded}")

        # 3. PNG previews, one per page (print CSS is not applied to screenshots, so shoot
        #    a copy with the screen-only grey mat and page gaps removed)
        shot = os.path.join(tmp, "shot.html")
        open(shot, "w", encoding="utf-8").write(html.replace(
            "</style>", ".page{margin:0!important}body{background:#fff!important}</style>"))
        full = os.path.join(tmp, "full.png")
        chrome("--force-device-scale-factor=1", f"--window-size=816,{1056 * want_pages}",
               f"--screenshot={full}", file_url(shot))
        shutil.copy(full, os.path.join(HERE, f"_preview-{deck}.png"))

        ok = over == "[]" and pages == want_pages and any("Poppins" in f for f in embedded) \
            and any("Inter" in f for f in embedded)
        if ok:
            shutil.copy(pdf, os.path.join(DOWNLOADS, pdf_name))
            print(f"  OK -> Downloads/{pdf_name}")
        else:
            print("  FAILED checks; nothing copied to Downloads")
        return ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    targets = sys.argv[1:] or list(DECKS)
    results = {}
    for d in targets:
        print(f"[{d}]")
        results[d] = build(d)
    sys.exit(0 if all(results.values()) else 1)
