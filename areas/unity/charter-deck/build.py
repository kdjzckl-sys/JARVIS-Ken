"""Build the Unity Trendsetters charter deck: deck.tpl.html -> deck.html -> PDF + PNG previews.

    py build.py

Same pipeline pattern as ../sponsor-decks/build.py, adapted to a 16:9 slide (13.333in x 7.5in,
1280x720 CSS px). Splices embedded fonts and the route-03 lockup into the template, renders a PDF
through headless Chrome on a throwaway profile, then refuses to call it done unless:
  1. no slide overflows: the furthest-rendered descendant bottom/right must sit inside the slide box
     (each .slide is a fixed box with overflow:hidden, so excess is CLIPPED silently),
  2. no two boxes marked .box overlap on the same slide (an opaque sibling hides what it covers),
  3. no text element is wider than its own box (scrollWidth > clientWidth),
  4. the PDF has exactly SLIDES pages,
  5. no Type 3 fonts in the PDF (Chrome embeds variable fonts as unnamed Type 3, so only static
     faces are used: Instrument Serif from ../nasdaq/_fonts.css, Inter static TTFs from
     ../sponsor-decks/la-summit/fonts/).
Writes _preview-NN.png per slide by rasterising the PDF itself, so what you look at is what prints.
Never hand-edit deck.html.
"""
import base64, json, os, re, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
UNITY = os.path.dirname(HERE)
PDF_NAME = "Unity-Trendsetters-Charter-Proposal.pdf"
SLIDES = 8
CHROME = next(p for p in (
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
) if os.path.exists(p))

PROBE = """<script>
addEventListener('load',()=>{document.fonts.ready.then(()=>{setTimeout(()=>{
  const out=[];
  document.querySelectorAll('.slide').forEach((s,i)=>{
    const sb=s.getBoundingClientRect(); let maxB=0,maxR=0;
    s.querySelectorAll('*').forEach(el=>{
      const r=el.getBoundingClientRect(); if(!r.width||!r.height) return;
      if(getComputedStyle(el).visibility==='hidden') return;
      maxB=Math.max(maxB,r.bottom-sb.top); maxR=Math.max(maxR,r.right-sb.left);});
    const over=Math.round(maxB-sb.height), overR=Math.round(maxR-sb.width);
    const boxes=[...s.querySelectorAll('.box')].map(e=>[e,e.getBoundingClientRect()]);
    const hits=[];
    for(let a=0;a<boxes.length;a++)for(let b=a+1;b<boxes.length;b++){
      const [ea,A]=boxes[a],[eb,B]=boxes[b];
      if(ea.contains(eb)||eb.contains(ea)) continue;
      const x=Math.min(A.right,B.right)-Math.max(A.left,B.left), y=Math.min(A.bottom,B.bottom)-Math.max(A.top,B.top);
      if(x>0.5&&y>0.5) hits.push((ea.dataset.n||a)+'x'+(eb.dataset.n||b));}
    const wide=[...s.querySelectorAll('p,div,span,h1,h2,h3,li,td,th')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth>0)
      .map(e=>e.tagName.toLowerCase()+'.'+e.className+' "'+e.textContent.trim().slice(0,30)+'"');
    // slack: space between the lowest content element and the foot rule (judges fill, rule 2)
    const foot=s.querySelector('.foot'); let cb=0;
    s.querySelectorAll('*').forEach(el=>{if(foot.contains(el)) return; const r=el.getBoundingClientRect();
      if(r.width&&r.height&&!el.classList.contains('body')&&!el.classList.contains('cover')&&!el.classList.contains('close')) cb=Math.max(cb,r.bottom);});
    let ct=1e9; s.querySelectorAll('.body > *, .cover > *, .close > *').forEach(el=>{ct=Math.min(ct,el.getBoundingClientRect().top);});
    const rh=s.querySelector('.runhead').getBoundingClientRect().bottom;
    out.push({i:i+1,over,overR,hits,wide,top:Math.round(ct-rh),slack:Math.round(foot.getBoundingClientRect().top-cb)});});
  document.body.setAttribute('data-probe',JSON.stringify(out));
  document.body.setAttribute('data-fonts',[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight+' '+f.style).join('|'));
},300);});});
</script>"""


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


def font_faces():
    css = open(os.path.join(UNITY, "nasdaq", "_fonts.css"), encoding="utf-8").read()
    serif = re.findall(r"@font-face\{font-family:'Instrument Serif';[^}]*\}", css)
    assert len(serif) == 2, "Instrument Serif faces not found in nasdaq/_fonts.css"
    inter_dir = os.path.join(UNITY, "sponsor-decks", "la-summit", "fonts")
    inter = [f"@font-face{{font-family:'Inter';font-style:normal;font-weight:{w};"
             f"src:url(data:font/ttf;base64,{b64(os.path.join(inter_dir, f'inter-{w}.ttf'))}) format('truetype')}}"
             for w in (400, 500, 600)]
    return "\n".join(serif + inter)


def file_url(path):
    return "file:///" + path.replace("\\", "/")


