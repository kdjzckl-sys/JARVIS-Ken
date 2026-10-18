"""Build the Unity LA Summit "The Journey" deck in two variants from one template.

    py build.py              # both variants
    py build.py student      # one

deck.tpl.html carries both variants; <!--@sponsor-->...<!--/@sponsor--> and
<!--@student-->...<!--/@student--> blocks are kept or dropped per variant. Fonts and photos
are spliced in as base64, so the HTML and PDF are self-contained. Then headless Chrome
measures the layout and prints a US Letter PDF. The build refuses to copy to Downloads
unless every check passes:
  1. no page content extends past the page box (each .page is a fixed 11in box with
     overflow:hidden, so overflow is clipped silently, not flowed),
  2. every photo "still" kept at least its data-min height (the still is the flex item that
     absorbs slack, so a starved still is how overflow shows up first),
  3. no two laid-out siblings overlap (title cards vs top bars, closing copy vs wordmark,
     grid cells), and no text box is clipped horizontally,
  4. exactly 2 pages, with Cormorant Garamond, Poppins and Inter embedded.
Writes _preview-<variant>-p<n>.png from the PDF itself. Needs `py` (PyMuPDF).
"""
import ast, base64, json, os, re, shutil, subprocess, sys, tempfile
import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
SHARED = os.path.dirname(HERE)  # sponsor-decks/: Poppins, Inter, the Unity wordmarks
DOWNLOADS = os.path.join(os.path.expanduser("~"), "Downloads")
CHROME = next(p for p in (
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
) if os.path.exists(p))

# The careers students explore, in the copy's order. Title case (Kenneth, 2026-10-11): they
# stand alone as a list here, not inside the copy's sentence.
FIELDS = ["Production", "Distribution", "Finance", "Strategy", "Marketing", "Operations",
          "Entrepreneurship", "Talent Management", "Business Affairs", "Technology"]

def unity_board():
    """The Unity Advisory Board, read from ../build.py so every Unity deck shares one list.
    Parsed, not imported: that module is another deck's build script."""
    tree = ast.parse(open(os.path.join(SHARED, "build.py"), encoding="utf-8").read())
    node = next(n for n in tree.body if isinstance(n, ast.Assign)
                and any(getattr(t, "id", None) == "BOARD" for t in n.targets))
    return ast.literal_eval(node.value)


def scrim_png(w=280, h=186, core_w=226, core_h=132, alpha=0.86, scale=3):
    """Ink rectangle, opaque over the lockup's box (core_w x core_h CSS px), smoothstep-feathered
    to nothing at w x h. Separable falloff, so the corner rounds off with no seam. Rendered at
    3x the CSS size."""
    import io
    import numpy as np
    from PIL import Image

    def fall(n, core):
        t = np.clip((np.arange(n * scale) / scale - core) / ((n - core) or 1), 0, 1)
        return 1 - t * t * (3 - 2 * t)

    a = np.outer(fall(h, core_h), fall(w, core_w)) * alpha
    rgba = np.zeros((h * scale, w * scale, 4), dtype=np.uint8)
    rgba[..., :3] = (15, 14, 13)
    rgba[..., 3] = np.round(a * 255).astype(np.uint8)
    buf = io.BytesIO()
    Image.fromarray(rgba, "RGBA").save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def board_html():
    cells = "".join(f'<li><span class="n">{n}</span><span class="t">{t}</span></li>' for n, t in unity_board())
    return f'<ul class="grid">{cells}</ul>'


# The sponsor deck gained p3, the benefits-by-level matrix, on 2026-10-16.
PAGES = {"sponsor": 3, "student": 2}

VARIANTS = {
    "sponsor": "Unity-LA-Summit-The-Journey-Sponsorship.pdf",
    "student": "Unity-LA-Summit-The-Journey-Students.pdf",
}

