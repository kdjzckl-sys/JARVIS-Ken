"""Shared plumbing for the slop layer. Deterministic, no LLM, no keys, no network.

CONTRACT (same shape as bin/intent/_lib.py, deliberately)

  Every scorer reads the lexicon through load_lexicon(); every consumer reads the
  store through read_jsonl(); every writer goes through the atomic writers here.
  Nothing else touches either. That is the whole contract.

WHY THIS IS CLASS C

  docs/token-optimization.md's routing law says to ask "does this need an LLM at
  all" FIRST, because it is the cheapest route in the catalog. Judging whether a
  sentence contains "delve", an em-dash pile-up, or a "not just X, but Y"
  antithesis does not need a model -- it needs a list and a regex engine. The
  eval gate currently spends a judge call on a `voice` criterion whose guide
  literally reads "30=reads AI-generated". This layer answers the mechanical half
  of that question for $0, BEFORE the model call.

WHAT IT DOES NOT CLAIM

  This is NOT an "AI detector". It cannot tell you whether a model wrote a
  passage, and no honest tool can -- the published classifiers are unreliable and
  fail hardest on non-native English. It measures one thing: the density of
  named, published tells in a piece of text. High score = reads like slop. That
  is a style verdict, not an authorship verdict, and the CLI says so.

THE BOM RULE

  Every JSON writer here goes through write_json_atomic. A UTF-8 BOM in a store
  file is not cosmetic in this repo -- it has already emptied deals.json once
  (memory: project_deals_bom_verified_wipe). temp + os.replace, utf-8 no BOM,
  newline="\\n", every time.
"""
from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

LEXICON = os.path.join(HERE, "lexicon.json")
PROPOSED = os.path.join(HERE, "lexicon.proposed.json")
CORPORA = os.path.join(HERE, "corpora.json")
STORE_DIR = os.path.join(REPO, "areas", "learning", "slop")
PERF = os.path.join(STORE_DIR, "performance.jsonl")
BASELINE = os.path.join(STORE_DIR, "baseline.json")

TODAY = date.today().isoformat()

# Windows consoles default to cp1252 and this tool's entire job is printing text
# that contains em dashes, smart quotes and ellipses. An unencodable glyph must
# never take down a run over a print statement.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# --- io ---------------------------------------------------------------------

def write_json_atomic(path, data):
    """temp + os.replace. Never a torn read, never a BOM."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = "%s.tmp-%d" % (path, os.getpid())
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def read_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def read_jsonl(path):
    """Tolerant reader. A half-written final line is skipped, not fatal -- an
    append-only store read by a scheduled task WILL be read mid-append."""
    if not os.path.exists(path):
        return []
    rows = []
    with open(path, "r", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return rows


def append_jsonl(path, row):
    """Append one row, guaranteeing the previous line ended. The missing
    trailing newline is a real defect in this repo, not a hypothetical."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    needs_nl = False
    if os.path.exists(path) and os.path.getsize(path) > 0:
        with open(path, "rb") as f:
            f.seek(-1, os.SEEK_END)
            needs_nl = f.read(1) != b"\n"
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        if needs_nl:
            f.write("\n")
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def load_lexicon(path=None):
    lex = read_json(path or LEXICON)
    if lex is None:
        raise SystemExit("lexicon not found: %s" % (path or LEXICON))
    return lex


def read_text(path):
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        return f.read()


# --- text extraction --------------------------------------------------------

FRONTM_RE = re.compile(r"\A---\n.*?\n---\n", re.S)
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_RE = re.compile(r"`[^`\n]*`")
TABLEROW_RE = re.compile(r"^[ \t]*\|.*\|[ \t]*$", re.M)
MDLINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
WIKILINK_RE = re.compile(r"\[\[([^\]|]*)(?:\|[^\]]*)?\]\]")
URL_RE = re.compile(r"https?://\S+|www\.\S+")
HTML_RE = re.compile(r"<[^>]+>")
MARKER_RE = re.compile(r"^[ \t]*(?:#{1,6}|[-*+]|\d+\.|>)[ \t]+", re.M)
EMPH_RE = re.compile(r"[*_~]{1,3}")


