"""Harvest PRESCRIPTIONS (bad -> good) from the already-vendored upstream sources.

The slop layer (bin/slop/) answers "what reads as machine-written". It does not
answer "then what do I write instead": 583 of its 628 rules carry an empty hint.

That gap is not because the data is missing. It is because the extractor threw
it away. Three concrete losses, each measured, each recovered here:

  1. retext-simplify defines 327 patterns and EVERY ONE carries a `replace: []`
     array. bin/slop/upstream/extract.py matched only `'quoted keys'`, so it
     captured 125 and silently missed 202 unquoted single-word keys, then
     discarded all 327 replacement arrays.
  2. slop-cop ships ELEVATED_REGISTER as [flagged, replacement] tuples.
     bin/slop/upstream/extract.py keeps the flagged side by design and drops
     the replacement side.
  3. avoid-ai-writing attaches a static `suggestion:` string to a number of its
     patterns. Only the pattern was read.

Nothing is re-fetched. Every byte parsed here is already in
bin/slop/upstream/ under a vendored MIT LICENSE (bin/slop/upstream/licenses/).

A phrase that no rule flags is still worth a prescription, so this does NOT
require a lexicon join to be useful -- but where a join exists it is recorded,
because that join is what turns a flag into an instruction.
"""
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
UP = os.path.join(ROOT, "bin", "slop", "upstream")
LEX = os.path.join(ROOT, "bin", "slop", "lexicon.json")

pairs = {}
stats = Counter()
conflicts = []

# Built by codepoint on purpose. Every regex in this file that has to talk
# ABOUT a backslash is assembled rather than written as a literal: a shell
# heredoc silently collapses a doubled backslash, and this repo has already
# lost an afternoon to exactly that (see the shell-patch escape-collapse note).
BACKSLASH = chr(92)
# Matches one single-quoted JS string, honouring backslash escapes.
SQ_STRING = "'((?:[^'" + BACKSLASH * 2 + "]|" + BACKSLASH * 2 + ".)*)'"
# Matches a literal backslash-b (a regex word boundary) inside a pattern STRING.
LITERAL_WB = BACKSLASH * 2 + "b"


def norm_id(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:48]


def add(phrase, replace, source, cls, omit=False):
    """Record one prescription. First source wins; later ones widen the options."""
    phrase = phrase.strip()
    if not phrase or len(phrase) < 2:
        return
    replace = [r.strip() for r in replace if r and r.strip() and r.strip().lower() != phrase.lower()]
    if not replace and not omit:
        stats["skipped_no_replacement"] += 1
        return
    key = phrase.lower()
    if key in pairs:
        prev = pairs[key]
        new = [r for r in replace if r not in prev["replace"]]
        if new:
            prev["replace"].extend(new)
            prev["also_from"] = sorted(set(prev.get("also_from", []) + [source]))
            conflicts.append((phrase, prev["source"], source))
        prev["omit"] = prev["omit"] or omit
        stats["merged"] += 1
        return
    pairs[key] = {
        "id": norm_id(phrase),
        "phrase": phrase,
        "replace": replace,
        "omit": bool(omit),
        "class": cls,
        "source": source,
    }
    stats["added_" + source.split("/")[-1]] += 1


def note(phrase, text, source, cls):
    """Record guidance that is not a drop-in substitution."""
    phrase = phrase.strip()
    text = (text or "").strip()
    if not phrase or not text or len(phrase) < 2:
        return
    key = phrase.lower()
    if key in pairs:
        if not pairs[key].get("note"):
            pairs[key]["note"] = text
        return
    pairs[key] = {
        "id": norm_id(phrase),
        "phrase": phrase,
        "replace": [],
        "omit": False,
        "note": text,
        "class": cls,
        "source": source,
    }
    stats["note_" + source.split("/")[-1]] += 1


# --- 1. retext-simplify (MIT) -------------------------------------------
# Entries are `'quoted key': { replace: [...], omit: true }` OR `bareKey: {...}`.
# The bare-key form is 202 of the 327 and is what the slop extractor missed.
SIMPLIFY = os.path.join(UP, "retextsimplify-patterns.js")
if os.path.exists(SIMPLIFY):
    body = open(SIMPLIFY, encoding="utf-8").read()
    body = body.split("export const patterns = {", 1)[-1]
    entry = re.compile(
        r"^  (?:'(?P<q>[^'\n]+)'|(?P<b>[A-Za-z][A-Za-z0-9_]*))\s*:\s*\{"
        r"(?P<body>.*?)^  \}",
        re.M | re.S,
    )
    for m in entry.finditer(body):
        phrase = m.group("q") or m.group("b")
        blob = m.group("body")
        reps = re.findall(SQ_STRING, blob.split("replace:", 1)[-1]) if "replace:" in blob else []
        reps = [r.replace(BACKSLASH + "'", "'") for r in reps]
        omit = "omit: true" in blob
        add(phrase, reps, "retextjs/retext-simplify", "wordiness", omit)
    stats["simplify_entries_seen"] = len(entry.findall(body))

