#!/usr/bin/env python3
"""Score one cold-outreach message against the mass. Deterministic, offline, Class C.

    py -3 score.py --queue                      # score the live S&T outbox
    py -3 score.py draft.md --level md
    py -3 score.py --stdin --level analyst < d.txt
    py -3 score.py --queue --json
    py -3 score.py --queue --max-mass 40        # gate mode: exit 1 if any fails

THE TWO NUMBERS ARE SEPARATE ON PURPOSE (same reason bin/slop splits SLOP from
WORDINESS). MASS is "how much of this is what everyone else sends." SIGNAL is
"how much of this only works on this one person." A message can be low-mass and
still be worthless -- an original email asking an MD for a referral is original
and still dead. Merging them would let clean prose cover a fatal ask.

WHAT MASS IS BUILT FROM
  (a) mass.json -- cited cliche rules mined from the published template corpus
      every finance student reads. Weighted by how many INDEPENDENT publishers
      teach the line, so the near-universal ones count most.
  (b) boilerplate share -- the fraction of this message's 5-grams that also
      appear in the OTHER messages in the same batch. This is the honest half:
      it needs no external corpus, it is measured on Kenneth's own tape, and it
      is the number the recipient would see if he compared notes with the other
      seven people who got the same email.

WHAT THIS IS NOT
  Not a reply-rate prediction. Nothing here has been validated against a reply,
  because this lane has sent zero. See learn.py, which refuses to print a rate
  it does not have. MASS measures similarity to a corpus. That is all.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUTBOX = REPO / "areas" / "network" / "outbox" / "st-emails.json"
CONTACTS = REPO / "areas" / "network" / "contacts"

WORD = re.compile(r"[A-Za-z0-9'’-]+")

# A 5-gram is long enough that a shared one is a shared SENTENCE FRAGMENT, not a
# shared idiom. At n=3 "at Seton Hall" alone would flag; at n=7 a lightly
# reworded clause escapes. Five is where a human reading two of these side by
# side says "he sent me the same email."
SHINGLE_N = 5


def words(text):
    return WORD.findall(text.lower())


def shingles(toks, n=SHINGLE_N):
    return {tuple(toks[i:i + n]) for i in range(max(0, len(toks) - n + 1))}


def load_json(path, default=None):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError):
        return default


class Lexicon:
    """mass.json, compiled once. Every rule carries the count of independent
    publishers that teach it -- that count IS the weight, because a line six
    sources teach is a line six cohorts send."""

    def __init__(self, path):
        self.raw = load_json(path, {}) or {}
        self.rules = []
        for r in self.raw.get("rules", []):
            try:
                rx = re.compile(r["pattern"], re.I)
            except re.error as exc:  # a bad rule must never take the gate down
                print("  [lexicon] skipping %s: %s" % (r.get("id"), exc), file=sys.stderr)
                continue
            self.rules.append((r, rx))
        self.families = self.raw.get("families", {})

    def hits(self, subject, body):
        """Scope matters: a rule anchored with \\A is asking about the FIRST line
        of something specific. Matching opener rules against a concatenated
        subject+body would anchor them on the subject and silently never fire."""
        out = []
        for r, rx in self.rules:
            scope = r.get("scope", "any")
            target = subject if scope == "subject" else (
                body if scope == "body" else subject + "\n" + body)
            m = rx.search(target)
            if m:
                out.append({
                    "id": r["id"],
                    "family": r.get("family", ""),
                    "sources": int(r.get("sources", 1)),
                    "matched": m.group(0)[:60],
                    "fix": r.get("fix", ""),
                })
        return out


# ---------------------------------------------------------------- MASS

def mass_score(body, subject, lex, boiler):
    """0-100, higher = more like everyone else's email."""
    toks = words(body)
    hits = lex.hits(subject, body)

    # Weight by publisher count, saturating: the 6th cliche cannot count as much
    # as the 1st, same shape as bin/slop's log-compressed per-1k rate.
    weighted = sum(min(6, h["sources"]) for h in hits)
    cliche = 100.0 * (1.0 - math.exp(-weighted / 6.0))

    # The mass opens with itself. Measure how much of the first 40 words is the
    # sender rather than the recipient.
    opener = toks[:40]
    selfref = sum(1 for w in opener if w in {"i", "i'm", "im", "my", "me", "myself"})
    recipref = sum(1 for w in opener if w in {"you", "your", "you're", "youre"})
    denom = selfref + recipref
    self_open = (100.0 * selfref / denom) if denom else 0.0

    # Structural conformity: the canonical four-beat template.
    beats = {
        "flattery": bool(re.search(r"\b(impressive|impressed|admire|inspiring|"
                                   r"fascinating|love what|really enjoyed)\b", body, re.I)),
        "self_intro_first": bool(re.search(r"\A\s*(hi|hello|dear)?[^.\n]{0,40}[.\n]?\s*my name is",
                                           body, re.I)),
        "thanks_in_advance": bool(re.search(r"thank(s| you)[^.]{0,30}(in advance|for your time)",
                                            body, re.I)),
        "resume_attached": bool(re.search(r"\b(attached|attaching)\b[^.]{0,30}"
                                          r"\b(resume|résumé|cv)\b", body, re.I)),
    }
    conformity = 100.0 * sum(1 for v in beats.values() if v) / len(beats)

    score = (0.40 * cliche + 0.35 * (100.0 * boiler) +
             0.15 * conformity + 0.10 * self_open)
    return {
        "score": round(min(100.0, score), 1),
        "cliche_rate": round(cliche, 1),
        "cliche_hits": hits,
        "boilerplate_share": round(100.0 * boiler, 1),
        "structural_conformity": round(conformity, 1),
        "beats": beats,
        "self_opening": round(self_open, 1),
        "words": len(toks),
    }


