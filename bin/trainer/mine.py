#!/usr/bin/env python3
"""Mine real call outcomes out of the pipeline's prose. Class C -- no LLM, no key.

WHY THIS EXISTS
---------------
`/dial` writes a structured `call` event with a disposition every time Kenneth
dispositions a call in the console. The lambo activity log holds 1,198 rows and
exactly ONE of them is a `call` event.

That does not mean he hasn't been calling. It means he has been calling and
typing the result into the deal's note field by hand -- "Spoke to Chris gk;
Lenin was in a meeting left voicemail", "Not interested, one man army", "not
interested I'm assuming since he hung up on me". Roughly 125 notes carry dial
language. The outcomes exist; they are just stored as prose, which is invisible
to `bin/dial/learn.py` and to every KPI that counts dispositions.

This is the exact shape of the failures this repo keeps finding: the ground-truth
store that sat at 0 bytes, the lead_signals table that sat at 0 rows, the
cross-layer join that never fired. In every one of them a downstream consumer
read a declared input that was never populated, returned a clean green zero, and
nobody looked for three months. A trainer that learns from "0 real calls" would
confidently teach that nothing works.

So before building anything that learns, recover the tape.

WHAT IT PRODUCES
----------------
  ground-truth/calls.jsonl   one row per recovered call outcome, using the SAME
                             disposition vocabulary as lib/dialer.ts, plus the
                             gatekeeper axis the disposition list doesn't carry.
  library/objections.json    the objection library, mined -- real refusals in
                             real prospects' words, with counts and scrubbed
                             examples, not a curriculum's invented list.

EVERY ROW IS LABELED WITH HOW IT WAS OBTAINED. `method: "mined-prose"` is a
regex reading a human's shorthand; `method: "logged"` is a dispositioned call
from the console. They are not the same evidence and are never averaged without
their labels. Mined rows carry `confidence: high|medium` from how unambiguous
the match was, and the learning layer discounts medium.

USAGE
  python bin/trainer/mine.py                # report what it found, write nothing
  python bin/trainer/mine.py --write        # write calls.jsonl + objections.json
  python bin/trainer/mine.py --show 20      # show sample classifications
"""
import argparse
import csv
import io
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import (DISPOSITIONS, GT_CALLS, LAMBO_LOG, OBJECTIONS,  # noqa: E402
                  TODAY, load_deals, read_jsonl, scrub, scrub_strict,
                  write_json_atomic,
                  write_jsonl_atomic)

# =============================================================================
# DISPOSITION PATTERNS
# =============================================================================
# Ordered MOST SPECIFIC FIRST and evaluated in order -- the first hit wins. This
# ordering is load-bearing: "Spoke to Chris gk; Lenin was in a meeting left
# voicemail" contains both a gatekeeper and a voicemail, and the honest label is
# gatekeeper, because that is the wall the call actually hit. Reordering these
# silently changes every downstream rate.
DISPOSITION_PATTERNS = [
    ("dnc", re.compile(r"\bdo not call\b|\btake (?:me|us) off\b|\bremove me\b", re.I), "high"),
    ("meeting", re.compile(
        r"\b(?:meeting|appointment|demo|discovery call)\s+(?:is\s+)?(?:booked|set|scheduled|confirmed)\b"
        r"|\bbooked (?:a|the) (?:meeting|call|demo)\b|\bscheduled (?:a|the) (?:call|meeting|demo)\b", re.I), "high"),
    ("bad-number", re.compile(r"\bbad number\b|\bdisconnected\b|\bwrong number\b|\bnot in service\b", re.I), "high"),
    # The gatekeeper tell in Kenneth's shorthand is a bare " gk" token.
    ("gatekeeper", re.compile(
        r"\bgk\b|\bgatekeeper\b|\bpassing (?:the )?(?:message|info)\b|\bgave (?:the )?info to\b"
        r"|\breceptionist\b|\bfront desk\b|\bassistant\b(?=.*\bspoke\b)", re.I), "high"),
    ("not-interested", re.compile(
        r"\bnot interested\b|\bhung up\b|\bno thanks\b|\bnot at (?:the|this) moment\b"
        r"|\bnot looking\b|\bwe're (?:all )?set\b", re.I), "high"),
    ("callback", re.compile(
        r"\bcall (?:him|her|them|back|me)\b|\bwill call (?:me|you) back\b|\btry (?:again |back )?"
        r"(?:mon|tue|wed|thu|fri|next|tomorrow|tmr)\w*\b|\bin the office\b|\bcall tmr\b", re.I), "medium"),
    ("voicemail", re.compile(r"\b(?:left|leaving) (?:a )?(?:vm|voicemail|message)\b|\bvoicemail\b|\bwent to vm\b", re.I), "high"),
    ("no-answer", re.compile(r"\bno answer\b|\bdidn'?t pick up\b|\bno pickup\b|\brang out\b", re.I), "high"),
    # Weakest: a conversation with a named human and no other signal.
    ("conversation", re.compile(r"\bspoke (?:to|with)\b|\btalked to\b|\bconnected with\b|\bhad a (?:good )?(?:call|chat)\b", re.I), "medium"),
]

