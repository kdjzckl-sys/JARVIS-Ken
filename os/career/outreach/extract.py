#!/usr/bin/env python3
"""Pull the email body out of a contact file. One implementation, shared.

    py -3 extract.py <slug>            # print what would be scored
    py -3 extract.py --audit           # every s-and-t draft, with its shape

WHY THIS FILE EXISTS

  A first attempt at auditing the backlog scored 88 drafts and reported that 69
  of them failed on length and 69 on the ask. Both numbers were artefacts: only
  **15 of 110** drafts use the fenced-block convention. The other 95 carry the
  email inside a `>` blockquote, and the crude extractor -- which stripped every
  line starting with `>`, `-`, `|` or `**` -- threw away the email and scored the
  surrounding VERIFY notes and provenance prose instead.

  So the rule is: one extractor, in one place, that knows every shape the CRM
  actually contains, and that says which shape it found. A score computed over
  the wrong text is worse than no score, because it looks like a measurement.

THE SHAPES, IN PRECEDENCE ORDER

  1. a fenced block inside `## Draft`      -- the current convention (15 files)
  2. the longest `>` blockquote run there  -- the older convention (95 files)
  3. nothing                               -- say so; never guess

  A `**Subject:**` line inside the quote is metadata for Kenneth, not body, and
  the signature block is appended by the transport (`signature` in
  st-emails.json) -- including either would double-count words against a band
  measured on body text.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import score as sc  # noqa: E402

DRAFT = re.compile(r"(?ms)^##\s+Draft\b[^\n]*\n(.*?)(?=^##\s|\Z)")
FENCE = re.compile(r"```[a-z]*\n(.*?)```", re.S)
SUBJECT_LINE = re.compile(r"(?im)^\s*\**\s*subject\s*:?\**\s*.*$")
SIG = re.compile(r"(?ms)\n\s*Kenneth Lionel\s*\n.*\Z")
MIN_WORDS = 25


def _blockquote(section):
    """The longest contiguous run of `>` lines. Longest, not first: these
    sections open with short quoted fragments of evidence before the draft."""
    runs, cur = [], []
    for line in section.splitlines():
        if line.lstrip().startswith(">"):
            cur.append(re.sub(r"^\s*>\s?", "", line))
        else:
            if cur:
                runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    if not runs:
        return ""
    best = max(runs, key=lambda r: sum(len(x.split()) for x in r))
    return "\n".join(best).strip()


def body_of(slug, fm=None):
    """Returns (body, shape). shape is 'fenced', 'blockquote' or 'none'."""
    fm = fm if fm is not None else sc.contact_fm(slug)
    m = DRAFT.search(fm.get("_body", ""))
    if not m:
        return "", "none"
    section = m.group(1)
    f = FENCE.search(section)
    body, shape = (f.group(1), "fenced") if f else (_blockquote(section), "blockquote")
    body = SUBJECT_LINE.sub("", body)
    body = SIG.sub("", body).strip()
    if len(body.split()) < MIN_WORDS:
        return "", "none"
    return body, shape


def lane_drafts(lane="s-and-t"):
    """Every contact in a lane that carries a usable draft body."""
    out = []
    for f in sorted(sc.CONTACTS.glob("*.md")):
        if f.name == "README.md":
            continue
        fm = sc.contact_fm(f.stem)
        if (fm.get("network") or "") != lane:
            continue
        body, shape = body_of(f.stem, fm)
        if not body:
            continue
        out.append({"id": f.stem, "subject": fm.get("headline", ""), "body": body,
                    "level": fm.get("tier") or "unknown", "shape": shape,
                    "planned": fm.get("planned_first_touch", ""),
                    "anchors": sc.anchors_for(f.stem, fm)})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--audit", action="store_true")
    ap.add_argument("--lane", default="s-and-t")
    a = ap.parse_args()
    if a.audit:
        rows = lane_drafts(a.lane)
        shapes = {}
        for r in rows:
            shapes[r["shape"]] = shapes.get(r["shape"], 0) + 1
        print("EXTRACTION AUDIT - lane %s, %d usable draft(s)" % (a.lane, len(rows)))
        for k, v in sorted(shapes.items()):
            print("  %-12s %3d" % (k, v))
        print("\n  %-26s%-12s%6s" % ("id", "shape", "words"))
        for r in rows:
            print("  %-26s%-12s%6d" % (r["id"], r["shape"], len(r["body"].split())))
        return 0
    if not a.slug:
        ap.error("pass a slug or --audit")
    body, shape = body_of(a.slug)
    print("shape: %s   words: %d\n" % (shape, len(body.split())))
    print(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