# ---------------------------------------------------------------- SIGNAL

# (id, regex, cost_minutes, kind) -- cost is what it costs THE RECIPIENT.
ASK_PATTERNS = [
    ("one_question", r"\b(one question|a single question|one line back|"
                     r"reply with|two words|answer in one line|one line is plenty|"
                     r"answer is still one line|same question stands|"
                     r"worth two lines)\b", 1, "reply"),
    ("opinion", r"\b(am i wrong|is that right|does that hold|true in practice|"
                r"your read on|how you'?d frame|where that breaks|"
                r"whether that'?s true)\b", 3, "reply"),
    ("pointer", r"\b(point me to|better placed|someone on the (desk|team)|"
                r"who (should|would) i)\b", 2, "reply"),
    # An invitation is the only ask that is also a GIVE. Costed low on purpose:
    # it does take their calendar, but it arrives as status rather than as a
    # favour, which is the whole reason the MD lane is institutional.
    ("invitation", r"\b(would you (be willing to )?(speak|present|join)|"
                   r"speak to (the|our) (fund|club|society)|invite you to|"
                   r"sit on (a|our) panel|judge (our|the) )\b", 5, "invitation"),
    ("call_short", r"\b(15|fifteen|10|ten|20|twenty)\s*[-\s]?\s*(min|minute)", 15, "call"),
    ("call_vague", r"\b(quick (call|chat)|hop on a call|grab (a )?coffee|"
                   r"coffee chat|informational (interview|chat)|pick your brain)\b",
     30, "call"),
    ("referral", r"\b(refer(ral|ring)?\b|put in a good word|pass (along|on) my "
                 r"(resume|résumé)|recommend me|internal referral)\b", 60, "referral"),
    ("resume_read", r"\b(look (over|at) my (resume|résumé)|review my (resume|résumé)|"
                    r"feedback on my (resume|résumé)|résumé read|resume read)\b",
     20, "resume"),
    ("job", r"\b(any (openings|roles|opportunities)|are you hiring|"
            r"consider(ed)? me for)\b", 60, "job"),
]