# The dial-language gate. A note must show evidence of an ACTUAL DIAL before it
# can be classified at all -- without this, BMW's research prose ("no AI team",
# "not a fit for the wedge") reads as a prospect refusal and fabricates a
# rejection rate out of the researcher's own notes. This gate is the difference
# between mining the tape and hallucinating one.
DIAL_EVIDENCE = re.compile(
    r"\bdial(?:ed|ing)?\b|\bcall(?:ed|ing|back)?\b|\bspoke\b|\btalked\b|\bvoicemail\b|\bvm\b"
    r"|\bgk\b|\bgatekeeper\b|\bhung up\b|\bno answer\b|\bpicked up\b|\breached\b", re.I)

# =============================================================================
# THE GATEKEEPER AXIS
# =============================================================================
# `lib/dialer.ts` collapses every gatekeeper contact into one disposition, which
# is right for the dialer (one keystroke) and useless for a trainer. Reaching a
# gatekeeper and being handed the decision-maker is a win; reaching one and being
# told to email is a polite loss. Same disposition, opposite lessons. This axis
# is what makes the gatekeeper drillable.
GK_OUTCOMES = [
    ("deflect-email", re.compile(r"\bemail (?:them|him|her|it|us)\b|\bsend (?:an? )?(?:email|info|something)\b"
                                 r"|\bgave (?:me )?(?:the |an )?email\b|\b[\w.+-]+@[\w-]+\.\w+", re.I)),
    ("callback-promised", re.compile(r"\bwill call (?:me|you) back\b|\bcall (?:him|her) (?:tmr|tomorrow|back)\b"
                                     r"|\bin the office\b|\btry (?:mon|tue|wed|thu|fri)\w*\b", re.I)),
    ("message-taken", re.compile(r"\bpassing (?:the )?(?:message|info)\b|\bgave (?:the )?info to\b"
                                 r"|\bpass(?:ed|ing)? (?:it |the message )?along\b|\btook (?:a|my) message\b", re.I)),
    ("blocked", re.compile(r"\bnot interested\b|\bhung up\b|\bnot taking\b|\bdoesn'?t take\b", re.I)),
]

