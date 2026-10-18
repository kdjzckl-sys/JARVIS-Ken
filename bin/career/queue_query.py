#!/usr/bin/env python3
"""
queue_query.py - rebuild the apply-queue candidate list BY QUERY over the role files.

Standing rule (areas/career/state.md, 2026-09-07): apply-queue.md must NEVER be assembled
by hand from what a pass remembers writing. On 2026-09-07 three roles scoring 84-86 with
deadlines inside 21 days were sourced, verified, scored, packeted -- and left off the queue
entirely, because the queue was written before the sourcing finished.

The query, exactly:
    status == open  AND  closes is a real date  AND  score >= 70
    sorted by closes ascending

Class C. No model, no keys, no network. Run it AFTER sourcing, never before.

  python bin/career/queue_query.py            # the queue candidates
  python bin/career/queue_query.py --all      # every role, with the reason it was excluded
  python bin/career/queue_query.py --check    # exit 1 if apply-queue.md disagrees with the board
"""
import sys, re, datetime, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import track_gate  # noqa: E402  S&T-only insight rule (Kenneth, 2026-10-11). Runs before score.
import seat_gate   # noqa: E402  NY-only seat + insight pay exemption (Kenneth, 2026-10-16). Runs before score.

ROOT = pathlib.Path(__file__).resolve().parents[2]
ROLES = ROOT / "areas" / "career" / "roles"
QUEUE = ROOT / "areas" / "career" / "apply-queue.md"
TODAY = datetime.date.today()
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def parse_frontmatter(path):
    """Minimal YAML frontmatter reader. Only top-level `key: value` scalars.

    Deliberately does NOT use a YAML library: several role files carry unquoted colons and
    embedded quotes inside score_note/class_years, and a strict parser throws on them. A
    throw here would silently drop a role from the queue, which is the exact failure this
    script exists to prevent. Unknown/!malformed lines are skipped, never fatal.
    """
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm, out, key = text[3:end], {}, None
    for line in fm.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t", "-")):           # list item / continuation
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
            val = val[1:-1]
        out[key] = val
    return out


def load():
    roles = []
    for p in sorted(ROLES.glob("*.md")):
        fm = parse_frontmatter(p)
        if not fm:
            continue
        fm["_slug"] = p.stem
        fm["_path"] = p
        try:
            fm["_score"] = int(str(fm.get("score", "")).strip() or -1)
        except ValueError:
            fm["_score"] = -1
        c = str(fm.get("closes", "")).strip()
        fm["_closes"] = datetime.date.fromisoformat(c) if DATE_RE.match(c) else None
        rv = str(fm.get("revisit", "")).strip()
        fm["_revisit"] = datetime.date.fromisoformat(rv) if DATE_RE.match(rv) else None
        roles.append(fm)
    return roles


def overdue_revisits(roles):
    """Roles whose `revisit:` date has PASSED. Added 2026-09-08 -- see the block below.

    A `revisit:` date that nothing reads is not a monitor. Goldman Sachs (score 87, the
    cleanest eligibility string on the board, first track "FICC and Equities (Sales and
    Trading)") sat at `status: watch` with `revisit: 2026-09-01`. SEVEN passes ran between
    that date and 2026-09-08 and none of them opened the file. It had been open the whole
    time. Contrary Capital (score 80, a campus VC scout seat -- the single lane where a
    founder sophomore outranks a junior) sat at `revisit: 2026-08-24` for FIFTEEN days.

    This is the exact failure that created this agent, reproduced inside it: the internship
    monitor at areas/network/internship-monitor.md went three weeks stale because it had no
    trigger of its own. A revisit date with no assertion behind it is that same bug at the
    scale of a single file.

    Due TODAY is not overdue -- the pass is running now and is expected to action it.
    Strictly PAST is overdue, and that is a hard FAIL under --check.
    """
    out = [r for r in roles if r["_revisit"] is not None and r["_revisit"] < TODAY]
    out.sort(key=lambda r: r["_revisit"])
    return out