# A negation window: "not asking for a referral" must not score as a referral ask.
# The window stops at the nearest clause boundary. Without that stop, the real
# sentence "Not asking for a referral -- 15 minutes on X" had its negation reach
# across the em dash and cancel the 15-minute ask, so the message scored as
# having no ask at all. A negation belongs to its own clause.
NEGATED = re.compile(r"\b(not|never|n'?t|rather than|instead of|no)\b[^.\n]{0,30}$", re.I)
CLAUSE_BREAK = re.compile(r"[.;:\n—–]|\s-\s")


def _clause_before(body, start):
    chunk = body[max(0, start - 60):start]
    parts = CLAUSE_BREAK.split(chunk)
    return parts[-1] if parts else chunk

# Asks that fail the message outright, whatever else it scores. These are not
# style opinions -- see levels.json -> compliance. Moving a markets professional
# off their firm's archived channel is the fact pattern behind 100+ firms and
# $2bn+ of SEC off-channel penalties, and asking for it puts the recipient's job
# above your introduction.
FATAL_PATTERNS = [
    ("channel_migration",
     r"\b(cell( |-)?(number|phone)|(your|a) (mobile|cell)|text me|shoot me a text|"
     r"whats ?app|signal|telegram|personal (e-?mail|address)|gmail\.com)\b",
     "asks the recipient to move off their firm's archived channel -- the exact "
     "off-channel fact pattern behind $2bn+ in SEC penalties. Corporate email is "
     "the SAFE channel for them; never offer an alternative to it."),
    ("linkedin_primary",
     r"\b(connect (with me )?on linkedin|accept my (connection|invite)|"
     r"message me on linkedin)\b",
     "routes the conversation to the channel banks restrict hardest (WORM-archived "
     "via Smarsh / Global Relay / Theta Lake). Use LinkedIn to IDENTIFY, corporate "
     "email to REACH -- and never read LinkedIn silence as a signal."),
]


def detect_fatal(body, subject=""):
    out = []
    for fid, pat, why in FATAL_PATTERNS:
        m = re.search(pat, subject + "\n" + body, re.I)
        if m:
            out.append({"id": fid, "matched": m.group(0)[:40], "why": why})
    return out


def detect_asks(body):
    out = []
    for aid, pat, cost, kind in ASK_PATTERNS:
        for m in re.finditer(pat, body, re.I):
            if NEGATED.search(_clause_before(body, m.start())):
                continue
            out.append({"id": aid, "kind": kind, "cost_min": cost,
                        "matched": m.group(0)[:40]})
            break

    # The generalization the phrase list cannot cover: a question mark aimed at
    # the recipient IS an ask, and it is the cheapest one there is. The mass asks
    # for minutes; the alternative asks a question -- so a detector that only
    # knows the mass's phrasings scores every differentiated draft as "no ask".
    if not any(a["kind"] == "reply" for a in out):
        for m in re.finditer(r"[^.!?\n]{8,200}\?", body):
            q = m.group(0)
            if re.search(r"\b(you|your|which|where|how|what|does|is it|would)\b", q, re.I):
                out.append({"id": "direct_question", "kind": "reply", "cost_min": 2,
                            "matched": q.strip()[:40]})
                break
    return out


def _anchor_in(anchor, body):
    """Word-boundary match, and nothing shorter than five characters.

    A plain substring test scored the role "ED" as a retrieved anchor because
    "ed" appears inside "priced" -- so a message with no recipient-specific fact
    in it passed the anchor gate on a two-letter title. Short titles (ED, MD, VP)
    are never anchors anyway: they identify a rank, not a person.
    """
    a = (anchor or "").strip()
    if len(a) < 5:
        return False
    return re.search(r"(?<![A-Za-z0-9])%s(?![A-Za-z0-9])" % re.escape(a),
                     body, re.I) is not None