# =============================================================================
# THE OBJECTION LIBRARY
# =============================================================================
# Each class is what a prospect ACTUALLY said in this pipeline, generalized only
# far enough to be drillable. The `rebuttal_known` flag is deliberately False
# everywhere at birth: the library records what was heard, not what worked --
# what worked is an empirical question the learning layer answers from outcomes,
# and pre-filling it with a curriculum's answer would launder a guess into a
# measurement.
OBJECTION_PATTERNS = [
    ("send-me-an-email", re.compile(r"\bemail (?:them|him|her|it|us)\b|\bsend (?:an? )?(?:email|info)\b"
                                    r"|\bgave (?:me )?(?:the |an )?email\b", re.I),
     "The gatekeeper (or the DM) converts a live call into an inbox item."),
    ("not-interested-flat", re.compile(r"\bnot interested\b(?!.*\bat the moment\b)|\bno thanks\b|\bhung up\b", re.I),
     "A flat refusal with no reason attached, often inside the first ten seconds."),
    ("not-right-now", re.compile(r"\bnot at (?:the|this) moment\b|\bnot right now\b|\bmaybe later\b|\bbad time\b", re.I),
     "A timing deferral -- the softest no and the easiest one to accept too early."),
    ("in-a-meeting", re.compile(r"\bin a meeting\b|\bon a call\b|\bwith a client\b|\bshowing (?:a )?propert", re.I),
     "The decision-maker is physically unavailable; the call becomes a scheduling problem."),
    ("unpredictable-dm", re.compile(r"\brandomly\b|\bunpredictab|\bcomes and goes\b|\bhard to (?:catch|reach)\b"
                                    r"|\bin the office\b.*\b(?:randomly|sometimes)\b", re.I),
     "The DM has no fixed desk time -- a broker or owner who is rarely at a phone."),
    ("too-small", re.compile(r"\bone man army\b|\bjust me\b|\btoo small\b|\bsolo\b|\bone-person\b|\bsmall shop\b", re.I),
     "The prospect self-disqualifies on size before hearing the offer."),
    ("already-have", re.compile(r"\balready (?:have|use|using|working with)\b|\bwe have (?:a|someone|somebody)\b"
                                r"|\bgot (?:someone|a guy)\b", re.I),
     "An incumbent -- internal or a vendor -- is already named as the answer."),
    ("no-budget", re.compile(r"\bno budget\b|\bcan'?t afford\b|\btoo expensive\b|\bcost\b.*\btoo\b|\bprice\b.*\bhigh\b", re.I),
     "A price or budget refusal."),
    ("what-is-this-about", re.compile(r"\bwhat(?:'s| is) this (?:regarding|about)\b|\bwho'?s calling\b"
                                      r"|\bis (?:he|she|they) expecting\b", re.I),
     "The gatekeeper's screening question -- the single most common live moment on this tape."),
]

SEGMENTS = [
    ("mortgage", re.compile(r"\bmortgage\b|\blending\b|\bloan\b|\bfunding\b|\bLO\b", re.I)),
    ("title", re.compile(r"\btitle\b|\bsettlement\b|\bescrow\b", re.I)),
    ("property-mgmt", re.compile(r"\bproperty manage|\bpropert(?:y|ies) mgmt\b|\bmanagement\b", re.I)),
    ("ib-pe-vc", re.compile(r"\bcapital\b|\bpartners\b|\bventure\b|\bequity\b|\badvisors\b|\bholdings\b", re.I)),
    ("re-brokerage", re.compile(r"\brealt|\bbroker|\breal estate\b|\bhomes\b|\bproperties\b", re.I)),
]


def classify_segment(company: str, note: str) -> str:
    hay = f"{company} {note[:300]}"
    for name, pat in SEGMENTS:
        if pat.search(hay):
            return name
    return "other"


# The note is a pipe-separated stack written by two different authors:
#
#   <BMW research prose> · Signal: ... · src: ... · BMW fit 4 / signal 3 / reach 5
#     · Somerville, NJ · Spoke to Chris gk; Lenin was in a meeting left voicemail
#
# Everything up to the city is the RESEARCHER's writing; the trailing segment is
# KENNETH's, typed after he hung up. Classifying the whole string conflates the
# two and turns a researcher's judgement ("no AI team, not interested in the
# wedge") into a prospect's refusal. Splitting on the separator is not a nicety
# -- it is what keeps the mined rate a measurement instead of an artifact.
#
# The separator renders as U+FFFD here because an earlier pass wrote the file
# through cp1252 and mangled the original interpunct/arrow. Both are matched.
_SEP = re.compile(r"(?:�|·|\|)+\s*")

