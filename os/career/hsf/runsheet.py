# -*- coding: utf-8 -*-
"""Build the RUN SHEET -- the printable talk track pulled back out of a built deck.

Presenter view is the primary surface for the notes written by `hsftheme.notes()`. The
run sheet is the backup for the case that actually happens: a lectern that mirrors the
screen instead of extending it, and no presenter view at all. One page block per slide,
thumbnail beside the track, printable, and readable on a phone.

    py runsheet.py "<deck.pptx>"                       # text + thumbnails if a PDF sits
    py runsheet.py "<deck.pptx>" --pdf "<deck.pdf>"    #   next to the deck, or named
    py runsheet.py "<deck.pptx>" --no-thumbs           # text only

Thumbnails are rasterized from the deck's already-rendered PDF with PyMuPDF and inlined
as base64, so the output is one self-contained .html file with nothing to lose.

Why not PowerPoint's own notes-pages export: `ExportAsFixedFormat` with
`ppPrintOutputNotesPages` is the obvious path and it does not bind from PowerShell --
the COM adapter, `InvokeMember` and `CallByName` each fail differently on its trailing
optional MsoTriState arguments (DISP_E_TYPEMISMATCH). This reads the notes straight out
of the .pptx instead, which needs no Office at all and lays the page out the way a
presenter actually reads it.
"""
import base64
import io
import os
import sys

from pptx import Presentation

HERE = os.path.dirname(os.path.abspath(__file__))


def slide_notes(path):
    """[(index, notes text)] for every slide in a built deck, in order."""
    prs = Presentation(path)
    out = []
    for i, s in enumerate(prs.slides, start=1):
        t = ""
        if s.has_notes_slide:
            t = s.notes_slide.notes_text_frame.text or ""
        out.append((i, t.strip()))
    return out


def thumbs(pdf_path, count, dpi=52):
    """Base64 PNG per page, or [] if the PDF or PyMuPDF is not available."""
    if not pdf_path or not os.path.exists(pdf_path):
        return []
    try:
        import pymupdf as fitz      # the current name
    except ImportError:
        try:
            import fitz             # older installs; warns but works
        except ImportError:
            return []
    doc = fitz.open(pdf_path)
    if len(doc) != count:
        # A stale PDF would silently pair slide 14's picture with slide 13's notes,
        # which is worse than having no picture at all.
        print("  ! PDF has %d pages, deck has %d slides -- skipping thumbnails "
              "(re-render the PDF)" % (len(doc), count))
        return []
    out = []
    for i in range(len(doc)):
        png = doc[i].get_pixmap(dpi=dpi).tobytes("png")
        out.append(base64.b64encode(png).decode("ascii"))
    return out


CSS = """
:root { --ink:#16202b; --muted:#5b6672; --rule:#d3d7dc; --blue:#326e8f; --paper:#fff; }
* { box-sizing:border-box; }
body { margin:0; padding:34px 40px 60px; background:var(--paper); color:var(--ink);
       font:13.5px/1.55 -apple-system,"Segoe UI",Arial,sans-serif; }
header { border-bottom:2px solid var(--ink); padding-bottom:14px; margin-bottom:26px; }
h1 { font-size:22px; margin:0 0 4px; letter-spacing:-.01em; }
.sub { color:var(--muted); font-size:12px; letter-spacing:.14em; text-transform:uppercase; }
.row { display:flex; gap:20px; padding:16px 0; border-bottom:1px solid var(--rule);
       page-break-inside:avoid; break-inside:avoid; }
.thumb { flex:0 0 232px; }
.thumb img { width:232px; border:1px solid var(--rule); display:block; }
.n { font:700 11px/1 Arial,sans-serif; color:var(--blue); letter-spacing:.18em;
     margin-bottom:6px; }
.track { flex:1 1 auto; white-space:pre-wrap; font-size:12.6px; }
.track b { font-weight:700; }
.cut { color:#9e4b3e; font-weight:700; }
@media print {
  body { padding:0 12px; font-size:11.6px; }
  .thumb { flex:0 0 200px; } .thumb img { width:200px; }
  .track { font-size:11.2px; }
  header { margin-bottom:14px; }
}
"""


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def mark(track):
    """Light emphasis only: the bracketed slide header, and the CUT flags."""
    out = []
    for ln in esc(track).split("\n"):
        st = ln.strip()
        if st.startswith("[") or st.startswith("SESSION PLAN"):
            ln = "<b>%s</b>" % ln
        elif st.startswith("**"):
            ln = '<span class="cut">%s</span>' % ln
        out.append(ln)
    return "\n".join(out)


def build(pptx_path, pdf_path=None, out_path=None, use_thumbs=True):
    rows = slide_notes(pptx_path)
    name = os.path.splitext(os.path.basename(pptx_path))[0]
    imgs = thumbs(pdf_path, len(rows)) if use_thumbs else []

    parts = [
        "<!doctype html><html><head><meta charset='utf-8'>",
        "<title>%s -- run sheet</title><style>%s</style></head><body>" % (esc(name), CSS),
        "<header><h1>%s</h1>" % esc(name),
        "<div class='sub'>Run sheet &middot; %d slides &middot; "
        "Hall Street Fund</div></header>" % len(rows),
    ]
    for i, track in rows:
        img = ""
        if imgs:
            img = "<img src='data:image/png;base64,%s' alt=''>" % imgs[i - 1]
        parts.append(
            "<div class='row'><div class='thumb'><div class='n'>SLIDE %02d</div>%s</div>"
            "<div class='track'>%s</div></div>"
            % (i, img, mark(track) if track else
               "<span style='color:#9e4b3e'>-- no talk track on this slide --</span>"))
    parts.append("</body></html>")

    out_path = out_path or os.path.join(os.path.dirname(pptx_path),
                                        name + " (RUN SHEET).html")
    with io.open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(parts))
    return out_path, len(rows), bool(imgs)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    pptx = argv[0]
    pdf = None
    use_thumbs = "--no-thumbs" not in argv
    if "--pdf" in argv:
        pdf = argv[argv.index("--pdf") + 1]
    elif use_thumbs:
        guess = os.path.splitext(pptx)[0] + ".pdf"
        pdf = guess if os.path.exists(guess) else None

    out, n, had = build(pptx, pdf, use_thumbs=use_thumbs)
    print("run sheet : %s" % out)
    print("slides    : %d   thumbnails: %s" % (n, "yes" if had else "no"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