def signal_score(body, subject, level, levels, anchors, boiler):
    toks = words(body)
    # Resolve a tier alias first: `ed` and `director` are the seat levels.json
    # labels "VP / ED", and an unmapped tier fell through to the hard-coded band
    # and an empty allowed_asks -- scored wrong, and silent about it.
    raw_level = level
    # An EMPTY tier is not the same as a missing declaration. The CRM writes
    # `tier: ""` deliberately for titles the sell-side ladder has no bucket for
    # (Portfolio Manager, Quantitative Researcher, Economist) -- 11 of them in
    # the s-and-t lane. Falling through to a hard-coded band scored those
    # against a rule that appears nowhere in levels.json.
    level = (level or "").strip() or "unknown"
    level = levels.get("aliases", {}).get(level.lower(), level)
    lv = levels.get("levels", {}).get(level, {})
    asks = detect_asks(body)
    kinds = {a["kind"] for a in asks}

    forbidden = set(lv.get("forbidden_asks", []))
    allowed = set(lv.get("allowed_asks", []))
    bad = sorted(kinds & forbidden)
    ok = sorted(kinds & allowed)
    if not kinds and lv.get("allow_no_ask"):
        fit = 100.0
        fit_note = "no ask, which is correct for this stage -- a release is not a request"
    elif not kinds:
        fit = 0.0
        fit_note = "no ask detected -- the recipient does not know what to do"
    elif bad:
        fit = 0.0
        fit_note = "asks %s of a %s: %s" % ("/".join(bad), level, lv.get("forbidden_why", ""))
    elif ok:
        fit = 100.0
        fit_note = "ask (%s) is inside what a %s can actually do" % ("/".join(ok), level)
    else:
        fit = 50.0
        fit_note = "ask (%s) is neither cleared nor forbidden for %s" % (
            "/".join(sorted(kinds)), level)

    cost = min((a["cost_min"] for a in asks), default=None)
    cost_pts = 0.0 if cost is None else max(0.0, 100.0 - 4.0 * cost)

    # An anchor is a fact about THIS recipient that Kenneth retrieved. No anchor
    # means the email would still parse with another name at the top -- which is
    # the whole definition of mass mail.
    anchor_hits = [a for a in anchors if _anchor_in(a, body)]
    anchor_pts = 100.0 if anchor_hits else 0.0
    # Whether we were in a position to judge at all. With no candidate facts
    # on file (an ad-hoc --stdin draft), a miss means "unknown", not
    # "generic" -- and a hard fail on unknown would make the gate lie.
    anchor_judgeable = bool(anchors)

    falsifiable = bool(re.search(r"\b\d{2,}\s?(%|bp|bps|x|k|m|bn)?\b|\$\d", body))
    reciprocity = bool(re.search(r"\b(i (built|ran|wrote|shipped|backtested|modell?ed|"
                                 r"pitched|covered)|happy to send|i can send|invite|"
                                 r"speak (to|at)|our (fund|club|team) (is|would|runs))\b",
                                 body, re.I))
    exit_ramp = bool(re.search(r"\b(no (worries|problem) if|if (that'?s |this )?(not|isn'?t)|"
                               r"better placed|rather point me|totally fine|no reply needed|"
                               r"that works too)\b", body, re.I))

    band = lv.get("word_band", [70, 130])
    in_band = band[0] <= len(toks) <= band[1]

    fatal = detect_fatal(body, subject)

    # Some seats need specific content present or the message cannot be acted on.
    # A recruiter who is not told WHICH program and WHICH class year has nothing
    # to look up, and answers nobody.
    missing = []
    req = lv.get("requires", {})
    if req:
        checks = {
            "program_named": bool(re.search(r"\b(program|insight|academy|series|"
                                            r"summer analyst|sophomore \w+)\b", body, re.I)),
            "class_year": bool(re.search(r"\b(class of )?20[23]\d\b|\b'2\d\b", body)),
            "date": bool(re.search(r"\b(deadline|closes?|opens?|cycle|"
                                   r"jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\w*\b",
                                   body, re.I)),
        }
        missing = [req[k] for k, ok in checks.items() if k in req and not ok]

    score = (0.30 * fit + 0.25 * anchor_pts + 0.15 * cost_pts +
             0.10 * (100.0 if falsifiable else 0.0) +
             0.10 * (100.0 if reciprocity else 0.0) +
             0.05 * (100.0 if exit_ramp else 0.0) +
             0.05 * (100.0 if in_band else 0.0))
    return {
        "score": round(score, 1),
        "level_fit": round(fit, 1),
        "level_fit_note": fit_note,
        "asks": asks,
        "ask_cost_min": cost,
        "anchor": bool(anchor_hits),
        "anchor_judgeable": anchor_judgeable,
        "anchor_hits": anchor_hits[:4],
        "falsifiable_detail": falsifiable,
        "reciprocity": reciprocity,
        "exit_ramp": exit_ramp,
        "level": level,
        "level_raw": raw_level,
        "word_band": band,
        "in_band": in_band,
        "fatal": fatal,
        "missing_requires": missing,
    }