_METADATA = re.compile(
    r"^(?:src\s*:|signal\s*:|bmw fit\b|fit \d|https?://|www\.)"          # research fields
    r"|^[A-Z][\w .'&/-]{1,28},\s*[A-Z]{2}\.?$"                            # "Somerville, NJ"
    r"|^\(?\d{4}(?:-\d{2}){0,2}\)?$",                                     # a bare date
    re.I)


def operator_note(note: str) -> str:
    """The segment Kenneth typed after the call, or "" when he typed none.

    Walks the separated segments from the END backwards, collecting them until
    it hits a research/metadata field. Walking backwards (rather than taking the
    single last segment) recovers the rows where two calls were appended on
    different days -- "Dialed, left voicemail" then "9/18: Call back tomorrow".
    """
    parts = [p.strip() for p in _SEP.split(note) if p.strip()]
    if len(parts) < 2:
        return ""
    tail = []
    for p in reversed(parts):
        if _METADATA.match(p):
            break
        tail.append(p)
    # A single trailing segment that IS the whole note means nothing was split
    # off -- there is no operator note, only research.
    if not tail or len(tail) == len(parts):
        return ""
    return " | ".join(reversed(tail))


def classify(note_tail: str):
    """Return (disposition, confidence) or (None, None) when nothing dialed."""
    if not DIAL_EVIDENCE.search(note_tail):
        return None, None
    for disp, pat, conf in DISPOSITION_PATTERNS:
        if pat.search(note_tail):
            return disp, conf
    return None, None


def gk_outcome(note_tail: str):
    for name, pat in GK_OUTCOMES:
        if pat.search(note_tail):
            return name
    return "unknown"


def find_objections(note_tail: str) -> list:
    return [name for name, pat, _ in OBJECTION_PATTERNS if pat.search(note_tail)]


# =============================================================================
# THE /dial SEAM
# =============================================================================
# jarvis-ui lib/deals.ts logCall() writes exactly this shape on every console
# disposition:
#
#   [<disposition>] t=HH:MM [gk=<outcome>] <Label> — <Kenneth's note> · via /dial
#
# The bracketed key and the `t=` stamp are structured; everything after the
# em-dash is what he typed. Parsing this here rather than re-deriving it is the
# whole point of the seam -- a call dialed through the console should arrive in
# the trainer already knowing its disposition, its hour, and (on a gatekeeper
# call) what the gatekeeper actually did.
_LOGGED = re.compile(
    r"^\s*\[(?P<disp>[a-z-]+)\]"
    r"(?:\s+t=(?P<hour>\d{2}):(?P<min>\d{2}))?"
    r"(?:\s+gk=(?P<gk>[a-z-]+))?"
    r"\s*(?P<body>.*)$",
    re.I | re.S)
_VIA_DIAL = re.compile(r"\s*·?\s*via /dial\s*$", re.I)


def parse_logged(note: str):
    """Unpack a /dial row. Returns (disposition, hour, gk_key, operator_note)."""
    m = _LOGGED.match(note)
    if not m:
        return None, None, None, ""
    disp = (m.group("disp") or "").lower()
    if disp not in DISPOSITIONS:
        return None, None, None, ""
    hour = int(m.group("hour")) if m.group("hour") else None
    gk = (m.group("gk") or "").lower() or None
    body = _VIA_DIAL.sub("", m.group("body") or "").strip()
    # Drop the disposition's own display label ("Gatekeeper — ") so only what
    # Kenneth typed is classified. Without this the label itself trips the
    # objection patterns and every gatekeeper call reports a gatekeeper
    # objection it never heard.
    if "—" in body:
        body = body.split("—", 1)[1].strip()
    elif " - " in body:
        body = body.split(" - ", 1)[1].strip()
    return disp, hour, gk, body


