#!/usr/bin/env python3
"""Apply email findings into areas/network/contacts/ under the CRM-SPEC channel schema.

Rules enforced (areas/network/CRM-SPEC.md + contacts/README.md):
  email:                VERIFIED PERSONAL address, first-party retrieved. Never a
                        pattern, never a general inbox.
  email_pattern:        HYPOTHESIS. Requires email_pattern_basis.
  inbox:                Named routing inbox that reaches the ORG, not the person.
  channel_verified:     verified | routed | pattern | none

Never overwrites a non-empty field. Idempotent. Preserves each file's line endings.
Set CRM_ROOT to run against a sandbox copy.
"""
import re
import os
import sys
import json
import glob

REAL = r"C:\Users\lionelke\Downloads\JARVIS"
ROOT = os.environ.get("CRM_ROOT", REAL)
# Where the found-*.jsonl retrieval results live. Defaults to this script's own
# directory so a run can be replayed from anywhere; the 2026-09-17 sweep read
# them out of the session scratchpad via FINDINGS_DIR.
SP = os.environ.get("FINDINGS_DIR", os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-09-17"
sys.path.insert(0, os.path.join(REAL, "bin", "network"))
import reach_audit as RA

BLOCK = ["email", "email_source", "email_verified", "email_pattern",
         "email_pattern_basis", "linkedin", "phone", "inbox",
         "channel", "channel_source", "channel_verified", "channel_checked"]
DEFAULT = {"channel": "unspecified", "channel_verified": "none"}

CRLF = "\r\n"
LF = "\n"


def q(v):
    if v == "":
        return '""'
    return '"' + v.replace('"', "'") + '"' if re.search(r"[:#]", v) else v


def get(fm, k):
    m = re.search(r"^" + k + r":[ \t]*(.*)$", fm, re.M)
    return m.group(1).strip().strip('"').strip("'") if m else None


def ensure_block(fm):
    """Guarantee every BLOCK key exists exactly once. Returns (fm, added_whole)."""
    missing = [k for k in BLOCK if get(fm, k) is None]
    if not missing:
        return fm, False
    added_whole = get(fm, "email") is None
    if added_whole:
        ins = LF + "# Channel block" + LF + LF.join(
            k + ": " + q(DEFAULT.get(k, "")) for k in BLOCK)
        anchor = re.search(r"^pirate_overlap:.*$", fm, re.M)
        if anchor:
            return fm[:anchor.end()] + ins + fm[anchor.end():], True
        a2 = re.search(r"^source_urls:", fm, re.M)
        cut = a2.start() if a2 else len(fm)
        return fm[:cut].rstrip(LF) + ins + LF + fm[cut:], True
    # Block partially present: append only the missing keys after the last
    # BLOCK key that IS present, preserving the file's own ordering.
    last = max(m.end() for k in BLOCK
               for m in [re.search(r"^" + k + r":.*$", fm, re.M)] if m)
    add = LF + LF.join(k + ": " + q(DEFAULT.get(k, "")) for k in missing)
    return fm[:last] + add + fm[last:], False


def setkey(fm, k, v):
    line = k + ": " + q(v)
    return re.sub(r"^" + k + r":[ \t]*.*$", lambda _m: line, fm, count=1, flags=re.M)


# A contact file often QUOTES an address in order to forbid it -- that is how
# this CRM records an anti-fabrication ruling, and it is the most important
# prose in the file.
#
# WHY THIS EXISTS. On 2026-09-17 the harvester promoted `sespitia@rebny.com`
# into Sandhya Espitia's `email:`. Her file says, four words earlier: "A
# plausible `sespitia@rebny.com` is a fabrication with a delivery mechanism
# attached." It also promoted `troy@wallstreetbound.org`, which that file
# records as surfacing on RocketReach and being DISCARDED, "never retrieved
# from a first-party page. Do not use it."
#
# In both cases the regex matched a string the sentence around it was banning.
# A name test cannot see a refusal; only the surrounding words can.
REFUSAL = re.compile(
    r"do\s*not\s+(use|construct|guess|send|email)|don'?t\s+(use|construct|guess)"
    r"|never\s+guess|is\s+a\s+fabrication|was\s+discarded|discarded\b"
    r"|must\s+not\s+be\s+used|is\s+a\s+guess|would\s+be\s+a\s+guess",
    re.I)

# Phrases that EXONERATE a nearby refusal -- the file is contrasting this real
# address against a guess, not banning it. "Do not construct a pattern address;
# use this one" is an endorsement, and reading it as a ban would throw away
# eleven correctly-retrieved addresses.
EXONERATE = re.compile(
    r"not\s+(a\s+)?construct|not\s+guessed|not\s+pattern|retrieved,?\s+not"
    r"|published,?\s+not|use\s+this\s+one|plain\s*text|first-party|plaintext",
    re.I)

# An IMPERATIVE ban outranks every exoneration in the same sentence, and this
# rule exists because its absence inverted three files on 2026-09-17.
#
# `EXONERATE`'s first branch is `not\s+(a\s+)?construct`. That was written for
# "this address is NOT A CONSTRUCTED one" -- but it also matches the literal
# string "do NOT CONSTRUCT", which is the single most common way a file writes
# the ban. So the sentence
#
#     "Do not construct gareth.davies@santander.us"
#
# exonerated itself, the harvester promoted the address it forbade into
# `email:`, and `channel_verified` was raised to `verified` for an address
# nobody had ever retrieved. Three contact files written that morning carried a
# fabricated address as a cleared send channel.
#
# The discriminator is grammatical: an exoneration uses the PARTICIPLE about an
# address that exists ("not a constructed address", "retrieved, not
# constructed"); a ban uses the IMPERATIVE VERB aimed at the reader ("do not
# construct"). When the imperative is present, the file is instructing, and an
# instruction wins.
IMPERATIVE_BAN = re.compile(
    r"\b(do\s*not|don'?t|never|must\s+not|do\s+NOT)\s+"
    r"(use|construct|guess|send|email|write|mail)\b",
    re.I)


def _sentences(text):
    """Crude sentence split that keeps offsets. Good enough for this job."""
    spans, start = [], 0
    for m in re.finditer(r"(?<=[.!?])\s+|\n{2,}", text):
        spans.append((start, m.start()))
        start = m.end()
    spans.append((start, len(text)))
    return spans


def refused(body, addr):
    """True if the file is quoting `addr` in order to forbid it.

    SENTENCE-SCOPED, and that scoping is the whole design. A flat character
    window got Espitia wrong in both directions on the way here: too wide and
    it swept in an unrelated "do not call the phone"; too forgiving and the
    words "first-party", sitting in the NEXT sentence as part of her unblock
    CONDITION, exonerated the very sentence calling the address a fabrication.

    So: a refusal counts if it is in the address's own sentence or the one
    immediately before it (files often write the ban, then the example). An
    exoneration only counts in the address's OWN sentence -- because that is
    where a file says "retrieved, not constructed" or "use this one" about
    THIS address, rather than about something else nearby.
    """
    for m in re.finditer(re.escape(addr), body):
        spans = _sentences(body)
        idx = next((i for i, (a, b) in enumerate(spans)
                    if a <= m.start() < b), None)
        if idx is None:
            continue
        own = body[spans[idx][0]:spans[idx][1]]
        prev = body[spans[idx - 1][0]:spans[idx - 1][1]] if idx else ""
        # Precedence, and the order is the fix: an imperative ban in the
        # address's own sentence is the file instructing the reader, and it
        # outranks any contrastive phrase sitting in the same sentence.
        if IMPERATIVE_BAN.search(own):
            return True
        if EXONERATE.search(own):
            continue
        if REFUSAL.search(own) or REFUSAL.search(prev):
            return True
    return False


def run():
    """Apply every found-*.jsonl in FINDINGS_DIR to the contact files.

    Wrapped in a function on 2026-09-17 because it was top-level code:
    `import apply_findings` MUTATED THE WHOLE CRM as an import side effect,
    which is exactly what happened while unit-testing refused() -- the run
    silently re-promoted an address that had just been reverted by hand.
    A module that edits 253 files when you import it is a trap.
    """
    # ---- load findings -----------------------------------------------------------
    found = {}
    for f in sorted(glob.glob(os.path.join(SP, "found-*.jsonl"))):
        for ln in open(f, encoding="utf-8"):
            ln = ln.strip()
            if not ln:
                continue
            try:
                r = json.loads(ln)
            except Exception:
                continue
            key = os.path.basename(r.get("file", ""))
            if key:
                found.setdefault(key, []).append(r)

    # A re-tasked agent APPENDS corrected lines rather than rewriting its file, so a
    # name can legitimately appear twice. Last line per (file, status) wins, and the
    # statuses are then tried best-first so a verified find always beats a pattern
    # that happened to be written later.
    ORDER = {"verified": 0, "pattern": 1, "org_route": 2, "none": 3}
    for key, recs in list(found.items()):
        latest = {}
        for r in recs:
            latest[r.get("status", "")] = r
        found[key] = sorted(latest.values(),
                            key=lambda r: ORDER.get(r.get("status", ""), 9))

    log = []
    stats = {"email": 0, "pattern": 0, "inbox": 0, "block": 0}

    for path in sorted(glob.glob(os.path.join(ROOT, "areas", "network", "contacts", "*.md"))):
        base = os.path.basename(path)
        if base.lower() == "readme.md":
            continue
        raw = open(path, "rb").read()
        n_crlf = raw.count(CRLF.encode())
        nl = CRLF if n_crlf > (raw.count(b"\n") - n_crlf) else LF
        text = raw.decode("utf-8").replace(CRLF, LF)

        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            continue
        fm, body = m.group(1), text[m.end():]
        orig = fm
        name = get(fm, "name") or ""
        firm = get(fm, "firm") or ""

        fm, whole = ensure_block(fm)
        if whole:
            stats["block"] += 1

        cur_email = get(fm, "email") or ""
        cur_pat = get(fm, "email_pattern") or ""
        cur_inbox = get(fm, "inbox") or ""

        # --- 1. harvest a named personal address already sitting in this file's BODY.
        # Body only: scanning the frontmatter would promote this file's own
        # `email_pattern` -- a hypothesis -- into `email:`, which is exactly the
        # fabrication the CRM forbids. The pattern string is banned outright in case
        # the same address is also quoted in the prose.
        if not cur_email:
            banned = {cur_pat.lower()} if cur_pat else set()
            seen = set()
            named = []
            for a in RA.ADDR.findall(body):
                low = a.lower()
                if RA.PLACEHOLDER.search(a) or low in seen or low in banned:
                    continue
                seen.add(low)
                if RA.classify(a, name, firm)[0] == "named" and not refused(body, a):
                    named.append(a)
            if len(named) == 1:
                fm = setkey(fm, "email", named[0])
                fm = setkey(fm, "email_source",
                            "harvested from this file's own evidence " + TODAY)
                cur_email = named[0]
                stats["email"] += 1
                log.append((base, name, "harvest", named[0], "file body"))

        # --- 2. apply retrieved findings
        for r in found.get(base, []):
            st = r.get("status", "")
            em = (r.get("email") or "").strip()
            if not em:
                continue
            src = r.get("source_url", "") or ""

            # A finding is only an address if it looks like one. An agent reporting
            # "212.756.3153 (direct line; no email published)" is telling the truth
            # about a phone -- route it to `phone:` and never let it reach `email:`
            # or `inbox:`, where a downstream send would try to mail a phone number.
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}", em):
                digits = re.sub(r"\D", "", em)
                if len(digits) in (10, 11) and not (get(fm, "phone") or ""):
                    fm = setkey(fm, "phone", em)
                    log.append((base, name, "phone", em, src))
                else:
                    log.append((base, name, "SKIPPED-not-an-address", em, src))
                continue
            if st == "verified" and not cur_email:
                fm = setkey(fm, "email", em)
                fm = setkey(fm, "email_source", src)
                fm = setkey(fm, "email_verified", r.get("retrieved", TODAY))
                cur_email = em
                stats["email"] += 1
                log.append((base, name, "verified", em, src))
            elif st == "pattern" and not cur_email and not cur_pat:
                basis = (r.get("note") or "").strip() or ("format observed at " + src)
                fm = setkey(fm, "email_pattern", em)
                fm = setkey(fm, "email_pattern_basis",
                            "HYPOTHESIS, never observed. " + basis
                            + ((" | " + src) if src else ""))
                cur_pat = em
                stats["pattern"] += 1
                log.append((base, name, "pattern", em, src))
            elif st == "org_route" and not cur_inbox:
                fm = setkey(fm, "inbox", em)
                cur_inbox = em
                stats["inbox"] += 1
                log.append((base, name, "inbox", em, src))

        # --- 3. reachability verdict, never downgrading an existing one
        cur_email = get(fm, "email") or ""
        if cur_email or get(fm, "linkedin") or get(fm, "phone"):
            verdict = "verified"
        elif get(fm, "inbox"):
            verdict = "routed"
        elif get(fm, "email_pattern"):
            verdict = "pattern"
        else:
            verdict = "none"
        rank = {"none": 0, "pattern": 1, "routed": 2, "verified": 3}
        if rank[verdict] > rank.get(get(fm, "channel_verified") or "none", 0):
            fm = setkey(fm, "channel_verified", verdict)
        if cur_email and (get(fm, "channel") or "unspecified") in ("", "unspecified"):
            fm = setkey(fm, "channel", "email")
        if cur_email and not (get(fm, "channel_checked") or ""):
            fm = setkey(fm, "channel_checked", TODAY)

        if fm != orig:
            out = "---" + LF + fm + LF + "---" + LF + body
            open(path, "wb").write(out.replace(LF, nl).encode("utf-8"))

    print("applied: %d email  %d pattern  %d inbox  |  channel block added to %d files"
          % (stats["email"], stats["pattern"], stats["inbox"], stats["block"]))
    with open(os.path.join(SP, "apply-log.tsv"), "w", encoding="utf-8") as fh:
        for row in log:
            fh.write("\t".join(row) + "\n")
    print("log: apply-log.tsv (%d rows)" % len(log))


if __name__ == "__main__":
    run()