# ---------------------------------------------------------------- verdict

def verdict(mass, sig, thresholds):
    fixes = []
    max_mass = thresholds.get("max_mass", 40)
    min_signal = thresholds.get("min_signal", 60)

    for f in sig.get("fatal", []):
        fixes.append("FATAL (%s): \"%s\" -- %s" % (f["id"], f["matched"], f["why"]))
    for m in sig.get("missing_requires", []):
        fixes.append("MISSING: this seat cannot act without %s." % m)
    if sig["level_fit"] == 0.0:
        fixes.append("ASK: " + sig["level_fit_note"])
    if not sig["anchor"]:
        fixes.append("ANCHOR%s: nothing here is true only of this person. Add one "
                     "retrieved, checkable fact about their desk, product or "
                     "published work -- or do not send it."
                     % (" (hard fail)" if sig.get("anchor_judgeable")
                        else " (cannot judge: no facts on file for this recipient)"))
    if mass["boilerplate_share"] >= 25:
        fixes.append("BOILERPLATE: %.0f%% of this message is shared verbatim with the "
                     "rest of the batch. Rewrite the shared credential sentence per "
                     "person, or cut it." % mass["boilerplate_share"])
    for h in mass["cliche_hits"]:
        if h["sources"] >= 3:
            fixes.append("CLICHE (%d publishers teach it): \"%s\" -- %s"
                         % (h["sources"], h["matched"], h["fix"]))
    if sig["ask_cost_min"] is not None and sig["ask_cost_min"] >= 15:
        fixes.append("COST: the ask costs %d min of a stranger's time. A question "
                     "answerable in one reply costs ~1 min and is a different "
                     "transaction." % sig["ask_cost_min"])
    if mass["words"] > sig["word_band"][1]:
        fixes.append("LENGTH (hard fail): %d words, cap %d. Reply rate falls "
                     "monotonically with length in the one measured dataset there is "
                     "(n=6337) -- cut %d words."
                     % (mass["words"], sig["word_band"][1],
                        mass["words"] - sig["word_band"][1]))
    elif mass["words"] < sig["word_band"][0]:
        fixes.append("LENGTH: %d words, below the %d-word floor for this level -- "
                     "short is fine, but check the ask is actually in there."
                     % (mass["words"], sig["word_band"][0]))

    over_length = mass["words"] > sig["word_band"][1]
    # A message with no anchor IS mass mail by definition -- it would still
    # parse with another name at the top. Leaving it as 25% of a weighted
    # SIGNAL let a strong claim buy it back, which is the exact trade this
    # layer exists to refuse.
    no_anchor = sig.get("anchor_judgeable") and not sig.get("anchor")
    hard = (sig.get("fatal") or sig.get("missing_requires") or no_anchor
            or mass["boilerplate_share"] >= thresholds.get("max_boilerplate", 25)
            or (over_length and thresholds.get("hard_fail_over_length", True)))
    if hard:
        return "REWRITE", fixes
    if mass["score"] <= max_mass and sig["score"] >= min_signal and sig["level_fit"] > 0:
        return "SEND", fixes
    return "REWRITE", fixes


