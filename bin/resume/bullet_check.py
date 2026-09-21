# -*- coding: utf-8 -*-
"""Two-bullet-minimum gate.

Kenneth, 2026-09-21: "make sure everything I did has 2 bullet points minimum: this
goes for all my resumes not just S&T." This enforces it, so the rule cannot regress
the next time a variant needs a line back and a `short` set looks like free space.

It builds every variant IN MEMORY (nothing is written to disk, no Word, no PDF, no
COM) and fails if any experience entry renders with fewer than two bullets. Class C:
deterministic, no model, no keys. Run it before fit.py.

    python bin/resume/bullet_check.py          # gate the composed variants
    python bin/resume/bullet_check.py --sets   # also gate every set in content.py

WHY A COMPOSED CHECK AND NOT JUST A content.py CHECK: a bullet list is chosen per
variant by key, so a one-bullet set is only a bug on the pages that actually call
it. `--sets` reports the source lists too, which is what you want when adding a new
key rather than a new page.

Education is exempt -- it is an entry plus an Honors line, never a bulleted role.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_resume

MINIMUM = 2
# Matched against the text before the first "  |" in an entry's left column.
EXEMPT = ("Seton Hall University, Stillman School of Business",)

_log = []
_Resume = build_resume.Resume


class _Spy(_Resume):
    """Records the composition instead of producing a document."""

    def section(self, title):
        _log.append(["SECTION", title, 0])
        return _Resume.section(self, title)

    def entry(self, left, right, subtitle=None):
        _log.append(["ENTRY", left.split("  |")[0], 0])
        return _Resume.entry(self, left, right, subtitle)

    def bullets(self, items):
        if _log and _log[-1][0] == "ENTRY":
            _log[-1][2] += len(items)
        else:
            _log.append(["ORPHAN", "bullets with no entry above them", len(items)])
        return _Resume.bullets(self, items)

    def bullets_lead(self, pairs):
        # The one-line lead-bullet project stub. PROJ was deleted 2026-09-21 because a
        # one-line project cannot satisfy the minimum; flag any attempt to bring it back.
        _log.append(["STUB", "one-line lead-bullet block", len(pairs)])
        return _Resume.bullets_lead(self, pairs)

    def save(self, path):
        return path  # never write


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sets", action="store_true",
                    help="also report every bullet list in content.py, not just composed pages")
    ap.add_argument("-q", "--quiet", action="store_true", help="only print failures")
    a = ap.parse_args()

    build_resume.Resume = _Spy
    import make_all as M
    import content as C
    M.Resume = _Spy

    failures = []
    for name, build in M.VARIANTS.items():
        del _log[:]
        build()
        if not a.quiet:
            print("=" * 72)
            print(name.upper())
        for kind, label, count in _log:
            if kind == "SECTION":
                if not a.quiet:
                    print("  ## %s" % label)
            elif kind == "ENTRY":
                if label in EXEMPT:
                    if not a.quiet:
                        print("     %-50s  (education, exempt)" % label)
                    continue
                short = count < MINIMUM
                if short:
                    failures.append((name, label, count))
                if not a.quiet:
                    print("     %-50s  %d bullets%s"
                          % (label, count, "   <<< ONLY %d" % count if short else ""))
            else:
                failures.append((name, "%s: %s" % (kind, label), count))
                print("     [%s] %s (x%d)   <<< NOT A TWO-BULLET ENTRY" % (kind, label, count))

    if a.sets:
        print("=" * 72)
        print("BULLET LISTS IN content.py")
        for attr in sorted(dir(C)):
            value = getattr(C, attr)
            if not (attr.endswith("_B") and isinstance(value, dict)):
                continue
            for key, items in value.items():
                short = len(items) < MINIMUM
                if short:
                    failures.append(("content.py", "%s[%r]" % (attr, key), len(items)))
                print("  %-14s %-10s %d%s"
                      % (attr, key, len(items), "   <<< ONLY %d" % len(items) if short else ""))

    print("=" * 72)
    if failures:
        print("FAIL -- %d item(s) under the %d-bullet minimum:" % (len(failures), MINIMUM))
        for variant, label, count in failures:
            print("   %-10s %-48s %d" % (variant, label, count))
        print("")
        print("Fix by splitting an approved sentence at its own hinge -- never by")
        print("inventing a claim. If the page then overflows, the rule has charged you")
        print("an ENTRY cut: measure the candidates through Word before choosing one.")
        return 1
    print("PASS -- every entry on all %d variants carries %d+ bullets."
          % (len(M.VARIANTS), MINIMUM))
    return 0


if __name__ == "__main__":
    sys.exit(main())
