"""Build the Unity Student Leadership Gathering schedule card (Nov 19): one 5x7 in page, type only.

    py build_schedule.py

Same machinery and checks as build.py (the invitation): embedded static fonts, the layout probe, the
printed-PDF lockup contrast check, one page at 5x7 in, no Type 3 fonts. Copies to Downloads only when
every check passes.
"""
import importlib.util, json, os, re, shutil, sys, tempfile
import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
SUMMIT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("summit_build", os.path.join(SUMMIT, "build.py"))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

# card -> (template, html out, pdf/png stem). `py build_schedule.py` builds all; `py build_schedule.py prep` one.
CARDS = {
    "schedule": ("schedule.tpl.html", "schedule.html", "Unity-Trendsetters-LA-Schedule"),
    "prep": ("prep.tpl.html", "prep.html", "Unity-Trendsetters-LA-Before-the-Session"),
    "advance": ("advance.tpl.html", "advance.html", "Unity-Trendsetters-LA-Leadership-Lab"),
}


def render_html(TPL):
    html = open(os.path.join(HERE, TPL), encoding="utf-8").read()
    html = html.replace("{{FONTS}}", S.font_faces()).replace(
        "{{LOCKUP}}", "data:image/svg+xml;base64," + S.b64(os.path.join(SUMMIT, "assets", "ut-lockup-reversed.svg")))
    left = re.findall(r"\{\{[^}]+\}\}", html)
    assert not left, f"unfilled template markers {left[:5]}"
    return html


def build(card):
    TPL, OUT, stem = CARDS[card]
    PDF, PNG = stem + ".pdf", stem + ".png"
    print(f"[{card}]")
    html = render_html(TPL)
    out_html = os.path.join(HERE, OUT)
    open(out_html, "w", encoding="utf-8", newline="\n").write(html)
    tmp = tempfile.mkdtemp()
    try:
        probe = os.path.join(tmp, "probe.html")
        open(probe, "w", encoding="utf-8").write(html.replace("</body>", S.PROBE + "</body>"))
        m = None
        for _ in range(3):
            dom = S.chrome("--virtual-time-budget=15000", "--window-size=480,672", "--dump-dom", S.file_url(probe)).stdout
            m = re.search(r'data-probe="([^"]*)"', dom)
            if m:
                break
        if not m:
            print("  PROBE DID NOT RUN"); return False
        res = json.loads(m.group(1).replace("&quot;", '"').replace("&amp;", "&"))
        for p in res["pages"]:
            print(f"  p{p['page']}: overflow {p['overflow']}px")
        for page, ratio in S.lockup_contrast(html, res["lockups"], tmp):
            print(f"  p{page}: lockup gold vs ground {ratio:.1f}:1")
            if ratio < S.LOCKUP_MIN_CONTRAST:
                res["problems"].append(f"p{page}: lockup ground too bright, {ratio:.1f}:1")
        for msg in res["problems"]:
            print("  !", msg)

        pdf = os.path.join(HERE, PDF)
        S.chrome("--no-pdf-header-footer", f"--print-to-pdf={pdf}", S.file_url(out_html))
        doc = fitz.open(pdf)
        fonts = {f[0]: f for pg in doc for f in pg.get_fonts()}.values()
        embedded = sorted({f[3].split("+")[-1] for f in fonts if f[3]})
        if any(f[2] == "Type3" for f in fonts):
            res["problems"].append("Type 3 font in the PDF")
        size = [round(v / 72, 2) for v in (doc[0].rect.width, doc[0].rect.height)]
        print(f"  pdf: {doc.page_count} page(s) @ {size} in")
        if size != [5.0, 7.0]:
            res["problems"].append(f"page size {size} in, want 5x7")
        doc[0].get_pixmap(dpi=300).save(os.path.join(HERE, PNG))
        pages = doc.page_count
        doc.close()
        ok = not res["problems"] and pages == 1 and all(any(w in f for f in embedded) for w in ("Cormorant", "Poppins", "Inter"))
        if ok:
            for f in (PDF, PNG):
                shutil.copy(os.path.join(HERE, f), os.path.join(S.DOWNLOADS, f))
            print(f"  OK -> Downloads/{PDF} + PNG")
        else:
            print("  FAILED checks; nothing copied to Downloads")
        return ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    targets = sys.argv[1:] or list(CARDS)
    results = [build(c) for c in targets]
    sys.exit(0 if all(results) else 1)