# ---------------------------------------------------------------- batch

_SMALL_FIRM = None


def _small_firm_ids():
    """Contact slugs at a firm in the Summer 2027 small-firm universe (500 or fewer employees).

    Membership: the contact's campaign names small-firm-2027, or its firm matches a firm in
    os/career/small-firm-2027/research/firms-ranked.json (hunter's universe, which already dropped
    every firm known to be over 500). Cached per process. Deterministic, no network.
    """
    global _SMALL_FIRM
    if _SMALL_FIRM is not None:
        return _SMALL_FIRM
    _SMALL_FIRM = set()
    p = REPO / "os" / "career" / "small-firm-2027" / "research" / "firms-ranked.json"
    keys = []
    for f in (load_json(p, []) or []):
        k = f.get("firm") or ""
        for stop in (" Capital", " Management", " Technologies", " Trading", " Securities", " Partners",
                     " Group", " Investment", " LP", " LLC", " Inc", " &", " (", ","):
            i = k.find(stop)
            if i >= 3:
                k = k[:i]
        k = re.sub(r"[^a-z0-9 ]", "", k.lower()).strip()
        if len(k) >= 3:
            keys.append(k)
    for path in CONTACTS.glob("*.md"):
        fm = contact_fm(path.stem)
        if "small-firm-2027" in (fm.get("campaign") or "").lower():
            _SMALL_FIRM.add(path.stem)
            continue
        # The file's own sourced size: size_tier A (<200) / B (200-500), or a numeric firm_size <= 500.
        size = re.match(r"\s*(\d[\d,]*)", str(fm.get("firm_size") or ""))
        if (str(fm.get("size_tier") or "").strip().upper() in ("A", "B")
                or (size and int(size.group(1).replace(",", "")) <= 500)):
            _SMALL_FIRM.add(path.stem)
            continue
        firm = re.sub(r"[^a-z0-9 ]", "", (fm.get("firm") or "").lower()).strip()
        if firm and any(re.search(r"(^| )%s( |$)" % re.escape(k), firm) for k in keys):
            _SMALL_FIRM.add(path.stem)
    return _SMALL_FIRM


def resolve_level(cid, level, levels):
    """Seat level for scoring. An MD at a firm of 500 or fewer scores as md_small_firm
    (ratified by Kenneth 2026-10-15: there the founder or desk head can create the seat,
    so a 10-minute call ask is legitimate). Bank MDs keep the md rule."""
    raw = (level or "").strip() or "unknown"
    lv = levels.get("aliases", {}).get(raw.lower(), raw)
    if lv == "md" and "md_small_firm" in levels.get("levels", {}) and cid in _small_firm_ids():
        return "md_small_firm"
    return level


def score_batch(items, lex, levels, thresholds):
    """items: [{id, subject, body, level, anchors}]. Boilerplate share is computed
    ACROSS the batch, so a message is scored against its own cohort -- which is
    exactly the comparison its recipients could make."""
    items = [dict(it, level=resolve_level(it.get("id"), it.get("level", "unknown"), levels)) for it in items]
    shs = [shingles(words(it["body"])) for it in items]
    out = []
    for i, it in enumerate(items):
        others = set()
        for j, s in enumerate(shs):
            if j != i:
                others |= s
        boiler = (len(shs[i] & others) / len(shs[i])) if shs[i] else 0.0
        m = mass_score(it["body"], it.get("subject", ""), lex, boiler)
        s = signal_score(it["body"], it.get("subject", ""), it.get("level", "unknown"),
                         levels, it.get("anchors", []), boiler)
        v, fixes = verdict(m, s, thresholds)
        # The RESOLVED level, not the raw tier string: a row that says "director"
        # while being scored as vp would group wrong in learn.py's rate tables.
        out.append({"id": it.get("id", "item%d" % i),
                    "level": s.get("level") or it.get("level", "unknown"),
                    "level_raw": it.get("level", "unknown"),
                    "mass": m, "signal": s, "verdict": v, "fixes": fixes})
    return out