def why_excluded(r):
    if str(r.get("status", "")).strip() != "open":
        return f"status={r.get('status', '?')}"
    # 2026-10-11: the track gate is a SCOPE rule, not a fit estimate, so it is tested before
    # score and no score can buy past it. Two IB-only insight days (William Blair 77,
    # Houlihan Lokey 82) held queue slots 3 and 4 on 10-10 because nothing here asked.
    gate = track_gate.blocked(r)
    if gate:
        return gate
    # 2026-10-16: the NY-only seat rule and the paid rule are scope rules too. Wilmington,
    # Jupiter and three Chicago seats sat on the SUBMIT-TODAY list because nothing here asked.
    gate = seat_gate.blocked(r)
    if gate:
        return gate
    if r["_closes"] is None:
        return f"closes={r.get('closes', '') or '(empty)'} (not a date)"
    if r["_score"] < 70:
        return f"score={r['_score']} (<70)"
    if r["_closes"] < TODAY:
        return f"closes={r['_closes']} (PAST)"
    return None


def qualifying(roles):
    hits = [r for r in roles if why_excluded(r) is None]
    hits.sort(key=lambda r: (r["_closes"], -r["_score"]))
    return hits


def fmt(hits):
    lines = []
    for i, r in enumerate(hits, 1):
        d = (r["_closes"] - TODAY).days
        flag = "  <-- PIN: <=14 DAYS" if d <= 14 else ""
        cap = "" if i <= 5 else "   [ABOVE THE 5-ITEM CAP]"
        lines.append(
            f"{i:>2}. {r['_closes']}  {d:>4}d  score {r['_score']:>3}  "
            f"packet={r.get('packet','?'):<7} {r['_slug']}{flag}{cap}"
        )
    return "\n".join(lines)


