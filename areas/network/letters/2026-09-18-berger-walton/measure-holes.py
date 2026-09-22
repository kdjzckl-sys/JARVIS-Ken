"""measure-holes.py -- how much of each printed page is empty.

The page count is the coarse check on this letter and it is not enough.
`break-inside: avoid` on a figure means a photograph that will not fit the
remainder of a page jumps to the next one and leaves the gap behind it. The
first build of the illustrated letter was five pages with holes of 4.11in and
2.92in -- two sheets more than half empty -- and a page-count assertion would
have called it green, because five is a number.

So: rasterize each page, find the last row that carries ink, and report the
distance from there to the bottom margin. That distance is the hole.

    python measure-holes.py berger-walton-letter.pdf

Reference, letter.html at --figw: 4.6in, 2026-09-22: 4 pages, holes 0.24,
0.08, 0.13in. The last page's hole is the signature falling short of the foot
of the sheet, which is what the end of a letter looks like; it is reported and
excluded from the maximum.

Needs pypdfium2 (`python -m pip install pypdfium2`). render.ps1 calls this and
warns rather than failing if the import is missing, because the renderer is
Chrome and this is only the measurement on top of it.
"""

import sys

BOTTOM_MARGIN_IN = 0.6   # matches @page in letter.css
DPI = 100.0
INK = 235                # 0-255 grey; below this counts as ink
COL_STEP = 3             # sample every third column


def holes(path):
    import pypdfium2 as pdfium

    doc = pdfium.PdfDocument(path)
    out = []
    for page in doc:
        img = page.render(scale=DPI / 72.0).to_pil().convert("L")
        w, h = img.size
        px = img.load()
        last = 0
        for y in range(h):
            if any(px[x, y] < INK for x in range(0, w, COL_STEP)):
                last = y
        limit = h / DPI - BOTTOM_MARGIN_IN
        out.append(round(limit - last / DPI, 2))
    return out


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    try:
        gaps = holes(path)
    except ImportError:
        print("measure-holes: pypdfium2 not installed; hole check skipped.")
        return 0

    print(f"{path}: {len(gaps)} pages")
    for i, g in enumerate(gaps, 1):
        tail = "  (last page -- the letter ends here)" if i == len(gaps) else ""
        print(f"  page {i}: {g:>5.2f}in empty at the foot{tail}")

    body = gaps[:-1] if len(gaps) > 1 else gaps
    worst = max(body) if body else 0.0
    print(f"  worst hole before the last page: {worst:.2f}in")
    if worst > 1.0:
        print("  WARNING: a figure is jumping a page break. Re-sweep --figw in letter.css.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