def extract_prose(md):
    """Strip everything that is not prose a human reads as sentences.

    This is not cosmetic. A rule for the word "robust" would otherwise fire on a
    dependency name inside a code fence, and an em-dash rate computed across a
    markdown table measures the table, not the writing. Link TEXT is kept (it is
    prose); link TARGETS are dropped (they are not).
    """
    if not md:
        return ""
    t = FRONTM_RE.sub("", md)
    t = FENCE_RE.sub(" ", t)
    t = TABLEROW_RE.sub(" ", t)
    t = INLINE_RE.sub(" ", t)
    t = MDLINK_RE.sub(r"\1", t)
    t = WIKILINK_RE.sub(r"\1", t)
    t = URL_RE.sub(" ", t)
    t = HTML_RE.sub(" ", t)
    t = MARKER_RE.sub("", t)
    t = EMPH_RE.sub("", t)
    return t


WORD_RE = re.compile(r"[A-Za-z][A-Za-z'’\-]*")

# Sentence-final punctuation followed by whitespace. Split is deliberately
# CONSERVATIVE: under-splitting (one long sentence) is far cheaper than
# shattering "U.S." or "3.9", because sentence-length VARIANCE is a feature and
# a false split manufactures short sentences that were never written.
SENT_SPLIT_RE = re.compile(r"(?<=[.!?…])[\"'”’)\]]*\s+")
ABBREV = {
    "mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st", "vs", "etc", "e.g",
    "i.e", "eg", "ie", "approx", "inc", "ltd", "co", "corp", "no", "fig",
    "al", "u.s", "u.k", "p.s", "a.m", "p.m", "est", "ca", "cf", "vol",
}


def words(text):
    return WORD_RE.findall(text or "")


def sentences(text):
    """Split into sentences, re-joining splits that landed on an abbreviation or
    a decimal point."""
    text = re.sub(r"\s+", " ", (text or "")).strip()
    if not text:
        return []
    parts = SENT_SPLIT_RE.split(text)
    out = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if out:
            prev = out[-1]
            tail = re.split(r"\s", prev.rstrip())[-1].rstrip(".").lower()
            tail = tail.strip("(\"'“‘")
            if tail in ABBREV or re.fullmatch(r"\d+", tail):
                out[-1] = prev + " " + part
                continue
        out.append(part)
    return out


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text or "") if p.strip()]


# --- normalisation ----------------------------------------------------------

# Cyrillic/Greek homoglyphs. An obfuscated "delve" (Cyrillic e) defeats a plain
# word list; upstream (conorbronsdon/avoid-ai-writing) folds these before
# matching and so do we. Cheap, and it closes an obvious evasion.
HOMOGLYPHS = {
    "а": "a", "е": "e", "о": "o", "р": "p", "с": "c",
    "у": "y", "х": "x", "і": "i", "А": "A", "Е": "E",
    "О": "O", "Р": "P", "С": "C", "Х": "X",
    "ο": "o", "Ο": "O", "α": "a", "Α": "A",
    "ρ": "p", "Ρ": "P", "ε": "e", "Β": "B",
}


def defang(text):
    """NFKC + homoglyph fold + smart-punctuation fold, for MATCHING only.

    Never use this for the punctuation features -- folding an em dash to a
    hyphen would erase the single most-cited tell before it is counted. Order
    matters: features first, defang second.
    """
    t = unicodedata.normalize("NFKC", text or "")
    if any(ch in HOMOGLYPHS for ch in t):
        t = "".join(HOMOGLYPHS.get(ch, ch) for ch in t)
    return (t.replace("’", "'").replace("‘", "'")
             .replace("“", '"').replace("”", '"')
             .replace("…", "..."))


def pct(n, d):
    return 0.0 if not d else round(100.0 * n / d, 2)


def per_1k(n, words_count):
    """Rate per 1,000 words. The unit for every density feature, so a 200-word
    post and a 4,000-word brief are comparable."""
    return 0.0 if not words_count else round(1000.0 * n / words_count, 3)