PROBE = r"""<script>
addEventListener('load',()=>{document.fonts.ready.then(()=>{(()=>{
  const R=e=>e.getBoundingClientRect(), shown=e=>e.getClientRects().length>0;
  const out={pages:[],problems:[]};
  document.querySelectorAll('.page').forEach((pg,i)=>{
    const P=R(pg), n=i+1; let bottom=P.top;
    pg.querySelectorAll('*').forEach(e=>{ if(shown(e)) bottom=Math.max(bottom,R(e).bottom); });
    const over=Math.round(bottom-P.bottom);
    const stills=[...pg.querySelectorAll('.still')].map(s=>Math.round(R(s).height));
    out.pages.push({page:n,overflow:over,stills});
    if(over>0) out.problems.push(`p${n}: content ${over}px past page bottom`);
    pg.querySelectorAll('[data-min]').forEach(s=>{ const h=R(s).height, min=+s.dataset.min;
      if(h<min) out.problems.push(`p${n}: ${s.className} ${Math.round(h)}px < min ${min}px`); });
    // sibling overlap, skipping full-bleed photo and shade layers
    pg.querySelectorAll('*').forEach(par=>{
      const kids=[...par.children].filter(k=>shown(k)&&!k.matches('.ph,.shade,.scrim,style,script,br'));
      for(let a=0;a<kids.length;a++)for(let b=a+1;b<kids.length;b++){
        const A=R(kids[a]),B=R(kids[b]);
        const ox=Math.min(A.right,B.right)-Math.max(A.left,B.left), oy=Math.min(A.bottom,B.bottom)-Math.max(A.top,B.top);
        if(ox>1&&oy>1) out.problems.push(`p${n}: overlap ${kids[a].className||kids[a].tagName} x ${kids[b].className||kids[b].tagName} (${Math.round(ox)}x${Math.round(oy)})`);
      }});
    // positioned overlays must sit inside their container
    pg.querySelectorAll('.lockup').forEach(e=>{ const w=R(e).width;
      if(w<167.5) out.problems.push(`p${n}: lockup ${Math.round(w)}px wide, under the 1.75in brand floor`); });
    pg.querySelectorAll('.titlecard,.corner,.copy,.lockup').forEach(e=>{ const E=R(e), C=R(e.parentElement);
      if(E.top<C.top-1||E.bottom>C.bottom+1||E.left<C.left-1||E.right>C.right+1)
        out.problems.push(`p${n}: ${e.className} escapes ${e.parentElement.className}`); });
    pg.querySelectorAll('p,li,h1,h2,h3,h4,span,div').forEach(e=>{
      if(shown(e)&&getComputedStyle(e).display!=='inline'&&e.scrollWidth>e.clientWidth+1)
        out.problems.push(`p${n}: ${e.className||e.tagName} "${e.textContent.trim().slice(0,30)}" wider than its box`); });
  });
  out.lockups=[];
  document.querySelectorAll('.page').forEach((pg,i)=>{ const P=R(pg);
    pg.querySelectorAll('.lockup').forEach(e=>{ const r=R(e);
      out.lockups.push({page:i,x:r.left-P.left,y:r.top-P.top,w:r.width,h:r.height}); }); });
  out.fonts=[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family).filter((v,i,a)=>a.indexOf(v)===i);
  document.body.setAttribute('data-probe',JSON.stringify(out));
})();});});
</script>"""


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


def font_faces():
    # Static instances only. Chrome embeds a variable font (the shared inter-var.woff2) as
    # unnamed Type 3 outlines, which Acrobat and print RIPs render poorly; static TTFs embed
    # as named TrueType subsets.
    F = os.path.join(HERE, "fonts")
    faces = [("Inter", "normal", w, os.path.join(F, f"inter-{w}.ttf"), "truetype") for w in (400, 500, 600)]
    faces += [("Cormorant Garamond", "normal", w, os.path.join(F, f"cormorant-{w}.ttf"), "truetype") for w in (500, 600)]
    faces += [("Cormorant Garamond", "italic", 500, os.path.join(F, "cormorant-500i.ttf"), "truetype")]
    faces += [("Poppins", "normal", w, os.path.join(SHARED, "fonts", f"poppins-{w}.woff2"), "woff2") for w in (500, 600)]
    mime = {"truetype": "font/ttf", "woff2": "font/woff2"}
    return "\n".join(
        f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};"
        f"src:url(data:{mime[fmt]};base64,{b64(p)}) format('{fmt}')}}" for fam, st, w, p, fmt in faces)


def render_html(variant):
    html = open(os.path.join(HERE, "deck.tpl.html"), encoding="utf-8").read()
    for v in VARIANTS:
        keep = v == variant
        html = re.sub(rf"<!--@{v}-->(.*?)<!--/@{v}-->", (lambda m: m.group(1)) if keep else "", html, flags=re.S)
    # Two fixed rows of five: a wrapped list would start its second line on a separator.
    html = html.replace("{{FIELDS}}", "".join(
        "<ul>" + "".join(f"<li>{f}</li>" for f in row) + "</ul>" for row in (FIELDS[:5], FIELDS[5:])))
    html = html.replace("{{BOARD}}", board_html()).replace("{{SCRIM}}", scrim_png())
    html = html.replace("{{FONTS}}", font_faces()).replace(
        "{{CSS}}", open(os.path.join(HERE, "deck.css"), encoding="utf-8").read()).replace(
        "{{LOCKUP}}", "data:image/svg+xml;base64," + b64(os.path.join(HERE, "assets", "ut-lockup-reversed.svg")))
    html = re.sub(r"\{\{PHOTO:([a-z-]+)\}\}",
                  lambda m: "data:image/jpeg;base64," + b64(os.path.join(HERE, "photos", m.group(1) + ".jpg")), html)
    left = re.findall(r"\{\{[^}]+\}\}|<!--/?@\w+-->", html)
    assert not left, f"{variant}: unfilled template markers {left[:5]}"
    return html


# The lockup's gold script (#FFD300, relative luminance 0.678) is the weaker of its two colours.
# 4.5:1 against the ground behind it means that ground's luminance must stay at or under 0.112.
GOLD_L = 0.678
LOCKUP_MIN_CONTRAST = 4.5


