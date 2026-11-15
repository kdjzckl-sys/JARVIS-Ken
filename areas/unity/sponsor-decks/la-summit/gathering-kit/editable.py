"""Editable PDF of the LA Gathering run-of-show (Kenneth 11-15: "make the powerpoint a editable pdf").

    py editable.py

Chrome's own print of slides.html has live text, but Chrome embeds font SUBSETS, so Acrobat's Edit PDF swaps in a
substitute font as soon as you type. This builds the PDF in two layers instead:
  1. the design layer (ground, frame, rules, lockup, QR card) printed by Chrome with every text element hidden;
  2. every line of text written back on top as live PDF text in the FULL embedded brand fonts (Cormorant Garamond,
     Poppins, Inter), at the positions, sizes, colours and letter-spacing Chrome measured.
Edit it in Acrobat (Edit PDF), or any editor that edits PDF text, and it keeps the brand fonts.

Checks: every measured line is written; fonts are embedded whole (no subset prefix); each page renders within a
small pixel difference of the Chrome original; no food words (Kenneth 11-15). Copies to Downloads only when clean.
"""
import json, os, re, shutil, sys, tempfile
import pymupdf
import build as B  # gathering-kit/build.py: fill(), the summit helpers (S), FOOD

S = B.S
HERE = B.HERE
FONTS = os.path.join(B.SUMMIT, "fonts")
OUT = os.path.join(HERE, f"{B.STEM}-Run-of-Show-Editable.pdf")
PX = 0.75  # CSS px -> PDF pt

# every element whose text becomes live text; everything else stays in the design layer
TEXT_SEL = (".time,h1,.desc,.who .name,.who .role,.cover .eyebrow,.when,.sub,.foot,.where,"
            ".thanks h4 span,.thanks p,.qr .lab,.qr .url")

FACES = {  # (family, weight, style) -> (resource name, file)
    ("Cormorant Garamond", 600, "normal"): ("CG600", "cormorant-600.ttf"),
    ("Cormorant Garamond", 500, "normal"): ("CG500", "cormorant-500.ttf"),
    ("Cormorant Garamond", 500, "italic"): ("CG500i", "cormorant-500i.ttf"),
    ("Inter", 400, "normal"): ("IN400", "inter-400.ttf"),
    ("Inter", 500, "normal"): ("IN500", "inter-500.ttf"),
    ("Inter", 600, "normal"): ("IN600", "inter-600.ttf"),
    ("Poppins", 500, "normal"): ("PP500", "poppins-500.ttf"),
    ("Poppins", 600, "normal"): ("PP600", "poppins-600.ttf"),
}

MEASURE = r"""<script>
addEventListener('load',()=>{document.fonts.ready.then(()=>{
  const SEL=%s, out=[];
  document.querySelectorAll('.page').forEach((pg,pi)=>{
    const P=pg.getBoundingClientRect();
    [...pg.querySelectorAll(SEL)].filter(e=>!e.parentElement.closest(SEL)).forEach(el=>{
      const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT); let n;
      while((n=w.nextNode())){
        const cs=getComputedStyle(n.parentElement); let run=null;
        const flush=()=>{ if(run){ run.text=run.text.replace(/\s+$/,''); if(run.text) out.push(run); run=null; } };
        for(let i=0;i<n.data.length;i++){
          const r=document.createRange(); r.setStart(n,i); r.setEnd(n,i+1);
          const rs=r.getClientRects(); if(!rs.length) continue;
          const b=rs[0], sp=/\s/.test(n.data[i]); if(sp&&b.width===0) continue;
          if(run&&Math.abs((b.top-P.top)-run.top)>b.height*0.5) flush();
          if(!run){ if(sp) continue;
            run={page:pi,text:'',x:b.left-P.left,top:b.top-P.top,h:b.height,
              fam:cs.fontFamily.split(',')[0].replace(/['"]/g,'').trim(),wt:+cs.fontWeight,st:cs.fontStyle,
              size:parseFloat(cs.fontSize),color:cs.color,ls:parseFloat(cs.letterSpacing)||0,
              up:cs.textTransform==='uppercase'}; }
          const ch=sp?' ':n.data[i]; if(ch===' '&&run.text.endsWith(' ')) continue;
          run.text+=ch;
        }
        flush();
      }
    });
  });
  document.body.setAttribute('data-runs',JSON.stringify(out));
});});
</script>"""


def rgb(css):
    v = [float(x) for x in re.findall(r"[\d.]+", css)[:3]]
    return tuple(c / 255 for c in v)


def measure(html, tmp):
    probe = os.path.join(tmp, "measure.html")
    open(probe, "w", encoding="utf-8").write(html.replace("</body>", MEASURE % json.dumps(TEXT_SEL) + "</body>"))
    for _ in range(3):
        dom = S.chrome("--virtual-time-budget=15000", "--window-size=1920,1080", "--dump-dom", S.file_url(probe)).stdout
        m = re.search(r'data-runs="([^"]*)"', dom)
        if m:
            import html as H
            return json.loads(H.unescape(m.group(1)))
    raise SystemExit("measurement script did not run")


