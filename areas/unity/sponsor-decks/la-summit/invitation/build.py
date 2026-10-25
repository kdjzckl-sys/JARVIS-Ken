"""Build the Unity Trendsetters LA fundraiser invitation (Nov 19), 5x7 in, front + back.

    py build.py

Reuses the LA Summit deck's machinery (../build.py): embedded static fonts, the feathered lockup
scrim, the layout probe and the printed-PDF lockup contrast check. Writes invite.html, the PDF,
and a 300 dpi PNG per side. Copies to Downloads only when every check passes.
"""
import importlib.util, json, os, re, shutil, sys, tempfile
import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
SUMMIT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("summit_build", os.path.join(SUMMIT, "build.py"))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

PDF = "Unity-Trendsetters-LA-Invitation.pdf"
PNGS = ["Unity-Trendsetters-LA-Invitation-front.png", "Unity-Trendsetters-LA-Invitation-back.png"]


def render_html():
    html = open(os.path.join(HERE, "invite.tpl.html"), encoding="utf-8").read()
    html = html.replace("{{FONTS}}", S.font_faces()).replace("{{SCRIM}}", S.scrim_png()).replace(
        "{{LOCKUP}}", "data:image/svg+xml;base64," + S.b64(os.path.join(SUMMIT, "assets", "ut-lockup-reversed.svg")))
    html = re.sub(r"\{\{PHOTO:([a-z-]+)\}\}",
                  lambda m: "data:image/jpeg;base64," + S.b64(os.path.join(SUMMIT, "photos", m.group(1) + ".jpg")), html)
    left = re.findall(r"\{\{[^}]+\}\}", html)
    assert not left, f"unfilled template markers {left[:5]}"
    return html


def build():
    html = render_html()
    out_html = os.path.join(HERE, "invite.html")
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
            print(f"  p{p['page']}: overflow {p['overflow']}px, stills {p['stills']}")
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
        print(f"  pdf: {doc.page_count} pages @ {size} in, fonts {embedded}")
        if size != [5.0, 7.0]:
            res["problems"].append(f"page size {size} in, want 5x7")
        for i, pg in enumerate(doc):
            pg.get_pixmap(dpi=300).save(os.path.join(HERE, PNGS[i]))
        pages = doc.page_count
        doc.close()
        ok = not res["problems"] and pages == 2 and all(any(w in f for f in embedded) for w in ("Cormorant", "Poppins", "Inter"))
        if ok:
            for f in [PDF, *PNGS]:
                shutil.copy(os.path.join(HERE, f), os.path.join(S.DOWNLOADS, f))
            print(f"  OK -> Downloads/{PDF} + 2 PNGs")
        else:
            print("  FAILED checks; nothing copied to Downloads")
        return ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(0 if build() else 1)