# ---------------------------------------------------------------- inputs

FM = re.compile(r"\A﻿?---\n(.*?)\n---", re.S)


def contact_fm(slug):
    p = CONTACTS / ("%s.md" % slug)
    if not p.exists():
        return {}
    raw = p.read_text(encoding="utf-8-sig", errors="replace")
    m = FM.match(raw)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, _, v = line.partition(":")
                fm[k.strip()] = v.strip().strip('"')
    fm["_body"] = raw[m.end():] if m else raw
    return fm


STOP = {"the", "and", "for", "that", "with", "from", "this", "what", "your", "you",
        "are", "was", "how", "who", "his", "her", "not", "but", "has", "have",
        "kenneth", "sheet", "verbatim", "build", "relationship"}


# A candidate that appears in more than this share of the CRM is a word about
# the INDUSTRY, not about the person. In a sales-and-trading contact book
# "Sales", "Trading", "Director" and "Management" are everywhere; "Securitized"
# is not.
GENERIC_DF = 0.08
_DF_CACHE = {}


def _raw_candidates(fm):
    """Every token a contact file offers as a possible anchor, before filtering."""
    cand = []
    for key in ("group", "firm", "role"):
        v = (fm.get(key) or "").strip()
        if v:
            cand.append(v)
            cand += [w for w in re.split(r"[^A-Za-z0-9&]+", v) if len(w) > 4]
    body = fm.get("_body", "")
    m = re.search(r"(?ms)^##\s+(?:Why them|Talking point)[^\n]*\n(.*?)(?=^##\s|\Z)", body)
    if m:
        cand += [w for w in WORD.findall(m.group(1))
                 if len(w) > 4 and w.lower() not in STOP]
    return cand


def _crm_df(lane=None):
    """Document frequency of every candidate token, WITHIN A LANE.

    Same idea as boilerplate share and measured the same way: on Kenneth's own
    tape, with no external corpus and no word list to maintain. A hand-written
    stop list would need updating every time the lane moves into a new product
    area; a frequency computed over the CRM moves with it.

    Scoped to the lane on purpose. Computed over the whole 254-contact book,
    "Sales" and "Trading" came out at 5-6% -- rare, because half the book is
    Auctus prospects and personal contacts who never use the words. Inside the
    s-and-t lane they are the water everyone swims in. A word is generic
    RELATIVE TO THE COHORT you are writing to, and scoring it against the wrong
    denominator is how "I'm interested in Sales & Trading" passes as an anchor.
    """
    key = lane or "__all__"
    if key in _DF_CACHE:
        return _DF_CACHE[key]
    files = sorted(CONTACTS.glob("*.md")) if CONTACTS.exists() else []
    counts, n = {}, 0
    for f in files:
        try:
            fm = contact_fm(f.stem)
        except OSError:
            continue
        if lane and (fm.get("network") or "") != lane:
            continue
        n += 1
        for tok in {c.lower() for c in _raw_candidates(fm)}:
            counts[tok] = counts.get(tok, 0) + 1
    n = max(1, n)
    df = {k: v / n for k, v in counts.items()}
    df["__n__"] = n
    _DF_CACHE[key] = df
    return df