def chrome(*args, timeout=90):
    """Run headless Chrome on a throwaway profile and return its stdout as text.

    Own profile: on the default one, headless Chrome hands off to the desktop Chrome.
    stdout goes to a file, not a pipe, and a timeout kills the whole process tree: with
    capture_output, an orphaned renderer holds the pipe open and subprocess.run never returns
    (the first build of this deck hung that way for 7+ minutes)."""
    profile = tempfile.mkdtemp(prefix="charter-chrome-")
    out_path = os.path.join(profile, "_stdout.txt")
    try:
        with open(out_path, "wb") as out:
            p = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                                  "--hide-scrollbars", "--no-first-run", "--no-default-browser-check",
                                  f"--user-data-dir={profile}", *args], stdout=out, stderr=subprocess.DEVNULL)
            try:
                p.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                print(f"  chrome timed out after {timeout}s; killing tree", flush=True)
            subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True)
        return open(out_path, encoding="utf-8", errors="replace").read()
    finally:
        for _ in range(5):
            shutil.rmtree(profile, ignore_errors=True)
            if not os.path.exists(profile):
                break
            time.sleep(1)


def resources_ok(min_ram_mb=1200, min_disk_gb=2, wait_s=600):
    """The box runs short on memory: wait (up to 10 min, 20 s steps) for >=1.2 GB free RAM and >=2 GB on C:."""
    ps = ("$m=(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB;"
          "$d=(Get-PSDrive C).Free/1GB; Write-Output ('{0:N0} {1:N2}' -f $m,$d)")
    deadline = time.time() + wait_s
    while True:
        out = subprocess.run(["powershell", "-NoProfile", "-c", ps], capture_output=True, text=True).stdout.split()
        ram, disk = float(out[0].replace(",", "")), float(out[1].replace(",", ""))
        print(f"  free RAM {ram:.0f} MB, C: {disk:.2f} GB", flush=True)
        if ram >= min_ram_mb and disk >= min_disk_gb:
            return True
        if time.time() > deadline:
            return False
        time.sleep(20)


def main():
    if not resources_ok():
        print("  not enough free RAM / disk after 10 minutes; not rendering", flush=True)
        return False
    tpl =open(os.path.join(HERE, "deck.tpl.html"), encoding="utf-8").read()
    html = (tpl.replace("{{FONTS}}", font_faces())
               .replace("{{CSS}}", open(os.path.join(HERE, "deck.css"), encoding="utf-8").read())
               # Route 03 THE SET, reversed cut, transparent ground (the live site's copy)
               .replace("{{LOCKUP_REV}}", "data:image/svg+xml;base64," + b64(os.path.join(UNITY, "web", "logo-reversed.svg"))))
    left = re.findall(r"\{\{[A-Z_]+\}\}", html)
    assert not left, f"unfilled placeholders {left}"
    out_html = os.path.join(HERE, "deck.html")
    open(out_html, "w", encoding="utf-8", newline="\n").write(html)

    tmp = tempfile.mkdtemp(prefix="charter-build-")
    try:
        probe = os.path.join(tmp, "probe.html")
        open(probe, "w", encoding="utf-8").write(html.replace("</body>", PROBE + "</body>"))
        dom = chrome("--virtual-time-budget=10000", "--window-size=1280,720", "--dump-dom", file_url(probe), timeout=45)
        m = re.search(r'data-probe="([^"]*)"', dom)
        fonts = re.search(r'data-fonts="([^"]*)"', dom)
        res = json.loads(m.group(1).replace("&quot;", '"')) if m else None
        ok = res is not None
        if res is None:
            print("  probe DID NOT RUN", flush=True)
        else:
            for r in res:
                bad = r["over"] > 0 or r["overR"] > 0 or r["hits"] or r["wide"]
                ok &= not bad
                print(f"  slide {r['i']}: bottom {r['over']:+d}px  right {r['overR']:+d}px  space above/below content {r['top']}/{r['slack']}px"
                      f"  overlaps {r['hits'] or 'none'}  too-wide {r['wide'] or 'none'}"
                      + ("  <-- FAIL" if bad else ""), flush=True)
        print(f"  fonts loaded: {fonts.group(1) if fonts else '?'}", flush=True)

        # Print to a temp path and move it in only if Chrome actually wrote it, so a hung or killed
        # print can never leave last build's PDF looking current (it did once, on this deck).
        pdf = os.path.join(HERE, PDF_NAME)
        tmp_pdf = os.path.join(tmp, PDF_NAME)
        for attempt in (1, 2):
            chrome("--no-pdf-header-footer", "--virtual-time-budget=8000", "--run-all-compositor-stages-before-draw",
                   f"--print-to-pdf={tmp_pdf}", file_url(out_html), timeout=120)
            if os.path.exists(tmp_pdf) and os.path.getsize(tmp_pdf) > 10_000:
                break
            print(f"  print attempt {attempt}: no PDF written", flush=True)
        else:
            print("  FAILED: Chrome never wrote the PDF", flush=True)
            return False
        shutil.move(tmp_pdf, pdf)
        raw = open(pdf, "rb").read().decode("latin1")
        pages = len(re.findall(r"/Type\s*/Page[^s]", raw))
        type3 = len(re.findall(r"/Subtype\s*/Type3", raw))
        embedded = sorted(set(re.findall(r"/FontName\s*/[A-Z]{6}\+([A-Za-z0-9-]+)", raw)))
        print(f"  pdf: {pages} pages, {len(raw)//1024} KB, Type3 fonts {type3}, embedded {embedded}", flush=True)
        ok &= pages == SLIDES and type3 == 0

        # previews: rasterise the PDF itself
        import fitz
        for old in [f for f in os.listdir(HERE) if f.startswith("_preview-")]:
            os.remove(os.path.join(HERE, old))
        doc = fitz.open(pdf)
        for i, page in enumerate(doc):
            page.get_pixmap(dpi=96).save(os.path.join(HERE, f"_preview-{i+1:02d}.png"))
        doc.close()
        print("  " + ("OK" if ok else "FAILED checks"), flush=True)
        return ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