def lockup_contrast(html, lockups, tmp):
    """Print the deck with every lockup hidden and return, per lockup, the contrast between the
    gold and the ground behind it, taken at the ground's 90th-percentile luminance (its bright
    patches, not its average: a bright window behind half the script is what fails).
    Measured on a PRINTED PDF rasterised at 96 dpi, never a screenshot: print and screen
    diverge (Chrome's PDF drops mask-image), and a screenshot once passed a scrim that printed
    as a hard box."""
    import numpy as np
    shot = os.path.join(tmp, "ground.html")
    open(shot, "w", encoding="utf-8").write(html.replace("</style>", ".lockup{visibility:hidden}</style>"))
    pdf = os.path.join(tmp, "ground.pdf")
    chrome("--no-pdf-header-footer", f"--print-to-pdf={pdf}", file_url(shot))
    doc = fitz.open(pdf)
    pages = []
    for pg in doc:
        pix = pg.get_pixmap(dpi=96)
        pages.append(np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3])
    doc.close()
    out = []
    for k in lockups:
        a = pages[k["page"]].astype(np.float32) / 255.0
        lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
        lum = lin @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
        y0, x0 = int(k["y"]), int(k["x"])
        patch = lum[y0:y0 + int(k["h"]), x0:x0 + int(k["w"])]
        l90 = float(np.percentile(patch, 90))
        out.append((k["page"] + 1, (GOLD_L + 0.05) / (l90 + 0.05)))
    return out


def chrome(*args, timeout=180):
    # Own throwaway profile: on the default one, headless Chrome hands off to (or waits on) the
    # desktop Chrome that is open, and the probe dumps the DOM before it has run.
    profile = tempfile.mkdtemp(prefix="deck-chrome-")
    try:
        return subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                               "--no-first-run", f"--user-data-dir={profile}", *args], capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=timeout)
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def file_url(path):
    return "file:///" + path.replace("\\", "/")


def build(variant):
    html = render_html(variant)
    out_html = os.path.join(HERE, f"deck-{variant}.html")
    open(out_html, "w", encoding="utf-8", newline="\n").write(html)
    tmp = tempfile.mkdtemp()
    try:
        probe = os.path.join(tmp, "probe.html")
        open(probe, "w", encoding="utf-8").write(html.replace("</body>", PROBE + "</body>"))
        for _ in range(3):  # headless occasionally dumps before load fires on a multi-MB page
            dom = chrome("--virtual-time-budget=15000", "--window-size=816,1056", "--dump-dom", file_url(probe)).stdout
            m = re.search(r'data-probe="([^"]*)"', dom)
            if m:
                break
        res = json.loads(m.group(1).replace("&quot;", '"').replace("&amp;", "&")) if m else None
        if not res:
            print("  PROBE DID NOT RUN"); return False
        for p in res["pages"]:
            print(f"  p{p['page']}: overflow {p['overflow']}px, stills {p['stills']}")
        for page, ratio in lockup_contrast(html, res["lockups"], tmp):
            print(f"  p{page}: lockup gold vs ground {ratio:.1f}:1")
            if ratio < LOCKUP_MIN_CONTRAST:
                res["problems"].append(f"p{page}: lockup ground too bright, {ratio:.1f}:1 < {LOCKUP_MIN_CONTRAST}:1")
        for msg in res["problems"]:
            print("  !", msg)
        print(f"  fonts loaded: {res['fonts']}")

        pdf = os.path.join(HERE, VARIANTS[variant])
        chrome("--no-pdf-header-footer", f"--print-to-pdf={pdf}", file_url(out_html))
        doc = fitz.open(pdf)
        pages = doc.page_count
        fonts = {f[0]: f for pg in doc for f in pg.get_fonts()}.values()
        embedded = sorted({f[3].split("+")[-1] for f in fonts if f[3]})
        type3 = sum(1 for f in fonts if f[2] == "Type3")
        if type3:
            res["problems"].append(f"{type3} Type 3 font(s) in the PDF (a variable font slipped in)")
            print(f"  ! {type3} Type 3 font(s) in the PDF")
        print(f"  pdf: {pages} pages, {os.path.getsize(pdf)//1024} KB, fonts {embedded}")
        for i, pg in enumerate(doc):
            pg.get_pixmap(dpi=110).save(os.path.join(HERE, f"_preview-{variant}-p{i+1}.png"))
        doc.close()

        want = ("Cormorant", "Poppins", "Inter")
        ok = not res["problems"] and pages == PAGES[variant] and all(any(w in f for f in embedded) for w in want)
        if ok:
            shutil.copy(pdf, os.path.join(DOWNLOADS, VARIANTS[variant]))
            print(f"  OK -> Downloads/{VARIANTS[variant]}")
        else:
            print("  FAILED checks; nothing copied to Downloads")
        return ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    targets = sys.argv[1:] or list(VARIANTS)
    results = {}
    for v in targets:
        print(f"[{v}]")
        results[v] = build(v)
    sys.exit(0 if all(results.values()) else 1)