def segment_index(deals):
    """company title -> segment, from the FULL research blob.

    A /dial row's note is ~80 characters of disposition shorthand; classifying a
    segment from it lands everything in "other" and makes every segment-matched
    join collapse to noise. The deal row holds the research that actually names
    the industry, so resolve the segment there and key it by title.
    """
    idx = {}
    for d in deals:
        title = (d.get("title") or "").strip()
        if not title:
            continue
        blob = f"{title} {d.get('subtitle','')} {str(d.get('notes',''))[:600]}"
        idx[title.lower()] = classify_segment(title, blob)
    return idx


def mine():
    rows = []
    seg_idx = segment_index(load_deals())
    raw = io.open(LAMBO_LOG, "r", encoding="utf-8", errors="replace").read()
    for r in csv.DictReader(io.StringIO(raw)):
        note = (r.get("notes") or "").strip()
        if not note:
            continue
        company = (r.get("company") or "").strip()
        event = (r.get("event") or "").strip()
        tail = operator_note(note)

        # A console-dispositioned call is already structured; trust it as-is and
        # label it `logged` so it is never blended with a regex's reading.
        if event == "call":
            disp, hour, gk, body = parse_logged(note)
            if disp:
                rows.append({
                    "date": r.get("date", ""), "company": company, "disposition": disp,
                    # gk= is Kenneth's own keystroke and outranks any reading of
                    # the prose. Fall back to the regex only when he skipped it.
                    "gk_outcome": (gk or gk_outcome(body)) if disp == "gatekeeper" else "n/a",
                    "objections": find_objections(body),
                    "segment": seg_idx.get(company.lower()) or classify_segment(company, note),
                    "hour": hour,
                    "cohort": (r.get("source") or "").strip(),
                    "method": "logged", "confidence": "high",
                    "evidence": scrub(body),
                    # Stated, not inferred. os/afferent.py falls back to
                    # inferring `call-disposition` from the presence of a
                    # `disposition` key; an inferred provenance is one rename
                    # away from becoming an unlabelled row.
                    "outcome_source": "call-disposition",
                })
                continue

        disp, conf = classify(tail)
        if not disp:
            continue
        rows.append({
            "date": r.get("date", ""), "company": company, "disposition": disp,
            "gk_outcome": gk_outcome(tail) if disp == "gatekeeper" else "n/a",
            "objections": find_objections(tail),
            "segment": seg_idx.get(company.lower()) or classify_segment(company, note),
            "hour": None,
            "cohort": (r.get("source") or "").strip(),
            "method": "mined-prose", "confidence": conf,
            "evidence": scrub(tail),
            # The archaeology is described by `method`; `outcome_source`
            # describes the EVENT. A voicemail is external reality regardless of
            # whether a regex or a keystroke recorded it.
            "outcome_source": "call-disposition",
        })

    # One note per company-date is one call. The same note text is re-emitted on
    # every stage-change row, so without this the same call is counted up to four
    # times and every rate is inflated by its own bookkeeping.
    #
    # A LOGGED ROW ALWAYS BEATS A MINED ONE for the same call. Once Kenneth
    # dispositions in /dial, that call also shows up as prose on the deal's
    # stage-change rows -- the same event recorded twice, once exactly and once
    # by regex. Taking whichever appeared first in the CSV would let the guess
    # shadow the fact, and the console-logged share (the number seam_check.py
    # watches to know whether the capture gap is closing) would stop climbing
    # even as he started using the console.
    best = {}
    for row in rows:
        key = (row["date"], row["company"], row["disposition"])
        incumbent = best.get(key)
        if incumbent is None or (incumbent["method"] != "logged" and row["method"] == "logged"):
            best[key] = row
    return list(best.values())


