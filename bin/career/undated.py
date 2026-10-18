#!/usr/bin/env python3
"""
undated.py - THE SECOND SURFACE. Rank and render the undated qualifiers.

Class C. No model, no keys, no network. Deterministic: same board in, same bytes out.

------------------------------------------------------------------------------------
WHY THIS EXISTS - and it is not a visibility complaint, it is a measured loss.
------------------------------------------------------------------------------------
`queue_query.py` builds apply-queue.md from:

    status == open  AND  closes parses as a date  AND  score >= 70,  sorted by closes asc

That sort is the whole point of the action file - Kenneth works the thing that dies
soonest. But it has a structural blind spot that no amount of care inside it can fix:

    A ROLE WITH NO PUBLISHED CLOSE DATE CAN NEVER BE RANKED, SO IT IS NEVER SURFACED,
    SO IT IS NEVER SUBMITTED - HOWEVER HIGH IT SCORES.

queue_query.py has printed these to STDOUT since 2026-09-08. Nobody reads stdout. They
were never rendered into the file Kenneth actually opens. The cost, measured:

  - 2026-09-21  Houlihan Lokey, Portfolio Valuation Research Intern (R3535), score 87 -
                the highest-scoring undated role on the board - vanished from HL's own
                Campus board. Finished packet. Never surfaced. Never submitted.
  - 2026-09-21  Optiver, Quantitative Intern Summer 2027, score 80 - 404 on both US
                cities. Finished packet. Never surfaced. Never submitted.

Both were undated. Both were invisible for the same reason. "Build the second surface"
sat on the next-pass list for EIGHT consecutive passes while that happened.

------------------------------------------------------------------------------------
THE RANKING, AND WHY IT IS NOT JUST SCORE
------------------------------------------------------------------------------------
A dated role is ranked by urgency, because its deadline IS its urgency. An undated role
has no deadline, so the naive move is to rank by score alone. That is wrong, and Houlihan
Lokey is the proof: it was the top-scoring undated role on the board and ranking by score
alone would still not have told anyone it was about to disappear.

An undated role's urgency is DECAY RISK: an unannounced close, with no warning, at any
time. The only observable proxy for decay risk is how long it has been since a pass last
put eyes on the employer's own page. So:

    rank = (score DESC, days_since_last_verified DESC)

and every row carries `stale` - the age of the last first-party touch - as a first-class
column, not a footnote. A 91 verified yesterday is genuinely less urgent than an 87 that
nobody has looked at in three weeks, and the sort says so.

`days_since_last_verified` is read from the LATEST ISO date in the role file's `## Log`
section, which is where every pass records what it did. Falling back to `sourced:` when
a file has no dated log line. Nothing is inferred and nothing is fetched - this script
reports what the board already knows about itself.

------------------------------------------------------------------------------------
THE CAP IS NOT VIOLATED. THAT IS THE POINT.
------------------------------------------------------------------------------------
This surface renders BELOW the five dated items, in its own section, between the markers

    <!-- UNDATED-SURFACE:START -->   ...   <!-- UNDATED-SURFACE:END -->

It does not compete for a queue slot and it never adds a sixth live item. The 5-item cap
exists because a long list reads as a project, not a task (the extro failure: 23 drafted,
0 sent). An undated role was never competing for that cap - it was falling out of the
file entirely. Those are different problems and this fixes only the second one.

Rows carry a packet pointer, not an inline packet: the five dated items stay the thing
he does today, and this stays the thing he can reach for when a slot clears.

USAGE
    python bin/career/undated.py             # print the ranked table
    python bin/career/undated.py --render    # ALSO write it into apply-queue.md
    python bin/career/undated.py --check     # exit 1 if apply-queue.md's block is stale
"""
import sys
import re
import datetime
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import track_gate  # noqa: E402  (S&T-only insight rule, 2026-10-11)
import seat_gate   # noqa: E402  (NY-only seat + insight pay exemption, 2026-10-16)

ROOT = pathlib.Path(__file__).resolve().parents[2]
ROLES = ROOT / "areas" / "career" / "roles"
QUEUE = ROOT / "areas" / "career" / "apply-queue.md"
TODAY = datetime.date.today()

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ISO_ANY = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")

START = "<!-- UNDATED-SURFACE:START -->"
END = "<!-- UNDATED-SURFACE:END -->"

# A `## Packet` heading is NOT evidence of a packet. Two role files on 2026-09-22 carried
# a `## Packet` section whose entire body was a paragraph explaining why no packet was
# written - and `drafts.py`, which keys off the heading, exported both as finished review
# drafts and counted them in "35 live roles have a packet". Cursor Ambassadors (score 77)
# was counted as packeted for fifteen days while containing no application material at all.
# The frontmatter `packet:` field is the authoritative answer and this script uses only it.
PACKET_OK = ("drafted",)