def main():
    roles = load()
    hits = qualifying(roles)
    args = set(sys.argv[1:])

    if "--all" in args:
        print(f"ALL ROLES ({len(roles)}) - today {TODAY}\n")
        for r in sorted(roles, key=lambda x: x["_slug"]):
            print(f"  {r['_slug']:<62} {why_excluded(r) or 'QUALIFIES'}")
        print()

    print(f"QUEUE QUERY: status=open AND dated closes AND score>=70, sorted by closes asc")
    print(f"Roles scanned: {len(roles)}   Qualifying: {len(hits)}   Today: {TODAY}\n")
    print(fmt(hits) or "  (none)")
    if len(hits) > 5:
        print(f"\n  {len(hits) - 5} qualifying role(s) exceed the 5-item cap. "
              f"The pass MUST say which are deferred and why.")

    # UNDATED QUALIFIERS -- the query's known blind spot.
    #
    # The queue query requires a DATED `closes:`. An undated role therefore can never enter
    # the queue however good it is. PGIM's 2027 Sophomore Externships (score 87 and 83, his
    # exact graduation window, Workday endDate null) are open, qualifying on every other
    # axis, and invisible to the sort. That is the same class of defect as 09-07 -- work
    # already paid for that the action file cannot see -- so they are reported in their own
    # block rather than silently dropped.
    #
    # 2026-09-10 -- THIS BLOCK WAS ITSELF LEAKING, AND IT LEAKED MORE THAN IT CAUGHT.
    # Added 2026-09-08, it matched only the LITERAL string `closes: rolling`. A role whose
    # `closes:` is the EMPTY STRING is equally undated and equally unqueueable, and it
    # matched neither this block nor the main query -- so it appeared NOWHERE except behind
    # the optional `--all` flag. That was TWELVE open roles scoring >=70, ELEVEN of them
    # carrying finished packets, including quadrillion-labs-swe-intern-s2027 (91) and
    # houlihan-lokey-portfolio-valuation-intern-2027 (87) -- both higher than anything that
    # has ever reached the action page.
    #
    # Three passes have now each found one costume of this same bug: 09-07 lost DATED roles
    # to a hand-assembled queue, 09-08 lost ROLLING roles to a sort that needed a date, and
    # 09-10 lost EMPTY-DATED roles to a fix that keyed off one spelling of "undated". The
    # correct predicate is not "which sentinel value is in the field" -- it is "did this
    # role fail to parse into a date", which is exactly what `_closes is None` already
    # means. Test the parse, never the spelling.
    undated = [r for r in roles
               if str(r.get("status", "")).strip() == "open"
               and r["_score"] >= 70
               and r["_closes"] is None
               and not track_gate.blocked(r)
               and not seat_gate.blocked(r)]
    undated.sort(key=lambda r: -r["_score"])
    print(f"\nUNDATED QUALIFIERS (open, score>=70, no parseable close date): {len(undated)}")
    print("  Not sortable by deadline, so NOT auto-queued. The pass must place or defer each one.")
    for r in undated:
        shown = str(r.get("closes", "")).strip() or "(empty)"
        print(f"     {shown:<12} score {r['_score']:>3}  "
              f"packet={r.get('packet','?'):<7} {r['_slug']}")
    if not undated:
        print("     (none)")

    # OVERDUE REVISITS -- added 2026-09-08. See overdue_revisits() for why.
    od = overdue_revisits(roles)
    due_today = [r for r in roles if r["_revisit"] == TODAY]
    print(f"\nOVERDUE REVISITS (revisit date is in the PAST): {len(od)}")
    if od:
        print("  A revisit date nothing reads is not a monitor. Each line is a role a pass")
        print("  promised to re-check on a date that has come and gone. ACTION OR RE-DATE.")
        for r in od:
            print(f"     {r['_revisit']}  {(TODAY - r['_revisit']).days:>4}d overdue  "
                  f"score {r['_score']:>3}  status={str(r.get('status','?')):<11} {r['_slug']}")
    else:
        print("     (none)")
    if due_today:
        print(f"\n  DUE TODAY ({len(due_today)}) - not overdue yet, but this pass owes them:")
        for r in due_today:
            print(f"     {r['_revisit']}  score {r['_score']:>3}  "
                  f"status={str(r.get('status','?')):<11} {r['_slug']}")

    if "--check" in args:
        if not QUEUE.exists():
            print("\nFAIL: apply-queue.md missing")
            return 1
        q = QUEUE.read_text(encoding="utf-8", errors="replace")

        # The queue names its items in prose ("Deutsche Bank - Early Careers Info Session"),
        # so neither the slug nor the role-file path is reliably present in it. Substring-
        # matching slugs produced FOUR false FAILs on 2026-09-08 against a queue that was
        # actually correct. A check that guesses is worse than no check, so the queue must
        # DECLARE what it covers, in a fenced block:
        #
        #     ```queue-manifest
        #     deutsche-bank-virtual-insight-series
        #     anthropic-claude-builder-club
        #     ```
        m = re.search(r"```queue-manifest\s*\n(.*?)```", q, re.S)
        if not m:
            print("\nFAIL: apply-queue.md has no ```queue-manifest``` block.")
            print("      Without it this check cannot tell a missing role from a differently")
            print("      worded heading. Add the block, one role slug per line.")
            return 1

        declared = [l.strip() for l in m.group(1).splitlines()
                    if l.strip() and not l.strip().startswith("#")]
        expected = [r["_slug"] for r in hits[:5]]
        known = {r["_slug"] for r in roles}

        rc = 0
        missing = [s for s in expected if s not in declared]
        if missing:
            print("\nFAIL: qualifying roles absent from the queue manifest:")
            for x in missing:
                print(f"  - {x}")
            rc = 1
        ghosts = [s for s in declared if s not in known]
        if ghosts:
            print("\nFAIL: queue manifest names slugs with no role file:")
            for x in ghosts:
                print(f"  - {x}")
            rc = 1
        stale = [s for s in declared if s in known and s not in expected]
        if stale:
            print("\nWARN: queue carries roles outside the top-5 query result:")
            for x in stale:
                r = next(r for r in roles if r["_slug"] == x)
                print(f"  - {x}  ({why_excluded(r) or 'qualifies but ranks lower'})")
        if declared[:5] != expected:
            print("\nWARN: manifest order differs from close-date order.")
            print(f"  query:    {expected}")
            print(f"  manifest: {declared[:5]}")

        # A past revisit date is a FAIL, not a warning. It means a pass made a promise to
        # re-check on a date, the date arrived, and nobody looked. Goldman cost a week that
        # way; Contrary cost fifteen days. Clearing it is cheap -- open the file, re-verify,
        # and either action it or move the date forward with a reason in the ## Log.
        if od:
            print(f"\nFAIL: {len(od)} role(s) carry a revisit date that has already passed:")
            for r in od:
                print(f"  - {r['_slug']}  (due {r['_revisit']}, "
                      f"{(TODAY - r['_revisit']).days}d overdue, score {r['_score']})")
            rc = 1

        # les-00007: a duration frozen into a packet body at drafting time is WRONG on every
        # later day, and it sits next to a countdown table that is always right. Two numbers
        # disagree and the reader has no way to tell which decayed. The fix was to delete
        # durations from packet bodies entirely and keep the single computed figure in the
        # table. That fix was applied by HAND on 09-17 and re-applied by HAND on 09-19, which
        # is not a fix -- it is a chore someone will eventually skip. Three lines, mechanical.
        DURATION = re.compile(
            r"(?i)(?<!\w)(\d+\s*(?:days?|hours?|weeks?)\s*(?:left|remaining|out|to go)"
            r"|TONIGHT|~\s*\d+\s*(?:HOURS?|DAYS?)|closes in \d+)")
        body = q.split("```", 2)[-1] if "```" in q else q
        table_end = body.find("\n# 1. ")
        packets = body[table_end:] if table_end > 0 else body
        decayed = sorted(set(m.group(0).strip() for m in DURATION.finditer(packets)))
        if decayed:
            print(f"\nFAIL: {len(decayed)} decaying duration string(s) below the countdown table.")
            print("  A packet body states the close DATE. The single time-remaining figure")
            print("  belongs in the countdown table and nowhere else (les-00007).")
            for x in decayed[:12]:
                print(f"  - {x!r}")
            rc = 1

        # S&T-only insight rule (2026-10-11). An untagged insight program, or a dropped one
        # still sitting at open/watch, is a FAIL: the queue can only be right if the board is.
        tv = track_gate.violations(roles)
        if tv:
            print(f"\nFAIL: {len(tv)} track-gate violation(s) (S&T-only insight rule, ROLE-SPEC 'Track gate'):")
            for slug, msg in tv:
                print(f"  - {slug}: {msg}")
            rc = 1
        blocked_in_manifest = [s for s in declared if s in known
                               and track_gate.blocked(next(r for r in roles if r["_slug"] == s))]
        if blocked_in_manifest:
            print("\nFAIL: the queue manifest carries insight programs the track gate blocks:")
            for x in blocked_in_manifest:
                print(f"  - {x}")
            rc = 1

        # NY-only seat rule + insight pay exemption (2026-10-16). Same shape as the track gate:
        # an untagged live role, an out-of-NYC seat still live, or a mistagged seat is a FAIL.
        sv = seat_gate.violations(roles)
        if sv:
            print(f"\nFAIL: {len(sv)} seat-gate violation(s) (NY-only rule, ROLE-SPEC 'Seat gate'):")
            for slug, msg in sv:
                print(f"  - {slug}: {msg}")
            rc = 1
        seat_blocked = [s for s in declared if s in known
                        and seat_gate.blocked(next(r for r in roles if r["_slug"] == s))]
        if seat_blocked:
            print("\nFAIL: the queue manifest carries roles the seat gate blocks:")
            for x in seat_blocked:
                print(f"  - {x}")
            rc = 1

        if rc == 0:
            print("\nPASS: queue manifest matches the top-5 query result.")
            print("      No decaying duration strings in any packet body.")
        return rc
    return 0


if __name__ == "__main__":
    sys.exit(main())