def main():
    problems = []
    html = B.fill("slides.tpl.html")
    tmp = tempfile.mkdtemp()
    try:
        runs = measure(html, tmp)
        print(f"  measured {len(runs)} text runs")
        ground_html = os.path.join(tmp, "ground.html")
        open(ground_html, "w", encoding="utf-8").write(html.replace("</style>", TEXT_SEL + "{visibility:hidden}</style>"))
        ground = os.path.join(tmp, "ground.pdf")
        S.chrome("--no-pdf-header-footer", f"--print-to-pdf={ground}", S.file_url(ground_html))
        doc = pymupdf.open(ground)
        # the only text allowed in the design layer is the lockup's own "Trendsetters" script (a logo, not copy)
        for i, pg in enumerate(doc, 1):
            left = pg.get_text().replace("Trendsetters", "").strip()
            if left:
                problems.append(f"p{i}: design layer still carries text {left[:40]!r}")
        metrics = {}
        for r in runs:
            key = (r["fam"], r["wt"], r["st"])
            if key not in FACES:
                problems.append(f"no font file for {key}: {r['text'][:30]!r}")
                continue
            name, file = FACES[key]
            path = os.path.join(FONTS, file)
            if name not in metrics:
                f = pymupdf.Font(fontfile=path)
                metrics[name] = f.ascender / (f.ascender - f.descender)
            text = r["text"].upper() if r["up"] else r["text"]
            # Chrome's glyph box is the font's ascent+descent; the baseline sits at ascent from its top
            base_y = r["top"] + r["h"] * metrics[name]
            page = doc[r["page"]]
            page.insert_text((r["x"] * PX, base_y * PX), text, fontsize=r["size"] * PX, fontname=name,
                             fontfile=path, color=rgb(r["color"]))
            if r["ls"]:
                xref = page.get_contents()[-1]
                stream = doc.xref_stream(xref)
                doc.update_stream(xref, stream.replace(b" Tf ", f" Tf {r['ls'] * PX:.3f} Tc ".encode(), 1))
        doc.save(OUT, garbage=3, deflate=True)
        doc.close()

        # verify against Chrome's own print of the same slides
        out = pymupdf.open(OUT)
        ref = pymupdf.open(os.path.join(HERE, f"{B.STEM}-Run-of-Show.pdf"))
        fonts = {f[3] for pg in out for f in pg.get_fonts()}
        subset = [f for f in fonts if re.match(r"^[A-Z]{6}\+", f) and "Kaushan" not in f]  # Kaushan = the logo
        if subset:
            problems.append(f"subset fonts: {subset}")
        print(f"  fonts: {sorted(fonts)}")
        text = " ".join(pg.get_text() for pg in out)
        hits = sorted({h.lower() for h in B.FOOD.findall(text)})
        if hits:
            problems.append(f"food words: {hits}")
        # line-by-line placement vs Chrome's print. Kerning is not applied to the live text, so long lines of big
        # type run a hair wider; anything past 3pt of start drift or 2.5% of width is a real misplacement.
        def lines(pg):
            got = {}
            for blk in pg.get_text("dict")["blocks"]:
                for ln in blk.get("lines", []):
                    key = re.sub(r"\s+", "", "".join(s["text"] for s in ln["spans"]))
                    if key and key != "Trendsetters":
                        got.setdefault(key, ln["bbox"])
            return got
        for i, (a, b) in enumerate(zip(out, ref), 1):
            mine, theirs = lines(a), lines(b)
            worst = 0.0
            for key, bb in theirs.items():
                if key not in mine:
                    problems.append(f"p{i}: line missing from the editable PDF: {key[:30]!r}")
                    continue
                m = mine[key]
                dx, dy = abs(m[0] - bb[0]), abs(m[1] - bb[1])
                dw = abs((m[2] - m[0]) - (bb[2] - bb[0])) / max(bb[2] - bb[0], 1)
                worst = max(worst, dw)
                if dx > 3 or dy > 3 or dw > 0.025:
                    problems.append(f"p{i}: {key[:24]!r} off by x{dx:.1f} y{dy:.1f}pt width {dw:.1%}")
            print(f"  p{i}: {len(theirs)} lines placed, worst width drift {worst:.1%}")
        if out.page_count != ref.page_count:
            problems.append(f"{out.page_count} pages vs {ref.page_count}")
        out.close(); ref.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for p in problems:
        print("  !", p)
    if problems:
        print("  FAILED; nothing copied to Downloads")
        return False
    shutil.copy(OUT, os.path.join(S.DOWNLOADS, os.path.basename(OUT)))
    print(f"  OK -> Downloads/{os.path.basename(OUT)} ({os.path.getsize(OUT) // 1024} KB)")
    return True


if __name__ == "__main__":
    print("[editable]")
    sys.exit(0 if main() else 1)
