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


def board_html():
    cells = "".join(f'<li><span class="n">{n}</span><span class="t">{t}</span></li>' for n, t in unity_board())
    return f'<ul class="grid">{cells}</ul>'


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
      const kids=[...par.children].filter(k=>shown(k)&&!k.matches('.ph,.shade,style,script,br'));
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
    html = html.replace("{{BOARD}}", board_html())
    html = html.replace("{{FONTS}}", font_faces()).replace(
        "{{CSS}}", open(os.path.join(HERE, "deck.css"), encoding="utf-8").read()).replace(
        "{{LOCKUP}}", "data:image/svg+xml;base64," + b64(os.path.join(HERE, "assets", "ut-lockup-reversed.svg")))
    html = re.sub(r"\{\{PHOTO:([a-z-]+)\}\}",
                  lambda m: "data:image/jpeg;base64," + b64(os.path.join(HERE, "photos", m.group(1) + ".jpg")), html)
    left = re.findall(r"\{\{[^}]+\}\}|<!--/?@\w+-->", html)
    assert not left, f"{variant}: unfilled template markers {left[:5]}"
    return html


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
        ok = not res["problems"] and pages == 2 and all(any(w in f for f in embedded) for w in want)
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