def normalize_carried(row, seg_idx):
    """Fill the fields a live capture deliberately leaves blank.

    `jarvis-ui/apps/web/lib/afferent.mjs` writes the disposition row the instant
    the key is pressed, and leaves `objections` and `segment` empty ON PURPOSE:

      objections  the pattern library is in THIS file. A TypeScript copy would
                  drift, and then an objection's count would depend on which
                  writer produced the row -- the dead-seam shape this repo keeps
                  paying for.
      segment     resolved from the deal's full research blob, which the dial
                  route does not carry. Classifying from ~80 characters of
                  disposition shorthand lands everything in "other".

    So the LABEL (the disposition, the thing being learned) is captured live and
    never re-derived; these two annotations are backfilled here, once, from the
    single implementation. Only empty fields are filled -- a live row is never
    overwritten by a regex's opinion.
    """
    out = dict(row)
    if not out.get("objections"):
        out["objections"] = find_objections(out.get("evidence") or "")
    if not out.get("segment"):
        out["segment"] = (seg_idx.get((out.get("company") or "").lower())
                          or classify_segment(out.get("company") or "",
                                              out.get("evidence") or ""))
    # The live writer strips emails/phones/URLs with three narrow regexes; the
    # full verb-anchored identity scrub lives here and is applied once the row
    # reaches Python. Idempotent -- scrub() of scrubbed text is a no-op.
    out["evidence"] = scrub(out.get("evidence") or "")
    out.setdefault("outcome_source", "call-disposition")
    return out


def refresh_ground_truth():
    """Re-mine and merge into calls.jsonl. Safe to call on every read.

    THIS IS A MERGE, NOT A REWRITE, AND THAT IS THE WHOLE POINT.

    Two kinds of row exist only in calls.jsonl and have no source this function
    can rebuild them from:

      logged-teardown   `log_rep.py --real`, typed by Kenneth after a real call.
      logged            written at dial time by /api/dial/disposition, via
                        jarvis-ui lib/afferentStore.ts. It carries the exact
                        hour, the gatekeeper key Kenneth pressed, and his note
                        BEFORE the CSV's shorthand -- strictly more than any
                        re-mining of the log row can recover.

    A refresh that rebuilt the file from mine() alone would delete every one of
    them, the write would succeed, and nothing downstream would report a thing.
    That is the same shape as a write-back from a stale snapshot: the destroyer
    gets no error and the victim gets no signal.

    So: mined rows are recomputed from source every time (they are derived, and
    a better regex should improve history); every non-mined row is carried
    forward; and where the two describe the SAME call, THE CARRIED ROW WINS.
    That ordering is load-bearing. mine() also produces a `logged` row for the
    same call from the CSV's `[disp] t=HH:MM gk=` prefix, and letting the
    re-derivation win would silently downgrade a live capture to a
    reconstruction of itself -- losing the unshortened note and, the next time
    the prefix format changes, losing the row entirely.

    Returns (total, added) so a caller can report the delta honestly.
    """
    existing = read_jsonl(GT_CALLS)
    carried = [r for r in existing if r.get("method") != "mined-prose"]
    mined = mine()

    seg_idx = segment_index(load_deals())
    out, seen = [], set()
    for r in carried:
        key = (r.get("date", ""), r.get("company", ""), r.get("disposition", ""))
        if key in seen:
            continue
        seen.add(key)
        out.append(normalize_carried(r, seg_idx))
    for r in mined:
        key = (r["date"], r["company"], r["disposition"])
        if key in seen:
            continue
        seen.add(key)
        out.append(r)

    # Deterministic order. Carried rows are appended in file order and mined ones
    # in CSV order, so without this a single live capture would reshuffle the
    # whole file and every diff of a 99-row store would be unreadable.
    out.sort(key=lambda r: (r.get("date", ""), r.get("company", ""),
                            r.get("disposition", "")))

    added = len(out) - len(existing)
    write_jsonl_atomic(GT_CALLS, out)
    write_json_atomic(OBJECTIONS, build_objection_library(out))
    return len(out), added