def anchors_for(slug, fm=None, distinctive_only=True):
    """Candidate recipient-specific tokens: the desk/group, and the content words
    of Kenneth's own 'Why them' / talking-point notes. Those are facts he
    RETRIEVED; a message that reuses none of them retrieved nothing.

    Filtered by distinctiveness. Matching the bare word "Sales" in a sales and
    trading contact book proved nothing -- it let a draft satisfy the anchor test
    while naming only the industry. A token common across the CRM is dropped. A
    multi-word phrase (the full desk name) is always kept, because the phrase is
    specific even when each of its words is not.
    """
    fm = fm if fm is not None else contact_fm(slug)
    cand = _raw_candidates(fm)
    df = _crm_df(fm.get("network")) if distinctive_only else {}
    seen, out = set(), []
    for c in cand:
        k = c.lower()
        if k in seen:
            continue
        seen.add(k)
        if distinctive_only and " " not in c and df.get(k, 0.0) > GENERIC_DF:
            continue
        out.append(c)
    return out


def from_queue():
    d = load_json(OUTBOX, {}) or {}
    items = []
    for e in d.get("emails", []):
        fm = contact_fm(e["id"])
        items.append({"id": e["id"], "subject": e.get("subject", ""),
                      "body": e.get("body", ""),
                      "level": e.get("tier") or fm.get("tier") or "unknown",
                      "anchors": anchors_for(e["id"], fm)})
    return items


# ---------------------------------------------------------------- report

def render(rows, thresholds):
    print("OUTREACH SCORE - %d message(s)   gate: MASS <= %s, SIGNAL >= %s\n"
          % (len(rows), thresholds["max_mass"], thresholds["min_signal"]))
    print("  %-24s%-10s%6s%8s%8s%7s  verdict"
          % ("id", "level", "MASS", "boiler", "SIGNAL", "ask"))
    print("  " + "-" * 74)
    for r in rows:
        cost = r["signal"]["ask_cost_min"]
        print("  %-24s%-10s%6.0f%7.0f%%%8.0f%7s  %s"
              % (r["id"], r["level"], r["mass"]["score"],
                 r["mass"]["boilerplate_share"], r["signal"]["score"],
                 ("%dm" % cost) if cost is not None else "-", r["verdict"]))
    bad = [r for r in rows if r["verdict"] != "SEND"]
    if bad:
        print("\n  %d of %d would not clear the gate.\n" % (len(bad), len(rows)))
        for r in bad:
            print("  --- %s (%s)" % (r["id"], r["level"]))
            for f in r["fixes"]:
                print("      * %s" % f)
            print()
    if rows:
        mean_b = sum(r["mass"]["boilerplate_share"] for r in rows) / len(rows)
        print("  BATCH: mean boilerplate share %.0f%% - the share of each message that"
              % mean_b)
        print("         the other %d recipients also received." % (len(rows) - 1))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--queue", action="store_true",
                    help="score areas/network/outbox/st-emails.json")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--level", default="unknown")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-mass", type=float)
    ap.add_argument("--min-signal", type=float)
    a = ap.parse_args()

    lex = Lexicon(HERE / "mass.json")
    levels = load_json(HERE / "levels.json", {}) or {}
    th = dict(levels.get("thresholds", {"max_mass": 40, "min_signal": 60}))
    if a.max_mass is not None:
        th["max_mass"] = a.max_mass
    if a.min_signal is not None:
        th["min_signal"] = a.min_signal

    if a.queue:
        items = from_queue()
    elif a.stdin:
        items = [{"id": "stdin", "subject": "", "body": sys.stdin.read(),
                  "level": a.level, "anchors": []}]
    elif a.files:
        items = []
        for f in a.files:
            p = Path(f)
            txt = p.read_text(encoding="utf-8-sig", errors="replace")
            items.append({"id": p.stem, "subject": "", "body": txt,
                          "level": a.level, "anchors": anchors_for(p.stem)})
    else:
        ap.error("nothing to score: pass files, --queue or --stdin")

    if not items:
        print("Nothing to score. The queue is empty.")
        return 0

    rows = score_batch(items, lex, levels, th)
    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
    else:
        render(rows, th)
    return 1 if any(r["verdict"] != "SEND" for r in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
