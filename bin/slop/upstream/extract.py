"""Parse the fetched upstream rule files into one normalised rule inventory.

Every rule keeps its provenance. Every regex is compile-tested against Python's
`re` and DROPPED LOUDLY if it does not translate -- a silently dropped rule is a
declared input that never arrives, which is the exact failure this repo has been
burned by three times.
"""
import json
import os
import re
from collections import Counter

SRC = os.path.dirname(os.path.abspath(__file__))


def p(n):
    return os.path.join(SRC, n)


out, dropped, salvaged = [], [], []
seen = set()


# JS allows a variable-width lookbehind; Python does not. Every upstream use of
# one is a "start of sentence" anchor, so converting it to a CONSUMING group
# preserves the detection (the match span widens by a char or two, which this
# layer never uses). Salvage explicitly, and only for a leading lookbehind --
# anything else still gets dropped loudly.
LEADING_LOOKBEHIND = re.compile(r"^\(\?<=([^)]*)\)")


def salvage(pattern):
    m = LEADING_LOOKBEHIND.match(pattern)
    if not m:
        return None
    return "(?:%s)" % m.group(1) + pattern[m.end():]


def add(family, rid, kind, pattern, source, hint=""):
    if not pattern or len(pattern) < 2:
        return
    if kind == "regex":
        try:
            re.compile(pattern, re.I)
        except re.error as e:
            fixed = salvage(pattern)
            ok = False
            if fixed:
                try:
                    re.compile(fixed, re.I)
                    pattern, ok = fixed, True
                    salvaged.append((source, rid))
                except re.error:
                    ok = False
            if not ok:
                dropped.append((source, rid, pattern[:60], str(e)))
                return
    key = (kind, pattern.lower())
    if key in seen:
        return
    seen.add(key)
    out.append(dict(family=family, id=rid, kind=kind, pattern=pattern,
                    source=source, hint=hint))


# --- 1. slop-gate (MIT) : {"rules":[{id,match,hint}]} -----------------------
for fn, fam in (("slopgate-vocabulary.json", "vocabulary"),
                ("slopgate-punctuation.json", "punctuation")):
    d = json.load(open(p(fn), encoding="utf-8"))
    for r in d["rules"]:
        kind = "literal" if fam == "punctuation" else "regex"
        add(fam, r["id"], kind, r["match"], "hwajongpark/slop-gate",
            r.get("hint", ""))

# --- 2. slop-cop (MIT) : const NAME = ['a','b'] -----------------------------
ts = open(p("slopcop-wordPatterns.ts"), encoding="utf-8").read()
BLOCK_TS = re.compile(
    r"(?:export\s+)?const\s+([A-Z_]{3,})\s*(?::[^=]*)?=\s*\[(.*?)\]\s*"
    r"(?:as const)?\s*\n", re.S)
for m in BLOCK_TS.finditer(ts):
    name, body = m.group(1), m.group(2)
    # PAIR BLOCKS. `const ELEVATED_REGISTER: [string, string|null][]` holds
    # [flagged, suggested-replacement] tuples. Harvesting every string literal
    # imports the REPLACEMENTS as tells, so the linter flags "use", "help",
    # "show", "try" -- the plain English it is supposed to be steering toward.
    # Caught by scoring a real draft and seeing 'help' and 'now' reported as
    # elevated register. Take element 0 only.
    # NB: re.findall with ONE capture group returns a list of STRINGS, not
    # tuples. Indexing [0] on those took the first CHARACTER of each word, every
    # result then failed add()'s length guard, and the whole family silently
    # became empty -- 'utilize' and 'commence' stopped being detected at all.
    # Caught by test_replacement_words_are_not_rules asserting the flagged side
    # SURVIVED, which is why that assertion is in the test and not just the
    # negative one.
    is_pairs = "[string," in m.group(0)[:m.group(0).find("=")]
    if is_pairs:
        items = re.findall(
            r"\[\s*'([^'\n]{2,60})'\s*,\s*(?:'[^'\n]*'|null)\s*\]", body)
    else:
        items = re.findall(r"'([^'\n]{2,60})'", body)
    for it in items:
        rid = re.sub(r"[^a-z0-9]+", "-", it.lower()).strip("-")
        add(name.lower(), rid, "phrase", it, "awnist/slop-cop")

