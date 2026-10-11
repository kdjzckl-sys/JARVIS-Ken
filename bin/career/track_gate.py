#!/usr/bin/env python3
"""
track_gate.py - the S&T-only rule for insight programs. Class C: no model, no keys, no network.

THE RULE (Kenneth, 2026-10-11, verbatim):
    "for outcry, I only want S&T related tracks for insight programs no IB unless the
     S&T track is through that"

What it means on the board:
  - KEEP    insight / discovery / early-ID programs whose track is sales & trading or
            markets. Prop and market-making programs count as S&T.
  - SCOPED  a bank-wide or combined program counts ONLY through its Markets/S&T track.
            The application, the essays and every "why" answer go to that track, never IB.
  - DROP    IB-only programs (advisory / M&A is the only track), and insight programs
            with no markets track at all (consulting, corporate functions, wealth).
  - BUY-SIDE investing programs are a judgment call: OUTCRY makes it, Kenneth overrules.

WHY THIS IS CODE AND NOT A PROMPT LINE.
A prompt line can be traded away against a fit score. On 2026-10-10 two IB-only insight
days (William Blair 77, Houlihan Lokey 82) held queue slots 3 and 4 because the queue sorts
on score and close date and nothing else. A score is a fit estimate. This gate is a scope
rule, so it runs BEFORE the score is ever read: a role it blocks cannot reach
apply-queue.md, the undated surface or the review drafts, whatever it scores.

THE FIELDS (frontmatter, see areas/career/ROLE-SPEC.md "Track gate"):
  program:      insight | not-insight
                `not-insight` exempts a role the detector below flags by mistake
                (an internship, a VC fellowship). Say why in the ## Log.
  track_class:  st | markets-scoped | unconfirmed | ib-only | non-markets | buy-side
  st_track:     the Markets/S&T track applied to. REQUIRED for markets-scoped.
  track_call:   keep | drop. REQUIRED for buy-side.
  track_call_by: outcry | kenneth. Kenneth's call wins; OUTCRY's is provisional.

FAIL-CLOSED. A role the detector reads as an insight program, with no `track_class`, is
blocked until a pass classifies it. A new IB insight day cannot slip in by being left
untagged.

  py bin/career/track_gate.py            # every live insight program and its verdict
  py bin/career/track_gate.py --check    # exit 1 on any violation (queue_query --check runs this)
"""
import sys
import re
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ROLES = ROOT / "areas" / "career" / "roles"

RULE_DATE = "2026-10-11"
LIVE = ("open", "watch", "unverified", "applied", "interviewing")

ALLOWED = ("st", "markets-scoped", "buy-side")      # buy-side only with track_call: keep
BLOCKED = ("ib-only", "non-markets")
HOLD = ("unconfirmed",)                              # watch only until a Markets track is confirmed
CLASSES = ALLOWED + BLOCKED + HOLD

# Insight-program detector, read against the role title + slug. Deliberately broad: a false
# hit costs one `program: not-insight` line; a miss lets an IB insight day through untagged.
# Plain summer internships and VC/founder fellowships do not match it on purpose.
DETECT = re.compile(
    r"(?i)(insight|discover|early[ -]?id(entification)?|explor|spotlight|externship|"
    r"winternship|fast[ -]track|info(rmation)?[ -]session|meet[ -]?(&|and)[ -]?greet|"
    r"coffee[ -]chat|sneak[ -]peek|launch|leadership[ -]development|emerging[ -]leaders|"
    r"future[ -]leaders|possibilities|new[ -]seekers|invitational|academy|link[ -]20|"
    r"sophomore[ -](series|summit|focus|explorers|opportunit|program|discovery|career)|"
    r"opportunity[ -]summit|first[ -]look|invest[ -]in[ -]success|career[ -]prep|"
    r"inside[ -]hrt|tomorrow.?s[ -]talent|talent[ -]program|panel)"
)


def is_insight(fm):
    p = str(fm.get("program", "")).strip().lower()
    if p == "insight":
        return True
    if p == "not-insight":
        return False
    text = "%s %s" % (fm.get("role", ""), fm.get("_slug", ""))
    return bool(DETECT.search(text))


def blocked(fm):
    """None if the role may surface (queue, undated, drafts). Otherwise the reason.

    Non-insight roles always pass: this gate scopes insight programs only. Score is never
    read here, which is the point.
    """
    if not is_insight(fm):
        return None
    tc = str(fm.get("track_class", "")).strip().lower()
    if not tc:
        return "insight program, track_class unset (S&T-only rule %s: classify before it can surface)" % RULE_DATE
    if tc not in CLASSES:
        return "insight program, track_class=%r is not a known class" % tc
    if tc in BLOCKED:
        return "insight program, track_class=%s (S&T-only rule %s)" % (tc, RULE_DATE)
    if tc in HOLD:
        return "insight program, markets track unconfirmed (watch until a first-party page names it)"
    if tc == "markets-scoped" and not str(fm.get("st_track", "")).strip():
        return "insight program, markets-scoped with no st_track named"
    if tc == "buy-side":
        call = str(fm.get("track_call", "")).strip().lower()
        if call != "keep":
            return "insight program, buy-side with track_call=%s" % (call or "(unset)")
    return None


def _load():
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import queue_query as q                     # one frontmatter reader for the whole lane
    return q.load()


def violations(roles):
    """Board states the gate treats as errors. Each is (slug, message)."""
    out = []
    for r in roles:
        status = str(r.get("status", "")).strip()
        if status not in LIVE or not is_insight(r):
            continue
        slug = r["_slug"]
        tc = str(r.get("track_class", "")).strip().lower()
        why = blocked(r)
        if not tc:
            out.append((slug, "live insight program with no track_class"))
            continue
        if tc not in CLASSES:
            out.append((slug, "unknown track_class %r" % tc))
            continue
        if tc in BLOCKED or (tc == "buy-side" and why):
            out.append((slug, "dropped by the S&T-only rule but status is still %s (set killed, keep the file)" % status))
        elif tc in HOLD:
            if status == "open":    # watch / unverified is the intended resting state
                out.append((slug, "markets track unconfirmed but status is open (watch until confirmed)"))
        elif why:
            out.append((slug, why))
        if tc == "buy-side" and str(r.get("track_call_by", "")).strip().lower() not in ("outcry", "kenneth"):
            out.append((slug, "buy-side call has no track_call_by (outcry | kenneth)"))
    return out


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    roles = _load()
    args = set(sys.argv[1:])
    rows = [r for r in roles if str(r.get("status", "")).strip() in LIVE and is_insight(r)]
    if "--check" not in args:
        print("TRACK GATE (S&T-only insight rule %s) - live insight programs: %d\n" % (RULE_DATE, len(rows)))
        for r in sorted(rows, key=lambda r: (str(r.get("track_class", "")), r["_slug"])):
            why = blocked(r)
            verdict = "PASS" if why is None else "BLOCK"
            extra = r.get("st_track", "") or r.get("track_call", "")
            print("  %-5s %-15s %-11s %3s  %-58s %s" % (
                verdict, r.get("track_class", "") or "(unset)", r.get("status", ""),
                r["_score"], r["_slug"][:58], extra))
    v = violations(roles)
    print("\nTRACK GATE: %d violation(s)" % len(v))
    for slug, msg in v:
        print("  - %s: %s" % (slug, msg))
    return 1 if (v and "--check" in args) else 0


if __name__ == "__main__":
    sys.exit(main())
