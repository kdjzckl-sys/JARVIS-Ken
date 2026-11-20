"""Machine-check every quoted passage in the Auctus draft against the fetched eCFR source.

Usage: python -I tmp_verify.py
"""
import glob
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")

DRAFT = "areas/content/auctus/drafts/post.md"
SRC_GLOB = "C:/Users/lionelke/AppData/Local/Temp/ecfr262/*.xml"


def normalize(text):
    """Collapse to a comparable form: strip tags, unify quotes/dashes/spaces, lowercase."""
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("&gt;", ">").replace("&lt;", "<").replace("&amp;", "&")
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2014", " ").replace("\u2013", " ")
    text = text.replace("\u00a7", "").replace("\u2265", ">=").replace("\u2264", "<=")
    text = re.sub(r"\s+", " ", text)
    return text.lower().strip()


def as_needle(text):
    """A quote's terminal punctuation belongs to my sentence, not the source. Strip it."""
    return normalize(text).rstrip(".,;:")


source = ""
for path in sorted(glob.glob(SRC_GLOB)):
    with open(path, encoding="utf-8") as fh:
        source += " " + normalize(fh.read())

with open(DRAFT, encoding="utf-8") as fh:
    draft_raw = fh.read()

# ASCII purity check (PS 5.1 console pipe mangles non-ASCII; see 2026-08-23 finding).
bad = [(i, ch) for i, ch in enumerate(draft_raw) if ord(ch) > 127]
print("non-ASCII bytes in draft: %d" % len(bad))
for i, ch in bad[:10]:
    print("   offset %d: U+%04X %r  ...%s..." % (i, ord(ch), ch, draft_raw[max(0, i - 40):i + 40]))
print("em/en dashes: %d" % (draft_raw.count("\u2014") + draft_raw.count("\u2013")))
print("double-hyphen runs: %d" % len(re.findall(r"--", draft_raw)))
words = len(re.findall(r"[A-Za-z0-9'$,.()-]+", draft_raw))
print("approx word count: %d" % words)
print()

# Quotes alternate: splitting on the ASCII double quote puts every quoted span at an odd index.
segments = draft_raw.split('"')
if len(segments) % 2 == 0:
    print("WARNING: odd number of double quotes in draft - unbalanced quoting")
quotes = [s for i, s in enumerate(segments) if i % 2 == 1 and len(s.split()) >= 4]
print("quoted passages found: %d" % len(quotes))
fails = 0
for q in quotes:
    needle = as_needle(q)
    ok = needle in source
    if not ok:
        fails += 1
    print("  [%s] %s" % ("MATCH" if ok else "NO MATCH", q[:110].replace("\n", " ")))
print()
print("RESULT: %d quoted passages, %d unmatched" % (len(quotes), fails))

# Arithmetic claims asserted in the draft.
checks = [
    ("1 kg = 2.2 lbs", round(1 / 0.45359237, 1) == 2.2),
    ("3 lbs > 1 kg (acute LQG trigger)", 3 * 0.45359237 > 1.0),
    ("100 kg = 220 lbs", round(100 / 0.45359237) == 220),
    ("1,000 kg = 2,200 lbs", round(1000 / 0.45359237) == 2205 or abs(1000 / 0.45359237 - 2200) < 10),
    ("6,000 kg = 13,200 lbs", abs(6000 / 0.45359237 - 13200) < 40),
    ("90 kg/month x 12 months = 1,080 kg", 90 * 12 == 1080),
    ("1,080 kg >= 1,000 kg trigger", 90 * 12 >= 1000),
    ("90 kg <= 100 kg VSQG line", 90 <= 100),
]
for label, ok in checks:
    print("  [%s] %s" % ("OK" if ok else "FAIL", label))
