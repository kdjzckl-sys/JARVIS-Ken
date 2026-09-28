#!/usr/bin/env python3
"""Human-voice gate: the one content rule on Auctus auto-send.

Kenneth, 2026-09-28: auto-send is acceptable; "it can't read like AI, that's
the only rule." This module is that rule made checkable. Class C: no LLM, no
keys, no network. A message that trips any check is DENIED at the send gate,
not warned. A model's opinion of "sounds human" drifts between versions; a
regex does not.

Two layers:
  1. Per-message tells (check_voice). These are the patterns a recipient reads
     as machine-written in a short cold email: dashes used as pauses, markdown,
     the stock AI vocabulary from the vendored slop lexicon, template openers
     and closers, a vague "15 minutes" ask with no day named, and length.
  2. Batch sameness (batch_boilerplate). What gives automated outbound away
     is two prospects comparing notes, not any one sentence. Measured
     2026-09-28 on 65 real drafts: 53 carried "Auctus builds AI operations
     infrastructure for..." and 56 carried "Worth 15 minutes". A message whose
     5-grams are mostly shared with others in the same batch is a template.

The compliance footer (postal address + unsubscribe line) is stripped before
any check. It is identical by law and must not count as boilerplate.
"""

from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLOP_DIR = HERE.parent / "slop"

MAX_WORDS = 120          # body, footer excluded. Median real draft = 77.
MAX_SUBJECT_WORDS = 7
SHINGLE_N = 5
MAX_BATCH_SHARE = 0.30   # >30% of a message's 5-grams shared with the batch = template

# Characters a person typing a cold email in Gmail almost never produces.
DASHES = ("—", "–", "‒", "―", "−", "‑", "﹘", "﹣", "－", " -- ")
FOOTER_MAX_WORDS = 20
FOOTER_MAX_LINES = 3

# Short-email tells that the fleet-calibrated slop lexicon does not carry
# (it was tuned on 900 long agent briefs, not 80-word emails). Each one either
# appeared in the real draft corpus or is a textbook cold-email template line.
PHRASES = [
    (r"\bi hope (this|you|your)\b", "template opener 'I hope this/you...'"),
    (r"\bi came across\b", "template opener 'I came across'"),
    (r"\bi wanted to reach out\b", "template opener 'I wanted to reach out'"),
    (r"\breaching out (because|to)\b", "template opener 'reaching out'"),
    (r"\bquick question\b", "template line 'quick question'"),
    (r"\bauctus builds\b", "pitch sentence shared across the whole corpus ('Auctus builds...')"),
    (r"\bai[- ]powered\b", "'AI-powered'"),
    (r"\b(seamless(ly)?|streamlin\w+|leverag\w+|empower\w*|elevate|unlock\w*|robust|cutting[- ]edge|game[- ]chang\w+|revolutioni\w+|supercharg\w+|harness\w*|delve|tailored|holistic|synerg\w+)\b", "stock AI vocabulary"),
    (r"\b(in today's|fast[- ]paced|ever[- ]changing|landscape|navigat\w+ the)\b", "stock AI framing"),
    (r"\bnot (just|only) [^.?!]{1,40}\b(but|it's)\b", "'not just X but Y' construction"),
    (r"\b(looking forward to hearing|let me know your thoughts|feel free to|don't hesitate)\b", "template closer"),
    (r"\bworth (a |)15 minutes\b|\b15[- ]minute (call|chat)\b", "vague '15 minutes' ask (56/65 drafts used it)"),
]
PHRASE_RE = [(re.compile(p, re.I), why) for p, why in PHRASES]

MARKDOWN_RE = re.compile(r"(\*\*|__|^\s*[-*•]\s|^\s*#{1,6}\s|^\s*\d+\.\s|^>\s)", re.M)
FOOTER_RE = re.compile(r"(unsubscribe|opt[- ]out|reply stop|reply 'stop')", re.I)


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", text.lower())


def strip_footer(body: str, physical_address: str = "") -> str:
    """Drop the compliance footer: the TRAILING run of lines that are blank,
    carry an opt-out phrase, or carry the postal address. Only the end of the
    body counts. An 'opt out' line mid-body must not hide what follows it
    (Ultron P2 2026-09-28: a 400-word body passed that way)."""
    # Re-audit N-5: stacking "unsubscribe" onto every trailing line hid a 221-word
    # body. A footer line is now SHORT (<= FOOTER_MAX_WORDS) and there are at most
    # FOOTER_MAX_LINES of them; anything else is body and gets scored. The runner's
    # real footer is 2 lines, both short.
    lines = body.rstrip().splitlines()
    addr = physical_address.strip().lower()
    cut, taken = len(lines), 0
    for i in range(len(lines) - 1, -1, -1):
        low = lines[i].strip().lower()
        if not low:
            cut = i
            continue
        is_footer = (FOOTER_RE.search(low) or (addr and addr in low)) and len(words(low)) <= FOOTER_MAX_WORDS
        if is_footer and taken < FOOTER_MAX_LINES:
            cut, taken = i, taken + 1
            continue
        break
    return "\n".join(lines[:cut]).rstrip()


