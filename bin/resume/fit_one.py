# -*- coding: utf-8 -*-
"""Fit, build and export ONE page: a standing variant or a tailored one-off.

    py -3 bin/resume/fit_one.py buyside_pe          # fit + docx + PDF + slack report
    py -3 bin/resume/fit_one.py buyside_pe --no-pdf # size only
    py -3 bin/resume/fit_one.py buyside_pe --add fomc  # build with a dropped block put back

Same fitter, same Word COM path and same slack rule as fit.py, but it opens Word for a
single page instead of all seven. That makes it the cheaper choice for a one-job tailoring,
and the only choice when memory is tight. Tailored pages live in make_all.TAILORED.
"""
import argparse, functools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_all as M
import fit as F


def main():
    pages = dict(M.VARIANTS, **getattr(M, "TAILORED", {}))
    ap = argparse.ArgumentParser()
    ap.add_argument("name", choices=sorted(pages))
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--add", action="append", default=[],
                    help="put a block back that the builder drops by default (e.g. fomc)")
    a = ap.parse_args()

    build = pages[a.name]
    if a.add:
        default_drop = build.__defaults__[1] if build.__defaults__ and len(build.__defaults__) > 1 else ()
        build = functools.partial(build, drop=tuple(d for d in default_drop if d not in a.add))

    word = F.Word()
    try:
        pt, path = F.fit_one(a.name, build, word)
        if pt is None:
            print("%s OVERFLOWS one page even at %.2fpt: cut content" % (a.name, F.PT_MIN))
            return 1
        line = "%s %.2fpt  %s" % (a.name, pt, os.path.basename(path))
        if not a.no_pdf:
            pdf = word.to_pdf(path)
            bottom, page_h = F.ink_extent(pdf)
            slack = page_h - bottom
            line += '   bottom slack %.2f"' % slack
            print(line)
            print("PDF:", pdf)
            if slack > F.SLACK_MAX:
                print(F.NOTE_FMT % (a.name, slack, pt))
        else:
            print(line)
    finally:
        word.quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
