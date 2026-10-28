#!/usr/bin/env python3
"""
seat_gate.py - the NY-only location rule and the paid rule, as code. Class C: no model,
no keys, no network.

THE RULINGS (Kenneth, 2026-10-16, verbatim):
    "ok I'm only looking at NY, unpaid is fine for insights"

1. LOCATION = NY. An in-person or hybrid seat counts only inside the New York City metro:
   the five boroughs, plus Jersey City and Hoboken (they commute as NYC). Stamford,
   Greenwich, Rowayton and Westport CT, Westchester and Long Island are ASK: held for
   Kenneth's call, never killed by this gate. A remote seat stays eligible, because remote
   isn't a location. A bank program that lists several offices passes only if New York is
   a choosable office, and its packet says "select New York".
   AMENDED 2026-10-19 for S&T (Kenneth, verbatim): "S&T can be anywhere if they giving
   housing stipend or I can afford housing in that area". An S&T / Markets seat
   (track_class st or markets-scoped) outside the metro is `seat: away`, not `out`. With
   housing covered first-party (`housing: provided | stipend`) it surfaces like a NY seat.
   Without it, "can I afford housing there" is Kenneth's call: held at `watch`, never
   killed, never guessed. Every other track outside the metro stays `out`.
2. PAID-ONLY, EXCEPT INSIGHT PROGRAMS. Insight / early-ID / spring-week programs (as
   track_gate.is_insight reads them) are exempt from the 2026-10-13 paid-only rule.
   Internships and summer-analyst seats stay paid-only: `pay: unpaid` on one of those is
   a kill. Unknown pay stays `unverified` (on the board, outside the 50/25/25 count).

WHY THIS IS CODE. ROLE-SPEC said "Enforcement is manual for now" for the 2026-10-13 paid
rule. On 2026-10-16 the board was carrying five out-of-NY seats with finished packets
(Wilmington, Jupiter and three in Chicago), and two of them were on the SUBMIT-TODAY list.
A scope rule that only lives in a prompt gets traded against a fit score. This one runs
before the score is read, exactly like track_gate.py.

THE FIELD (frontmatter, see areas/career/ROLE-SPEC.md "Seat gate"):
  seat:       nyc | remote | ask | away | out | unverified
              nyc        the seat (or a choosable office) is in the NYC metro
              remote     remote / virtual / on-campus; no commute
              ask        CT commuter ring, Westchester or Long Island: Kenneth decides
              away       an S&T / Markets seat anywhere else (2026-10-19). Needs `housing:`
              out        any other track anywhere else. A live role with seat: out must be `killed`
              unverified the posting names no city. Watch only, never the queue
  seat_note:  the posting's own words for the city, plus "select New York" if multi-office
  housing:    provided | stipend | self | none | unverified   (read for `away` seats only)
              provided / stipend  the posting says so first-party: the seat surfaces
              self                Kenneth made the affordability call: yes, he covers it. Set
                                  only on his word, logged in the role file (2026-10-28)
              none / unverified   Kenneth's affordability call: held at watch
  housing_note: the posting's own words on housing

FAIL-CLOSED. A live (open / watch / unverified) role with no `seat:` is a violation, and
a role with no seat can't reach the queue, the undated surface or the review drafts. The
gate also cross-checks the declared seat against the free-text `location:` field: a role
tagged `nyc` whose location names no NYC place, or `remote` whose location names no
remote/virtual arrangement, is a violation. A mistag can't pass silently.

Applied / interviewing roles are history and are not gated: an application already sent
can't be un-sent by a location rule.

  py bin/career/seat_gate.py            # every live role and its seat / pay verdict
  py bin/career/seat_gate.py --check    # exit 1 on any violation (queue_query --check runs this)
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import track_gate  # noqa: E402  (is_insight: one detector for "insight program" across the lane)

RULE_DATE = "2026-10-16"
AWAY_DATE = "2026-10-19"
GATED = ("open", "watch", "unverified")       # applied / interviewing are already sent
SEATS = ("nyc", "remote", "ask", "away", "out", "unverified")
QUEUEABLE = ("nyc", "remote")                 # plus `away` with housing covered
ST_TRACKS = ("st", "markets-scoped")          # track_gate classes that count as S&T
HOUSED = ("provided", "stipend", "self")

NYC = re.compile(
    r"(?i)(new\s*york|\bnyc\b|\bny\b|manhattan|brooklyn|queens|bronx|staten\s+island|"
    r"jersey\s+city|hoboken|dumbo|midtown|brookfield\s+place|wall\s+street)")
REMOTE = re.compile(r"(?i)(remote|virtual|anywhere|global|on-campus|on\s+campus|online)")


def seat(fm):
    return str(fm.get("seat", "")).strip().lower()


def is_st(fm):
    return str(fm.get("track_class", "")).strip().lower() in ST_TRACKS


def housing(fm):
    return str(fm.get("housing", "")).strip().lower() or "unverified"


def pay_class(fm):
    """paid | unpaid | unverified, read from the free-text `pay:` field.

    The field holds the posting's own words more often than the enum ("$55/hr (stated)",
    "unpaid (stated: ...)", "none: a 45-minute information session"). Leading words decide.
    """
    p = str(fm.get("pay", "")).strip().lower()
    if not p or p.startswith("unverified") or p.startswith("stated: none"):
        return "unverified"
    if p.startswith("unpaid") or p.startswith("none") or p.startswith("expenses only"):
        return "unpaid"
    return "paid"


def pay_blocked(fm):
    """The paid rule with the 10-16 insight exemption. None if the role may surface."""
    if pay_class(fm) == "unpaid" and not track_gate.is_insight(fm):
        return "unpaid and not an insight program (paid-only rule 2026-10-13; insight exemption %s)" % RULE_DATE
    return None


def blocked(fm):
    """None if the role may surface (queue, undated, drafts). Otherwise the reason.

    Score is never read here. A seat outside NYC can't be bought back with fit.
    """
    s = seat(fm)
    if not s:
        return "seat unset (NY-only rule %s: classify before it can surface)" % RULE_DATE
    if s not in SEATS:
        return "seat=%r is not a known value" % s
    if s == "out":
        return "seat outside the NYC metro (NY-only rule %s)" % RULE_DATE
    if s == "ask":
        return "seat in the commuter ring (CT / Westchester / Long Island): Kenneth's call"
    if s == "away":
        if not is_st(fm):
            return "seat=away is S&T-only (track_class st | markets-scoped, rule %s)" % AWAY_DATE
        if housing(fm) not in HOUSED:
            return "S&T seat outside NYC, housing %s: Kenneth's affordability call (rule %s)" % (
                housing(fm), AWAY_DATE)
    if s == "unverified":
        return "seat city not stated first-party"
    return pay_blocked(fm)


def violations(roles):
    """Board states the gate treats as errors. Each is (slug, message)."""
    out = []
    for r in roles:
        status = str(r.get("status", "")).strip()
        if status not in GATED:
            continue
        slug = r["_slug"]
        s = seat(r)
        loc = str(r.get("location", ""))
        if not s:
            out.append((slug, "live role with no seat: (NY-only rule %s)" % RULE_DATE))
            continue
        if s not in SEATS:
            out.append((slug, "unknown seat %r" % s))
            continue
        if s == "out" and is_st(r):
            out.append((slug, "S&T seat tagged out: retag away with housing: (rule %s)" % AWAY_DATE))
        elif s == "out":
            out.append((slug, "seat outside NYC but status is still %s (set killed, keep the file)" % status))
        elif s == "away" and not is_st(r):
            out.append((slug, "seat=away on a non-S&T track: set out + killed (rule %s)" % AWAY_DATE))
        elif s == "away" and housing(r) not in HOUSED and status == "open":
            out.append((slug, "seat=away, housing %s, but status is open (hold at watch for Kenneth)" % housing(r)))
        elif s in ("ask", "unverified") and status == "open":
            out.append((slug, "seat=%s but status is open (hold at watch until resolved)" % s))
        elif s == "nyc" and not NYC.search(loc):
            out.append((slug, "seat=nyc but location names no NYC place: %r" % loc[:80]))
        elif s == "remote" and not REMOTE.search(loc):
            out.append((slug, "seat=remote but location names no remote arrangement: %r" % loc[:80]))
        if pay_blocked(r):
            out.append((slug, "unpaid non-insight role still %s (set killed)" % status))
    return out


def split(roles, slugs):
    """remote / hybrid / in-person counts over the given slugs, paid or pay-exempt only.

    Insight programs count regardless of pay (10-16 exemption). Unverified-pay non-insight
    rows are returned separately, never folded into a bucket.
    """
    by = {r["_slug"]: r for r in roles}
    buckets = {"remote": [], "hybrid": [], "in-person": [], "unverified-pay": []}
    for s in slugs:
        r = by.get(s)
        if not r:
            continue
        counted = pay_class(r) == "paid" or track_gate.is_insight(r)
        if not counted:
            buckets["unverified-pay"].append(s)
            continue
        mode = str(r.get("work_mode", "")).strip().lower()
        if seat(r) == "remote" or mode == "remote":
            buckets["remote"].append(s)
        elif mode == "hybrid":
            buckets["hybrid"].append(s)
        else:
            buckets["in-person"].append(s)
    return buckets


def _load():
    import queue_query as q                     # one frontmatter reader for the whole lane
    return q.load()


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    roles = _load()
    args = set(sys.argv[1:])
    rows = [r for r in roles if str(r.get("status", "")).strip() in GATED]
    if "--check" not in args:
        print("SEAT GATE (NY-only + insight pay exemption, %s) - live roles: %d\n" % (RULE_DATE, len(rows)))
        for r in sorted(rows, key=lambda r: (seat(r), r["_slug"])):
            why = blocked(r)
            print("  %-5s %-10s %-11s %-10s %3s  %s" % (
                "PASS" if why is None else "BLOCK", seat(r) or "(unset)", r.get("status", ""),
                pay_class(r), r["_score"], r["_slug"][:64]))
    v = violations(roles)
    print("\nSEAT GATE: %d violation(s)" % len(v))
    for slug, msg in v:
        print("  - %s: %s" % (slug, msg))
    return 1 if (v and "--check" in args) else 0


if __name__ == "__main__":
    sys.exit(main())