# --- 2. slop-cop ELEVATED_REGISTER (MIT) --------------------------------
for fn in ("slopcop-wordPatterns.ts", "slopcop-rules.ts"):
    fp = os.path.join(UP, fn)
    if not os.path.exists(fp):
        continue
    txt = open(fp, encoding="utf-8").read()
    for m in re.finditer(r"const\s+(\w+)\s*:\s*\[string,\s*string\s*\|\s*null\]\[\]\s*=\s*\[(.*?)\n\]", txt, re.S):
        for bad, good in re.findall(r"\[\s*'([^']+)'\s*,\s*(?:'([^']*)'|null)\s*\]", m.group(2)):
            add(bad, [good], "awnist/slop-cop", "ai_tell")

# --- 3. avoid-ai-writing static suggestions (MIT) -----------------------
# These are guidance ("cut, or name what specifically runs deep"), not drop-in
# substitutions, so they land in `note` and never in `replace`. Function-valued
# suggestions are executable upstream logic; this layer reads data and never
# runs upstream code, so they are counted and skipped.
AVOID = os.path.join(UP, "avoidai-patterns.js")
if os.path.exists(AVOID):
    txt = open(AVOID, encoding="utf-8").read()
    stats["avoidai_fn_suggestions_skipped"] = len(re.findall(r"suggestion:\s*(?:\(|typeof)", txt))
    for m in re.finditer(r"word:\s*'([^']+)'[^{}]*?suggestion:\s*'([^']+)'", txt, re.S):
        note(m.group(1), m.group(2), "conorbronsdon/avoid-ai-writing", "ai_tell")

# --- 4. slop-gate hints already in the lexicon (MIT) ---------------------
# 39 rules already carry a usable hint. Mirroring them here means one file
# answers "what do I write instead", rather than two half-answers.
if os.path.exists(LEX):
    lex = json.load(open(LEX, encoding="utf-8"))
    for fam, f in lex["families"].items():
        for r in f["rules"]:
            h = (r.get("hint") or "").strip()
            if h and r["kind"] == "regex":
                bare = re.sub(LITERAL_WB + "|[()?:]", "", r["pattern"]).strip()
                if bare and bare.isalpha():
                    note(bare, h, r["source"], f.get("category", "ai_tell"))

# --- join: which lexicon rules can now be prescribed for -----------------
joined = 0
if os.path.exists(LEX):
    lex = json.load(open(LEX, encoding="utf-8"))
    total_rules = 0
    for fam, f in lex["families"].items():
        for r in f["rules"]:
            total_rules += 1
            probe = r["pattern"] if r["kind"] == "phrase" else re.sub(LITERAL_WB, "", r["pattern"])
            probe = probe.strip().lower()
            if probe in pairs:
                pairs[probe].setdefault("slop_rules", []).append(r["id"])
                joined += 1
    stats["lexicon_rules"] = total_rules
stats["lexicon_rules_joined"] = joined

OUT = os.path.join(HERE, "rewrites.json")
doc = {
    "version": 1,
    "generated": {"by": "bin/style/extract_rewrites.py", "count": len(pairs)},
    "ratified_by_kenneth": False,
    "_doc": (
        "Prescriptions (bad -> good), harvested from the ALREADY-VENDORED MIT "
        "sources under bin/slop/upstream/. Nothing is fetched. Do not hand-edit: "
        "add local prescriptions to LOCAL_PAIRS and re-run."
    ),
    "attribution": {
        "retextjs/retext-simplify": "MIT - bin/slop/upstream/licenses/retextjs_retext-simplify.LICENSE",
        "awnist/slop-cop": "MIT - bin/slop/upstream/licenses/awnist_slop-cop.LICENSE",
        "conorbronsdon/avoid-ai-writing": "MIT - bin/slop/upstream/licenses/conorbronsdon_avoid-ai-writing.LICENSE",
        "hwajongpark/slop-gate": "MIT - bin/slop/upstream/licenses/hwajongpark_slop-gate.LICENSE",
    },
    "stats": dict(stats),
    "pairs": dict(sorted(pairs.items())),
}
json.dump(doc, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

print("PRESCRIPTIONS:", len(pairs))
print("  with a drop-in replacement:", sum(1 for v in pairs.values() if v["replace"]))
print("  delete-is-an-option (omit):", sum(1 for v in pairs.values() if v["omit"]))
print("  guidance-only (note):      ", sum(1 for v in pairs.values() if v.get("note") and not v["replace"]))
print("BY SOURCE:", dict(Counter(v["source"] for v in pairs.values())))
print("JOINED to lexicon rules:", joined, "of", stats.get("lexicon_rules", 0))
print("STATS:", dict(stats))
if conflicts:
    print("MERGED (same phrase, >1 source):", len(conflicts))