@lru_cache(maxsize=1)
def _slop_rules():
    """The vendored slop lexicon's ai_tell families, or None if unavailable.
    Clarity (wordiness) families are excluded, same as score.py: they are not
    authorship evidence."""
    try:
        sys.path.insert(0, str(SLOP_DIR))
        from _lib import load_lexicon, defang  # type: ignore
        from score import RuleSet  # type: ignore
        lex = load_lexicon()
        return RuleSet(lex), defang, lex
    except Exception:
        return None


def slop_hits(text: str) -> list[str]:
    loaded = _slop_rules()
    if loaded is None:
        # Fail CLOSED: a missing lexicon must deny, not silently pass everything.
        return ["slop lexicon failed to load; cannot prove the message is clean"]
    rules, defang, lex = loaded
    hits, _ = rules.scan(defang(text))
    out = []
    for fam, hl in hits.items():
        if lex["families"][fam].get("category") == "clarity":
            continue
        for h in hl[:2]:
            out.append(f"{fam}: {h[1]!r}")
    return out


def check_voice(subject: str, body: str, physical_address: str = "") -> list[str]:
    """Return every reason this message reads as machine-written. Empty = pass."""
    reasons: list[str] = []
    core = strip_footer(body, physical_address)
    text = subject + "\n" + core

    for d in DASHES:
        if d in text:
            reasons.append("dash used as a pause (em/en dash or '--'); people typing email use commas and periods")
            break
    if MARKDOWN_RE.search(core):
        reasons.append("markdown or list formatting in the body")
    for rx, why in PHRASE_RE:
        m = rx.search(text)
        if m:
            reasons.append(f"{why}: {m.group(0)!r}")
    for h in slop_hits(text):
        reasons.append(f"slop lexicon: {h}")

    n = len(words(core))
    if n > MAX_WORDS:
        reasons.append(f"body is {n} words (max {MAX_WORDS}); cold email a person writes is short")
    sw = len(words(subject))
    if sw > MAX_SUBJECT_WORDS:
        reasons.append(f"subject is {sw} words (max {MAX_SUBJECT_WORDS})")
    if ":" in subject:
        reasons.append("colon in subject (headline construction)")
    if subject.count(" ") >= 2 and subject == subject.title():
        reasons.append("Title Case Subject")
    return reasons


def _shingles(text: str) -> set[tuple]:
    w = words(text)
    return {tuple(w[i:i + SHINGLE_N]) for i in range(len(w) - SHINGLE_N + 1)}


def batch_boilerplate(bodies: list[str], physical_address: str = "",
                      history: list[str] | None = None) -> list[float]:
    """For each body, the share of its 5-grams that appear in any OTHER body in
    the batch. Greeting and sign-off lines are excluded: 'Kenneth Lionel' on
    every message is a signature, not a template."""
    def core(b: str) -> str:
        lines = strip_footer(b, physical_address).splitlines()
        lines = [l for l in lines if l.strip()]
        if lines and len(words(lines[0])) <= 3:      # "Frank," greeting
            lines = lines[1:]
        while lines and len(words(lines[-1])) <= 4:  # sign-off / name / firm
            lines = lines[:-1]
        return "\n".join(lines)

    sets = [_shingles(core(b)) for b in bodies]
    # History = bodies already authorized in earlier batches. Without it a batch
    # of ONE defeats the sameness check (Ultron P2 2026-09-28).
    past = set().union(*(_shingles(core(h)) for h in (history or []))) if history else set()
    out = []
    for i, s in enumerate(sets):
        if not s:
            out.append(0.0)
            continue
        others = past.union(*(t for j, t in enumerate(sets) if j != i))
        out.append(len(s & others) / len(s))
    return out


if __name__ == "__main__":
    import json
    import argparse
    ap = argparse.ArgumentParser(description="Score messages for AI tells.")
    ap.add_argument("outbox", help="outbox JSON ({messages:[{subject,body}]})")
    a = ap.parse_args()
    data = json.loads(Path(a.outbox).read_text(encoding="utf-8-sig"))
    msgs = data.get("messages", [])
    shares = batch_boilerplate([m.get("body", "") for m in msgs])
    bad = 0
    for m, sh in zip(msgs, shares):
        r = check_voice(m.get("subject", ""), m.get("body", ""))
        if sh > MAX_BATCH_SHARE:
            r.append(f"{sh:.0%} of this message is shared with others in the batch (max {MAX_BATCH_SHARE:.0%})")
        bad += bool(r)
        print(("FAIL " if r else "pass ") + str(m.get("to", "?")))
        for x in r:
            print("   - " + x)
    print(f"\n{len(msgs) - bad}/{len(msgs)} pass")