def build_objection_library(rows):
    counts, examples, by_seg = Counter(), defaultdict(list), defaultdict(Counter)
    for row in rows:
        for obj in row["objections"]:
            counts[obj] += 1
            by_seg[obj][row["segment"]] += 1
            if len(examples[obj]) < 4:
                ev = row["evidence"]
                if ev and ev not in examples[obj]:
                    examples[obj].append(ev)

    meta = {name: desc for name, _, desc in OBJECTION_PATTERNS}
    lib = []
    for name, _pat, desc in OBJECTION_PATTERNS:
        lib.append({
            "id": name,
            "what_it_is": desc,
            "observed": counts.get(name, 0),
            "by_segment": dict(by_seg.get(name, {})),
            # STRICT-scrubbed, because these strings are the ones pasted verbatim
            # into a persona prompt that leaves this machine. The rows in
            # calls.jsonl keep the ordinary scrub -- they stay local and Kenneth
            # reads them. Only what egresses pays the aggressive tax.
            "real_examples": [scrub_strict(e) for e in examples.get(name, [])],
            "source": "mined" if counts.get(name, 0) else "declared-unobserved",
            # Left empty ON PURPOSE. What beats an objection is measured from
            # outcomes, not asserted by a curriculum. learn.py fills this.
            "what_worked": None,
        })
    lib.sort(key=lambda x: -x["observed"])
    return {
        "generated": TODAY,
        "source": "mined from areas/auctus/lambo/log.csv",
        "note": ("Objections observed on Kenneth's own tape. `observed: 0` means "
                 "this objection is declared but has never once appeared -- do not "
                 "drill it ahead of one that has."),
        "objections": lib,
        "unmapped_hint": meta and None,
    }


def report(rows):
    if not rows:
        print("no call outcomes recovered -- check DIAL_EVIDENCE against the log.")
        return
    disp = Counter(r["disposition"] for r in rows)
    meth = Counter(r["method"] for r in rows)
    conf = Counter(r["confidence"] for r in rows)
    connected = sum(n for d, n in disp.items() if d in
                    {"gatekeeper", "conversation", "meeting", "callback", "not-interested", "dnc"})

    print(f"\n  RECOVERED {len(rows)} call outcomes  ({meth['logged']} logged, "
          f"{meth['mined-prose']} mined from prose)")
    print(f"  confidence: {conf['high']} high / {conf['medium']} medium\n")
    print("  disposition          n     share")
    print("  " + "-" * 38)
    for d, n in disp.most_common():
        print(f"  {d:<20} {n:>3}    {n / len(rows):6.1%}")

    gks = [r for r in rows if r["disposition"] == "gatekeeper"]
    if gks:
        print(f"\n  GATEKEEPER BREAKDOWN  (n={len(gks)}, {len(gks)/max(connected,1):.0%} of connects)")
        print("  " + "-" * 38)
        for o, n in Counter(r["gk_outcome"] for r in gks).most_common():
            print(f"  {o:<20} {n:>3}    {n / len(gks):6.1%}")

    objs = Counter(o for r in rows for o in r["objections"])
    if objs:
        print("\n  OBJECTIONS HEARD")
        print("  " + "-" * 38)
        for o, n in objs.most_common(10):
            print(f"  {o:<24} {n:>3}")

    meetings = disp.get("meeting", 0)
    print(f"\n  connects {connected}  ->  meetings {meetings}"
          f"   ({meetings / connected:.1%} of connects)" if connected else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="write calls.jsonl + objections.json")
    ap.add_argument("--show", type=int, default=0, help="print N sample classifications")
    args = ap.parse_args()

    rows = mine()
    report(rows)

    if args.show:
        print(f"\n  SAMPLE ({args.show})")
        print("  " + "-" * 70)
        for r in rows[: args.show]:
            print(f"  {r['date']} [{r['disposition']:<14}] {r['gk_outcome']:<18} {r['evidence'][:100]}")

    if args.write:
        # Through the merge, not a bare rewrite -- teardown rows have no source
        # in the activity log and a rewrite would silently delete them.
        total, added = refresh_ground_truth()
        print(f"\n  wrote {GT_CALLS.relative_to(GT_CALLS.parents[3])}  "
              f"({total} rows, {added:+d} since last run)")
        print(f"  wrote {OBJECTIONS.relative_to(OBJECTIONS.parents[3])}")
    else:
        print("\n  (dry run -- rerun with --write to persist)")


if __name__ == "__main__":
    main()
