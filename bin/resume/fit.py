# -*- coding: utf-8 -*-
"""Fit each resume variant to one page at the largest readable type size, then
export the PDF and report how much of the page the ink actually covers.

Why this exists: every variant used to be hardcoded to 9.5pt because MASTER — the
densest one — needed 9.5pt to hold one page. The other three inherited that squeeze
and then left 1.2"-1.7" of dead white at the bottom: small type AND a half-empty
page, the worst of both. Size is a per-variant result, not a constant.

Search is a descending linear scan (page count is monotonic in type size), so the
first size that holds one page is the largest one that does.

    python bin/resume/fit.py            # fit, build, export PDFs, report
    python bin/resume/fit.py --no-pdf   # sizes only, skip the Word PDF export
"""
import argparse, os, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_all as M

# 11pt Garamond is the ceiling — past that a one-page resume starts reading as
# padded. 8.75 is the floor; below it Garamond's small x-height stops being
# legible in print, and the answer is to cut content, not to shrink further.
PT_MAX, PT_MIN, PT_STEP = 11.0, 8.75, 0.25
# Bottom slack above this reads as a half-empty page. The four shipping variants land
# at 0.35"-0.53"; 0.75" is the gap between that band and a page that looks thin.
SLACK_MAX = 0.75
NOTE_FMT = ("NOTE: %s leaves %.2f inches of white at its fitted %.2fpt -- it is short "
            "on content, not on type size.")
WD_STAT_PAGES = 2
WD_FORMAT_PDF = 17


def _sizes():
    pt = PT_MAX
    while pt >= PT_MIN - 1e-9:
        yield round(pt, 2)
        pt -= PT_STEP


class Word:
    """One Word instance for the whole run — opening it per measurement is the
    slowest thing here by an order of magnitude."""

    def __init__(self):
        import win32com.client
        self.app = win32com.client.Dispatch("Word.Application")
        # Word's COM server is multi-use: Dispatch ATTACHES to any Word already running. A
        # leftover from a reaped run sits behind a hidden modal with its doc half-open, and
        # every call on it fails with a junk "Open.Close" AttributeError. A fresh automation
        # Word has zero documents, so any open document means a reused instance: stop loudly.
        n = self.app.Documents.Count
        if n:
            raise SystemExit(
                "fit: attached to an already-running Word with %d document(s) open -- likely a "
                "leftover from a killed run, stuck on a dialog. Close Word (answer any dialog, "
                "or end WINWORD.EXE in Task Manager) and rerun." % n)
        self.app.Visible = False
        self.app.DisplayAlerts = 0

    @staticmethod
    def _copy(path):
        # 2026-11-04: when Word dies with a file open (reaper, MemoryError, RPC fault) it
        # records that PATH under Resiliency\DisabledItems, and every later Open of it stops
        # on "The last time you opened '<file>', it caused a serious error. Do you still want
        # to open it?" -- a modal DisplayAlerts=0 does not suppress, so the hidden run hangs
        # forever. Opening a fresh per-call copy means a crash can only flag a throwaway name.
        import uuid
        tmp = os.path.join(os.path.dirname(path), "_fit-%s.docx" % uuid.uuid4().hex[:12])
        shutil.copyfile(path, tmp)
        return tmp

    @staticmethod
    def _drop(tmp):
        try:
            os.remove(tmp)
        except OSError:
            pass

    def pages(self, path):
        tmp = self._copy(path)
        try:
            d = self.app.Documents.Open(tmp, False, True)
            try:
                return int(d.ComputeStatistics(WD_STAT_PAGES))
            finally:
                d.Close(0)
        finally:
            self._drop(tmp)

    def to_pdf(self, path):
        pdf = os.path.splitext(path)[0] + ".pdf"
        tmp = self._copy(path)
        try:
            d = self.app.Documents.Open(tmp, False, True)
            try:
                d.ExportAsFixedFormat(OutputFileName=pdf, ExportFormat=WD_FORMAT_PDF)
            finally:
                d.Close(0)
        finally:
            self._drop(tmp)
        return pdf

    def quit(self):
        try:
            self.app.Quit()
        except Exception:
            pass


def ink_extent(pdf):
    """Return (ink_bottom_in, page_height_in). Measures the rendered page, not the
    XML — a text-level check cannot tell you the page looks half empty."""
    import pypdfium2 as p
    from PIL import ImageChops
    doc = p.PdfDocument(pdf)
    try:
        page = doc[0]
        img = page.render(scale=1.0).to_pil().convert("L")
        box = ImageChops.invert(img).getbbox()
        dpi = img.height / (page.get_height() / 72.0)
        return ((box[3] if box else 0) / dpi, page.get_height() / 72.0)
    finally:
        # Must close, or the handle stays open and Word's next export of the same
        # path dies with "This file is in use by another application or user."
        doc.close()


def fit_one(name, build, word):
    for pt in _sizes():
        path = build(pt)
        if word.pages(path) == 1:
            return pt, path
    # Nothing fit. Leave the floor-size file on disk so the overflow is visible
    # rather than silently shipping a stale one-page PDF from a previous run.
    return None, path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-pdf", action="store_true", help="skip the Word PDF export")
    a = ap.parse_args()

    word = Word()
    rows, failed = [], []
    try:
        for name, build in M.VARIANTS.items():
            pt, path = fit_one(name, build, word)
            if pt is None:
                failed.append(name)
                print("  %-8s OVERFLOWS one page even at %.2fpt — cut content" % (name, PT_MIN))
                continue
            slack = None
            if not a.no_pdf:
                pdf = word.to_pdf(path)
                bottom, page_h = ink_extent(pdf)
                slack = page_h - bottom
            rows.append((name, pt, slack, os.path.basename(path)))
            print("  %-8s %.2fpt%s" % (name, pt,
                  "" if slack is None else "   bottom slack %.2f\"" % slack))
    finally:
        word.quit()

    print("\n%-8s %-7s %-14s %s" % ("VARIANT", "SIZE", "BOTTOM SLACK", "FILE"))
    for name, pt, slack, f in rows:
        print("%-8s %-7s %-14s %s" % (name, "%.2fpt" % pt,
              "-" if slack is None else "%.2f\"" % slack, f))
    # Slack is a content signal, not a size one — and it is a signal at ANY fitted
    # size, not just at the ceiling. IB M&A sat at 0.92" for a week without warning
    # because the old check also required pt >= PT_MAX, which no variant ever hits:
    # a variant capped below the ceiling by an indivisible page-break block leaves
    # exactly this kind of unusable white, and the fix is another bullet either way.
    for name, pt, slack, _ in rows:
        if slack is not None and slack > SLACK_MAX:
            print("")
            print(NOTE_FMT % (name, slack, pt))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