STALE_WARN = 7      # days since last first-party touch before a row is flagged
STALE_HARD = 14     # days before it is called out as a decay risk in its own right


def parse_frontmatter(path):
    """Minimal frontmatter reader - deliberately lenient, same contract as queue_query.py.

    A strict YAML parser throws on the unquoted colons that live in score_note and
    class_years, and a throw here would silently drop a role from this surface, which is
    the exact failure class this script was built to end. Never fatal.
    """
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    out = {}
    for line in text[3:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t", "-")):
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if not m:
            continue
        val = m.group(2).strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
            val = val[1:-1]
        out[m.group(1)] = val
    return out, text[end:]


def last_verified(fm, body):
    """The most recent ISO date in the `## Log` section = when a pass last touched this.

    Not a claim that the employer's page was fetched on that date - it is a claim that a
    pass opened the file and wrote down what it found, which is the strongest signal the
    board holds about itself without going to the network. Falls back to `sourced:`.
    """
    m = re.search(r"^## Log\s*$(.*)", body, re.M | re.S)
    dates = []
    if m:
        for d in ISO_ANY.findall(m.group(1)):
            try:
                dates.append(datetime.date.fromisoformat(d))
            except ValueError:
                pass
    # Guard against a typo'd future date making a stale role look fresh.
    dates = [d for d in dates if d <= TODAY]
    if dates:
        return max(dates)
    s = str(fm.get("sourced", "")).strip()
    if DATE_RE.match(s):
        try:
            return datetime.date.fromisoformat(s)
        except ValueError:
            pass
    return None


def load():
    """Every open, >=70, UNPARSEABLE-close-date role.

    The predicate is `closes does not parse as a date` - never a match against the
    spelling of a sentinel. queue_query.py lost twelve roles on 2026-09-10 by matching the
    literal string `rolling` while empty-string closes matched nothing at all. Test the
    parse, never the spelling.
    """
    rows = []
    for p in sorted(ROLES.glob("*.md")):
        fm, body = parse_frontmatter(p)
        if not fm:
            continue
        if str(fm.get("status", "")).strip() != "open":
            continue
        try:
            score = int(str(fm.get("score", "")).strip() or -1)
        except ValueError:
            score = -1
        if score < 70:
            continue
        if DATE_RE.match(str(fm.get("closes", "")).strip()):
            continue                      # dated -> queue_query.py owns it
        if track_gate.blocked(dict(fm, _slug=p.stem)):
            continue                      # S&T-only insight rule 2026-10-11; score never overrides it
        if seat_gate.blocked(dict(fm, _slug=p.stem)):
            continue                      # NY-only seat rule 2026-10-16; score never overrides it
        lv = last_verified(fm, body)
        rows.append({
            "slug": p.stem,
            "employer": fm.get("employer", "?"),
            "role": fm.get("role", "?"),
            "lane": fm.get("lane", "?"),
            "score": score,
            "closes": str(fm.get("closes", "")).strip() or "(empty)",
            "packet": str(fm.get("packet", "none")).strip(),
            "cv": fm.get("cv_variant", "") or "-",
            "apply_url": fm.get("apply_url", ""),
            "last_verified": lv,
            "stale": (TODAY - lv).days if lv else None,
        })
    # score DESC, then staleness DESC. See the module docstring: score alone would not
    # have saved Houlihan Lokey, which was the top-scoring undated role when it died.
    rows.sort(key=lambda r: (-r["score"], -(r["stale"] if r["stale"] is not None else 9999)))
    return rows


def render_block(rows):
    L = []
    A = L.append
    A(START)
    A("")
    A("# THE UNDATED QUALIFIERS — %d roles the deadline sort CANNOT see" % len(rows))
    A("")
    A("*Generated by `bin/career/undated.py` (Class C, deterministic, $0) — %s.*" % TODAY)
    A("")
    A("**These are NOT queue items and they do not count against the cap of five.** Every row is")
    A("`status: open`, scores **≥70**, and publishes **no close date**, so `queue_query.py` — which")
    A("sorts by deadline — can never rank one. They were printed to stdout and rendered nowhere.")
    A("")
    A("> **What that cost, measured:** Houlihan Lokey R3535 (**87**, the highest-scoring undated")
    A("> role on this board) and Optiver Quantitative Intern (**80**) both died unsurfaced in the")
    A("> week of 2026-09-21. Both had finished packets. Neither was ever ranked, because neither")
    A("> had a date. This block is the fix.")
    A("")
    A("**Ranked by score, then by staleness** — an undated role's only real urgency is *decay")
    A("risk*: it can close with no announcement. `stale` is days since a pass last opened the file")
    A("and wrote down what it found. **A high score nobody has looked at in three weeks is the")
    A("dangerous row**, and the sort says so.")
    A("")
    A("| # | Score | Stale | Employer — role | Lane | Closes | Packet | Resume |")
    A("|---|---|---|---|---|---|---|---|")
    for i, r in enumerate(rows, 1):
        if r["stale"] is None:
            st = "**?**"
        elif r["stale"] >= STALE_HARD:
            st = "**%dd ⚠**" % r["stale"]
        elif r["stale"] >= STALE_WARN:
            st = "%dd" % r["stale"]
        else:
            st = "%dd" % r["stale"]
        title = ("%s — %s" % (r["employer"], r["role"]))
        if len(title) > 78:
            title = title[:77] + "…"
        title = title.replace("|", "\\|")
        pk = "✅ ready" if r["packet"] in PACKET_OK else "**none**"
        A("| %d | **%d** | %s | %s | `%s` | %s | %s | %s |"
          % (i, r["score"], st, title, r["lane"], r["closes"], pk, r["cv"]))
    A("")
    hard = [r for r in rows if r["stale"] is not None and r["stale"] >= STALE_HARD]
    if hard:
        A("**%d row(s) have not been re-verified in %d+ days.** That is the Houlihan Lokey shape —"
          % (len(hard), STALE_HARD))
        A("a good role, a finished packet, and nobody checking whether the page still exists:")
        A("")
        for r in hard:
            A("- **%s** (%d, %dd stale) — `areas/career/roles/%s.md`"
              % (r["employer"], r["score"], r["stale"], r["slug"]))
        A("")
    nopk = [r for r in rows if r["packet"] not in PACKET_OK]
    if nopk:
        A("**%d row(s) score ≥70 and carry NO packet:** %s. A `## Packet` heading is not a packet —"
          % (len(nopk), ", ".join("`%s`" % r["slug"] for r in nopk)))
        A("the `packet:` field is what this reads.")
        A("")
    A("**How to use this block.** Work the five dated items first — they expire. When a slot clears,")
    A("pull the top row here whose packet reads `✅ ready`; its full packet is in its role file and")
    A("its review draft is at `areas/career/drafts/<slug>.md`. **Nothing here is inlined on purpose:**")
    A("the five dated packets stay inline because they are today's work, and reproducing eighteen more")
    A("would turn the action file back into the wall of text that produced 0 sent from 23 drafted.")
    A("")
    A(END)
    return "\n".join(L)


def write_into_queue(block):
    if not QUEUE.exists():
        print("FAIL: apply-queue.md missing")
        return 1
    q = QUEUE.read_text(encoding="utf-8", errors="replace")
    if START in q and END in q:
        pre = q[:q.index(START)]
        post = q[q.index(END) + len(END):]
        new = pre + block + post
    else:
        new = q.rstrip("\n") + "\n\n---\n\n" + block + "\n"
    if new == q:
        print("UNDATED: apply-queue.md already current, no write.")
        return 0
    QUEUE.write_text(new, encoding="utf-8")
    print("UNDATED: wrote block into %s" % QUEUE)
    return 0


def main():
    # The rendered block is UTF-8 (em dashes, >=, the check/warn glyphs). Windows consoles
    # default to cp1252 and raise UnicodeEncodeError on print() - which would make this
    # script look broken while the file it writes is perfectly fine.
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    args = set(sys.argv[1:])
    rows = load()
    block = render_block(rows)

    if "--check" in args:
        if not QUEUE.exists():
            print("FAIL: apply-queue.md missing")
            return 1
        q = QUEUE.read_text(encoding="utf-8", errors="replace")
        if START not in q or END not in q:
            print("FAIL: apply-queue.md carries no undated-qualifier block.")
            print("      %d open role(s) scoring >=70 with no close date are invisible to Kenneth."
                  % len(rows))
            print("      Run: python bin/career/undated.py --render")
            return 1
        cur = q[q.index(START):q.index(END) + len(END)]
        if cur.strip() != block.strip():
            print("FAIL: the undated block in apply-queue.md is stale vs the role files.")
            print("      Run: python bin/career/undated.py --render")
            return 1
        print("PASS: undated block matches the board (%d role(s))." % len(rows))
        return 0

    print(block)
    if "--render" in args:
        print()
        return write_into_queue(block)
    return 0


if __name__ == "__main__":
    sys.exit(main())
