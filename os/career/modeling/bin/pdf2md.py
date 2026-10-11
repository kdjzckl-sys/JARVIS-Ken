"""PDF -> markdown, locally, only the pages you need.

A whole 10-K fed to a model is ~100+ pages of OCR'd images. Find the pages
first, convert only those. Nothing leaves the box.

    py os/career/modeling/bin/pdf2md.py FILE.pdf --find "contract estimates" "backlog"
    py os/career/modeling/bin/pdf2md.py FILE.pdf --pages 3-5,41 --out notes.md
    py os/career/modeling/bin/pdf2md.py FILE.pdf               # every page (small decks only)

Tables found by PyMuPDF are emitted as markdown tables under the page text.
Run with `py` (3.14 has pymupdf); the bare `python` on this box does not.
"""
import argparse
import contextlib
import io
import sys
from pathlib import Path

try:
    import pymupdf
except ImportError:
    sys.exit("pymupdf missing. Run with `py`, not `python` (py -m pip install pymupdf).")


def parse_pages(spec, n):
    pages = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            pages.update(range(int(a), int(b) + 1))
        else:
            pages.add(int(part))
    bad = [p for p in pages if p < 1 or p > n]
    if bad:
        sys.exit(f"pages out of range 1-{n}: {sorted(bad)}")
    return sorted(pages)


def find(doc, terms):
    print(f"{doc.page_count} pages")
    for term in terms:
        hits = [i + 1 for i, page in enumerate(doc) if term.lower() in page.get_text().lower()]
        shown = ",".join(map(str, hits[:40])) + (" ..." if len(hits) > 40 else "")
        print(f"  {term!r}: {len(hits)} page(s) {shown}")


def page_md(page, num):
    out = [f"## Page {num}", "", page.get_text("text").strip(), ""]
    try:
        with contextlib.redirect_stdout(io.StringIO()):  # pymupdf prints a layout-package advert here
            tables = page.find_tables().tables
    except Exception:
        tables = []
    for t, table in enumerate(tables, 1):
        md = table.to_markdown().strip()
        if md:
            out += [f"### Table {num}.{t}", "", md, ""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--pages", help="1-based, e.g. 3-5,41")
    ap.add_argument("--find", nargs="+", metavar="TERM", help="list the pages that contain each term, convert nothing")
    ap.add_argument("--out", help="write here instead of stdout")
    a = ap.parse_args()

    doc = pymupdf.open(a.pdf)
    if a.find:
        find(doc, a.find)
        return
    pages = parse_pages(a.pages, doc.page_count) if a.pages else list(range(1, doc.page_count + 1))
    body = [f"# {Path(a.pdf).name}", "", f"Pages {a.pages or 'all'} of {doc.page_count}.", ""]
    body += [page_md(doc[p - 1], p) for p in pages]
    text = "\n".join(body)
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
        print(f"wrote {a.out}: {len(pages)} page(s), ~{len(text) // 4:,} tokens")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(text)


if __name__ == "__main__":
    main()