# --- 3. avoid-ai-writing (MIT) : const NAME = [/re/gi, ...] -----------------
js = open(p("avoidai-patterns.js"), encoding="utf-8").read()

weights = {}
wm = re.search(r"const ISSUE_WEIGHTS\s*=\s*\{(.*?)\n\s*\};", js, re.S)
if wm:
    for k, v in re.findall(r"['\"]?([A-Za-z0-9_-]+)['\"]?\s*:\s*(\d+)",
                           wm.group(1)):
        weights[k] = int(v)

# A JS regex literal: /body/flags  -- body may contain escaped slashes.
RE_LITERAL = re.compile(r"/((?:[^/\\\n]|\\.)+)/([gimsuy]*)")
BLOCK_JS = re.compile(r"const\s+([A-Z_]{3,})\s*=\s*\[(.*?)\n\s*\];", re.S)
for m in BLOCK_JS.finditer(js):
    name, body = m.group(1), m.group(2)
    lits = RE_LITERAL.findall(body)
    for i, (pat, _flags) in enumerate(lits):
        add(name.lower(), "%s-%d" % (name.lower(), i), "regex", pat,
            "conorbronsdon/avoid-ai-writing")

# --- 4. slopster (MIT) : Vale YAML `tokens:` -------------------------------
META = re.compile(r"[\\\[\]()|*+?{}^$]")
for fn in ("slopster-BannedWords.yml", "slopster-AISlop.yml",
           "slopster-WeakWords.yml", "slopster-Openers.yml"):
    txt = open(p(fn), encoding="utf-8").read()
    fam = fn.replace("slopster-", "").replace(".yml", "").lower()
    intok = False
    for line in txt.splitlines():
        if re.match(r"^\s*tokens:\s*$", line):
            intok = True
            continue
        if not intok:
            continue
        mm = re.match(r"^\s*-\s*(.+?)\s*$", line)
        if not mm:
            if line.strip():
                intok = False
            continue
        tok = mm.group(1).strip().strip("'\"")
        kind = "regex" if META.search(tok) else "phrase"
        rid = re.sub(r"[^a-z0-9]+", "-", tok.lower())[:48].strip("-")
        add(fam, rid, kind, tok, "t0ddharris/slopster")

# --- 4b. retext-simplify (MIT) : wordiness map, NOT an AI tell -------------
# Kept in a separate family and marked `clarity` downstream. upstream
# avoid-ai-writing makes the same distinction in its own weight table
# ("Wordiness, not an AI-frequency marker") and it matters: penalising
# "utilize" as evidence of a machine is how a scorer starts lying.
_simplify = os.path.join(SRC, "retextsimplify-patterns.js")
if os.path.exists(_simplify):
    txt = open(_simplify, encoding="utf-8").read()
    for m in re.finditer(r"^\s*'([^'\n]{3,50})'\s*:\s*\{", txt, re.M):
        phrase = m.group(1)
        rid = re.sub(r"[^a-z0-9]+", "-", phrase.lower()).strip("-")
        add("wordiness", rid, "phrase", phrase, "retextjs/retext-simplify")

# --- 5. no-ai-slop (MIT) : prose skill, harvest quoted phrases -------------
md = open(p("noaislop-SKILL.md"), encoding="utf-8").read()
for m in re.finditer(r'"([a-z][a-z\' -]{3,40})"', md):
    phrase = m.group(1).strip()
    rid = re.sub(r"[^a-z0-9]+", "-", phrase).strip("-")
    add("noaislop-phrase", rid, "phrase", phrase, "petergyang/no-ai-slop")

json.dump(dict(rules=out, upstream_weights=weights, dropped=dropped, salvaged=salvaged),
          open(p("extracted.json"), "w", encoding="utf-8"),
          indent=1, ensure_ascii=False)

print("TOTAL RULES:", len(out))
print("BY SOURCE:", dict(Counter(r["source"] for r in out)))
print("BY KIND:", dict(Counter(r["kind"] for r in out)))
fams = Counter(r["family"] for r in out)
print("FAMILIES:", len(fams))
print("TOP FAMILIES:", fams.most_common(12))
print("UPSTREAM WEIGHTS:", len(weights), "keys")
print("SALVAGED (variable-width lookbehind -> consuming group):", len(salvaged))
print("DROPPED (would not compile in Python re):", len(dropped))
for d in dropped[:12]:
    print("   ", d)
