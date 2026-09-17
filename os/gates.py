"""gates.py -- the loop gates, as typed rows instead of prose.

Fourth instrument in the OS layer, sibling to registry.py, health.py and
afferent.py.

  registry.py   who is SUPPOSED to be doing what      (reads the manifests)
  health.py     who ACTUALLY did it, and what it cost (reads the usage log)
  afferent.py   whether anything CAME BACK            (reads the outcome stores)
  gates.py      whether the GATE HELD                 (reads .loops/)

WHY THIS EXISTS. `.loops/` holds one directory per loop run and, inside it, one
`gate-<check>.log` per gate command. The harness knows the exit code -- it
branches on `$LASTEXITCODE` -- and then throws it away: the only surviving
record is whatever prose the gate script happened to print, in a UTF-16 file,
parsed by nothing. os/AFFERENT.md calls this the cheapest afferent channel in
the repo, because a build gate passing or failing is external reality and it is
already produced on every run, for free.

WHAT A GATE ACTUALLY MEASURES IS NOT UNIFORM, and this is the whole reason the
parser is more than a grep. Four dialects, three different things measured:

    stark   SMOKE GATE: GO   (all loopable code green)      <- reality
    aston   eval-gate: PASS - score=83.2/82 [hook=78 ...]   <- an LLM's opinion
    extro   people=339/20 draftsToday=0/2                   <- our own output
    dyno    106 verified-dialable / target 100 [OK]         <- our own output

Only the first is a fact about the world. The second is a proxy: an LLM grading
an LLM, which measures consistency against a rubric and can never tell you a
post landed. The last two threshold on PRODUCTION -- they ask "did we make
enough", which is the efferent side, and a fleet gated on volume runs green
forever and learns nothing.

So every row carries `kind`, and only `kind=build` is written as an outcome
label. A volume gate's verdict is recorded in full and deliberately NOT given a
`status: measured` -- filing "we drafted two things today" as ground truth is
the precise error os/afferent.py exists to make visible.

  kind=build   -> outcome_source=gate-result       EXTERNAL in afferent.py
  kind=judge   -> outcome_source=judge-rubric      PROXY in afferent.py
  kind=volume  -> outcome_source=volume-threshold  not a label at all

IF YOU EVER POINT A REFLECTOR AT THIS STORE, FILTER ON `outcome_source` FIRST.
`bin/loops/reflect-gt.ps1` reads `outcome_value` and knows nothing about
provenance, and a `[GT]` lesson is defined by CLAUDE.md as coming from a real
outcome and OVERRIDING any conflicting judge-taste lesson. Hand it this store
unfiltered and the judge rows get laundered into ground truth, which inverts the
one distinction the whole layer is for. Nothing wires it today: `reflect-all.ps1`
carries a hardcoded lane list and `gates` is not in it.

TWO SOURCES OF TRUTH, IN PRIORITY ORDER. From 2026-09-17 `agent-loop.ps1`
writes `gate.jsonl` into each run directory with the real exit code per check,
plus a normalized `GATE-VERDICT ...` line at the foot of each gate log. Where
that file exists it wins, because an exit code is a fact and prose is an
inference. For the runs that predate it, the dialect table below is the only
evidence there is, and anything it cannot read is reported as UNCLASSIFIED
rather than guessed -- a gate whose verdict we cannot read is a finding, not a
zero.

Class C: no model, no key, no network, no cost.

Usage:
  python os/gates.py                 # rollup by agent/check, 30-day window
  python os/gates.py --days 90
  python os/gates.py --runs          # one line per run per check
  python os/gates.py --unclassified  # only the runs no dialect could read
  python os/gates.py --write         # materialize the typed store
  python os/gates.py --strict        # exit 1 if any run is unclassified
  python os/gates.py --root C:\\code\\my-product   # a loop that ran elsewhere
"""
import argparse
import datetime
import glob
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import health  # noqa: E402
import registry as reg  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date.today()
STORE = os.path.join(ROOT, "areas", "learning", "gates", "performance.jsonl")

# The provenance token each kind is written under. These strings are matched
# verbatim against the tables at the top of os/afferent.py -- `gate-result` is
# in its EXTERNAL set and `judge-rubric` is in its PROXY set. Do not invent a
# synonym here; a source it does not recognise falls through as a proxy, which
# would quietly file a build gate as somebody's opinion.
KIND_SOURCE = {
    "build": "gate-result",
    "judge": "judge-rubric",
    "volume": "volume-threshold",
}

# What each kind is: printed in the footer so the distinction survives contact
# with a reader in a hurry.
KIND_MEANS = {
    "build": "reality -- a command exited 0 or it did not",
    "judge": "proxy -- an LLM scored an LLM against a rubric",
    "volume": "efferent -- a count of our own output against a floor",
}


# ---------------------------------------------------------------------------
# Reading the logs. PowerShell 5.1's `*>` redirection writes UTF-16LE, usually
# with a BOM and sometimes without; a few logs are UTF-8 because the gate wrote
# them itself. Guess per file rather than assuming, because a wrong guess here
# reads as an empty log, and an empty log reads as "this gate never ran".
# ---------------------------------------------------------------------------
def read_log(path):
    try:
        with open(path, "rb") as fh:
            b = fh.read()
    except IOError:
        return ""
    if b[:2] == b"\xff\xfe":
        return b[2:].decode("utf-16-le", errors="replace")
    if b[:2] == b"\xfe\xff":
        return b[2:].decode("utf-16-be", errors="replace")
    if b[:3] == b"\xef\xbb\xbf":
        return b[3:].decode("utf-8", errors="replace")
    if b.count(b"\x00") > len(b) // 4:
        return b.decode("utf-16-le", errors="replace")
    return b.decode("utf-8", errors="replace")


# ---------------------------------------------------------------------------
# The dialect table. One entry per verdict format actually found in .loops/.
#
# Each reader takes the matched line plus the full line list and returns a dict
# of row fields, or None to decline. The LAST line in the file that any reader
# accepts is the verdict -- gates print their verdict at the end, then sometimes
# keep talking (stark's smoke gate appends a "route this to Ultron" note,
# propsignal appends a deferred-tests note), so "last line of the file" is
# wrong and "last line a reader recognises" is right.
# ---------------------------------------------------------------------------
RE_EVAL_SCORED = re.compile(
    r"^eval-gate:\s+(PASS|BELOW BAR)\s+-\s+score=([0-9]+(?:\.[0-9]+)?)/([0-9]+)\s+\[([^\]]*)\]")
RE_EVAL_FAIL = re.compile(r"^eval-gate:\s+FAIL\s+-\s+(.*)$")
RE_SMOKE = re.compile(r"^SMOKE GATE:\s+(GO|NO-GO)\b")
RE_GATE_COLOR = re.compile(r"^GATE (GREEN|RED)\b")
RE_NAMED_SMOKE = re.compile(r"^([a-z0-9][a-z0-9-]*)-smoke:\s+(.+)$")
RE_STUDIO = re.compile(r"^studio-engine:\s+(OK|SHORT)\b")
RE_CONTENT_DROP = re.compile(
    r"^content-drop\[([a-z0-9-]+)\]:\s+(\d+)\s+reels\s+\(<=\s*(\d+)d\)\s+/\s+min\s+(\d+)\s+\[(OK|SHORT)\]")
RE_PIPELINE_FULL = re.compile(r"^auctus-pipeline-full:\s+(OK|SHORT)\b")
RE_PIPELINE_ONE = re.compile(r"^(auctus-pipeline|auctus-drafts):\s+(.*?)\[(OK|SHORT)\]\s*$")
RE_PEOPLE = re.compile(r"^people=(\d+)/(\d+)\b.*?draftsToday=(\d+)/(\d+)")
RE_ROLES = re.compile(r"^roles=(\d+)/(\d+)\s+livePackets=(\d+)/(\d+)")
RE_SHORT = re.compile(r"^SHORT:\s")
# The normalized line agent-loop.ps1 appends from 2026-09-17. It is NOT a
# dialect: it carries the exit code, so it is treated exactly like gate.jsonl --
# authoritative for the result, silent about what the gate measures unless the
# loop config declared a kind. The prose below it still supplies kind and score.
RE_NORMALIZED = re.compile(r"^GATE-VERDICT\s+(.*)$")


def _dims(blob):
    """`hook=78 specificity=92 ...` -> ordered name:score pairs, no spaces."""
    out = []
    for part in blob.split():
        if "=" not in part:
            continue
        name, _, val = part.partition("=")
        val = val.strip()
        if name and re.match(r"^\d+(\.\d+)?$", val):
            out.append("%s:%s" % (name, val))
    return ",".join(out)


def normalized_of(text):
    """The harness's own GATE-VERDICT line -> the same shape as a gate.jsonl row.

    Last one wins: the gate re-runs every iteration into the same log, and the
    final iteration is the one that decided the loop.
    """
    out = None
    for line in text.splitlines():
        line = line.strip()
        m = RE_NORMALIZED.match(line)
        if not m:
            continue
        kv = dict(re.findall(r"(\w+)=(\S+)", m.group(1)))
        if "exit" not in kv:
            continue
        row = {"exit": kv["exit"], "check": kv.get("check"),
               "iter": kv.get("iter")}
        kind = (kv.get("kind") or "").lower()
        if kind and kind in KIND_SOURCE:
            row["kind"] = kind
        out = row
    return out


def classify(line, lines, idx):
    """One log line -> the verdict it encodes, or None. Pure, no I/O."""
    if line.startswith("GATE-VERDICT "):
        return None

    m = RE_EVAL_SCORED.match(line)
    if m:
        return {"dialect": "eval-gate", "kind": "judge",
                "result": "pass" if m.group(1) == "PASS" else "fail",
                "score": float(m.group(2)), "threshold": int(m.group(3)),
                "dims": _dims(m.group(4))}

    m = RE_EVAL_FAIL.match(line)
    if m:
        # The gate failed before it ever got a score -- stale artifact, judge
        # error, spend limit. That is a fact about the harness, not a judgment
        # about the artifact, so it gets a result and NO outcome label.
        return {"dialect": "eval-gate", "kind": "judge", "result": "fail",
                "scored": False, "reason": m.group(1).strip()[:120]}

    m = RE_SMOKE.match(line)
    if m:
        return {"dialect": "smoke-gate", "kind": "build",
                "result": "pass" if m.group(1) == "GO" else "fail"}

    m = RE_GATE_COLOR.match(line)
    if m:
        return {"dialect": "gate-color", "kind": "build",
                "result": "pass" if m.group(1) == "GREEN" else "fail"}

    m = RE_STUDIO.match(line)
    if m:
        return {"dialect": "studio-engine", "kind": "build",
                "result": "pass" if m.group(1) == "OK" else "fail"}

    m = RE_NAMED_SMOKE.match(line)
    if m:
        rest = m.group(2).strip()
        return {"dialect": "named-smoke", "kind": "build",
                "result": "pass" if rest.startswith("OK") else "fail"}

    m = RE_CONTENT_DROP.match(line)
    if m:
        return {"dialect": "content-drop", "kind": "volume",
                "result": "pass" if m.group(5) == "OK" else "fail",
                "counts": "reels:%s/%s" % (m.group(2), m.group(4))}

    m = RE_PIPELINE_FULL.match(line)
    if m:
        return {"dialect": "auctus-pipeline-full", "kind": "volume",
                "result": "pass" if m.group(1) == "OK" else "fail"}

    m = RE_PIPELINE_ONE.match(line)
    if m:
        return {"dialect": m.group(1), "kind": "volume",
                "result": "pass" if m.group(3) == "OK" else "fail"}

    # extro and hunter print their metrics, then print one `SHORT: ...` line per
    # failed floor and exit 1. The metric line alone does not say pass or fail;
    # what follows it does.
    m = RE_PEOPLE.match(line)
    if m:
        short = [l for l in lines[idx + 1:] if RE_SHORT.match(l)]
        return {"dialect": "network-outreach", "kind": "volume",
                "result": "fail" if short else "pass",
                "counts": "people:%s/%s,drafts:%s/%s"
                          % (m.group(1), m.group(2), m.group(3), m.group(4)),
                "reason": short[0][:120] if short else ""}

    m = RE_ROLES.match(line)
    if m:
        short = [l for l in lines[idx + 1:] if RE_SHORT.match(l)]
        return {"dialect": "career-pipeline", "kind": "volume",
                "result": "fail" if short else "pass",
                "counts": "roles:%s/%s,packets:%s/%s"
                          % (m.group(1), m.group(2), m.group(3), m.group(4)),
                "reason": short[0][:120] if short else ""}

    return None


def verdict_of(text):
    """The last recognised verdict in a gate log, with the line that proved it."""
    lines = [l.rstrip() for l in text.splitlines()]
    for i in range(len(lines) - 1, -1, -1):
        line = lines[i].strip()
        if not line:
            continue
        got = classify(line, lines, i)
        if got:
            got["evidence"] = line[:200]
            return got
    return None


# ---------------------------------------------------------------------------
# A run directory -> rows.
# ---------------------------------------------------------------------------
RUN_ID = re.compile(r"^(\d{8})-(\d{6})$")


def run_stamp(run_id):
    m = RUN_ID.match(run_id)
    if not m:
        return None, None
    d, t = m.group(1), m.group(2)
    try:
        date = datetime.date(int(d[:4]), int(d[4:6]), int(d[6:8]))
    except ValueError:
        return None, None
    return date, "%s-%s-%sT%s:%s:%s" % (d[:4], d[4:6], d[6:8], t[:2], t[2:4], t[4:6])


def read_gate_jsonl(run_dir):
    """The authoritative exit codes, when the harness wrote them. `check` ->
    the LAST row for that check, because the gate re-runs every iteration and
    the final iteration is the one that decided the loop."""
    path = os.path.join(run_dir, "gate.jsonl")
    out = {}
    if not os.path.isfile(path):
        return out
    with io.open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if row.get("check") is not None:
                out[str(row["check"])] = row
    return out


def collect(a2os, roots=None):
    """Every run directory under every root's `.loops/`.

    MORE THAN ONE ROOT IS NOT AN EDGE CASE. agent-loop.ps1 writes
    `<ProjectDir>/.loops/<agent>/<runId>`, and ProjectDir is the TARGET repo --
    so the moment a build loop runs against a product repo rather than against
    JARVIS, its gate runs land outside this tree and an instrument that only
    globs the repo it lives in reports them as never having happened. That is
    already true of one historical run in Downloads/auctus-content-loop, and it
    is what would happen to `ultron.loop.json` the first time it fires.
    """
    rows = []
    roots = roots or [ROOT]
    pairs = []
    for root in roots:
        repo = os.path.basename(os.path.abspath(root.rstrip("\\/"))) or root
        for run_dir in sorted(glob.glob(os.path.join(root, ".loops", "*", "*"))):
            pairs.append((repo, root, run_dir))
    for repo, root, run_dir in pairs:
        if not os.path.isdir(run_dir):
            continue
        run_id = os.path.basename(run_dir)
        agent = os.path.basename(os.path.dirname(run_dir))
        date, ts = run_stamp(run_id)
        if date is None:
            continue
        authoritative = read_gate_jsonl(run_dir)
        logs = sorted(glob.glob(os.path.join(run_dir, "gate-*.log")))
        if not logs and not authoritative:
            continue
        seen = set()
        for log in logs:
            check = os.path.basename(log)[len("gate-"):-len(".log")]
            seen.add(check)
            text = read_log(log)
            # gate.jsonl beats the normalized line beats the prose.
            hard = authoritative.get(check) or normalized_of(text)
            rows.append(build_row(agent, run_id, check, date, ts,
                                  text, hard, rel(log), a2os, repo))
        # A check the harness recorded but whose log is gone still happened.
        for check, hard in authoritative.items():
            if check in seen:
                continue
            rows.append(build_row(agent, run_id, check, date, ts, "", hard,
                                  rel(os.path.join(run_dir, "gate.jsonl")),
                                  a2os, repo))
    rows.sort(key=lambda r: (r["decided"], r["repo"], r["run"], r["check"]))
    return rows


def rel(p):
    return p.replace(os.sep, "/").replace(ROOT.replace(os.sep, "/") + "/", "")


def build_row(agent, run_id, check, date, ts, text, hard, log_rel, a2os,
              repo="JARVIS"):
    got = verdict_of(text) if text else None
    row = {
        "decided": date.isoformat(),
        "ts": ts,
        "run": "%s/%s" % (agent, run_id),
        "repo": repo,
        "agent": agent,
        "check": check,
        "os": a2os.get(check) or a2os.get(agent) or "unmapped",
        "log": log_rel,
        # bin/loops/gt-status.ps1 nags on any row it thinks Kenneth owes an
        # answer for, and defaults to that when the field is absent. Nobody
        # hand-resolves a gate verdict -- the harness resolves it at run time,
        # which is what `auto` means there. Without this, 128 volume and
        # unreadable rows would sit permanently in the "outcome overdue" list
        # and bury the one line he can actually act on.
        "resolver": "auto",
    }
    if got:
        row["kind"] = got["kind"]
        row["dialect"] = got["dialect"]
        row["result"] = got["result"]
        row["evidence"] = got.get("evidence", "")
        row["source"] = "prose"
        for k in ("score", "threshold", "dims", "counts", "reason"):
            if got.get(k) not in (None, ""):
                row[k] = got[k]
        if got.get("scored") is False:
            row["scored"] = False
    else:
        row["kind"] = "unknown"
        row["dialect"] = "unrecognised"
        row["result"] = "unknown"
        row["evidence"] = ""
        row["source"] = "none"

    # An exit code beats an inference about an exit code.
    if hard is not None and hard.get("exit") is not None:
        try:
            code = int(hard["exit"])
        except (TypeError, ValueError):
            code = None
        if code is not None:
            row["exit"] = code
            row["result"] = "pass" if code == 0 else "fail"
            row["source"] = "exitcode"
            if row["kind"] == "unknown" and hard.get("kind"):
                row["kind"] = str(hard["kind"])
                row["dialect"] = "normalized"

    row.update(label(row))
    return row


def label(row):
    """Outcome fields. THE ONLY PLACE a gate run becomes a training label.

    Three rules, and the second two are the point of the file:
      * a build gate that produced a result is external truth -> measured
      * a judge score is a proxy -> measured, but never external
      * a volume threshold is our own output -> recorded, never labelled
    """
    kind = row["kind"]
    result = row["result"]
    if kind == "volume":
        # Deliberately no `status: measured`. os/afferent.py skips a row without
        # it before it ever looks at outcome_value, which is exactly right: this
        # is a decision row, not an outcome.
        return {"status": "efferent", "outcome_source": KIND_SOURCE["volume"]}
    if result not in ("pass", "fail"):
        return {"status": "unparsed"}
    if kind == "judge":
        if row.get("scored") is False:
            # Failed before scoring: no judgment was formed, so no label.
            return {"status": "unparsed", "outcome_source": KIND_SOURCE["judge"]}
        return {"status": "measured", "outcome_source": KIND_SOURCE["judge"],
                "outcome_value": 1 if result == "pass" else 0}
    if kind == "build":
        return {"status": "measured", "outcome_source": KIND_SOURCE["build"],
                "outcome_value": 1 if result == "pass" else 0}
    return {"status": "unparsed"}


# ---------------------------------------------------------------------------
# Writing the store.
# ---------------------------------------------------------------------------
def write_store(rows, path=STORE):
    """Full rewrite, deterministic order. The parser is the ONLY writer of this
    file, so a rewrite cannot lose a row another process appended -- and a
    deterministic order means re-running it produces no diff when nothing
    changed, which is what makes it safe on the auto-commit hook."""
    d = os.path.dirname(path)
    if d and not os.path.isdir(d):
        os.makedirs(d)
    # BOM-less UTF-8, LF. Every jsonl reader in this repo opens with
    # encoding="utf-8" and a BOM makes the first line unparseable --
    # memory/project_deals_bom_verified_wipe.md is that bug, already paid for.
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, sort_keys=True, ensure_ascii=True) + "\n")
    return len(rows)


# ---------------------------------------------------------------------------
# Reporting.
# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--runs", action="store_true")
    ap.add_argument("--unclassified", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--root", action="append", metavar="DIR",
                    help="an extra repo whose .loops/ to read; repeatable. A "
                         "build loop writes into its TARGET repo, so a loop "
                         "pointed at a product repo is invisible without this.")
    args = ap.parse_args()
    cutoff = TODAY - datetime.timedelta(days=args.days)

    roots = [ROOT] + [r for r in (args.root or []) if os.path.isdir(r)]
    missing = [r for r in (args.root or []) if not os.path.isdir(r)]
    a2os = health.agent_to_os(reg.load_all())
    rows = collect(a2os, roots)
    win = [r for r in rows if r["decided"] >= cutoff.isoformat()]

    print()
    print("  GATES -- did the gate hold?   %d runs on record, %d in the last %d days"
          % (len(rows), len(win), args.days))
    if len(roots) > 1:
        print("  roots: %s" % ", ".join(os.path.basename(r.rstrip("\\/")) for r in roots))
    if missing:
        # Say it. A --root that does not exist silently narrowing the scan is
        # how "no runs" comes to mean "no directory".
        print("  SKIPPED (no such directory): %s" % ", ".join(missing))
    print()

    if args.unclassified:
        bad = [r for r in rows if r["kind"] == "unknown"]
        if not bad:
            print("  every gate log on record parsed. nothing unclassified.")
            print()
            return 0
        print("  %-34s %-9s %-26s %s" % ("run", "os", "check", "log"))
        print("  " + "-" * 100)
        for r in bad:
            print("  %-34s %-9s %-26s %s"
                  % (r["run"][:34], r["os"][:9], r["check"][:26], r["log"]))
        print()
        print("  These produced no line any dialect could read. They are reported,")
        print("  not guessed: a gate whose verdict is unreadable is a finding.")
        print()
        return 1 if args.strict else 0

    if args.runs:
        print("  %-12s %-28s %-7s %-7s %-9s %s"
              % ("date", "run/check", "kind", "result", "source", "evidence"))
        print("  " + "-" * 118)
        for r in win:
            print("  %-12s %-28s %-7s %-7s %-9s %s"
                  % (r["decided"], ("%s %s" % (r["agent"], r["check"]))[:28],
                     r["kind"], r["result"], r["source"], r["evidence"][:44]))
        print()

    # Rollup by the thing that actually varies: which gate, measuring what.
    agg = {}
    for r in win:
        k = (r["os"], r["agent"], r["check"], r["kind"])
        a = agg.setdefault(k, {"pass": 0, "fail": 0, "other": 0, "last": ""})
        if r["result"] == "pass":
            a["pass"] += 1
        elif r["result"] == "fail":
            a["fail"] += 1
        else:
            a["other"] += 1
        if r["decided"] > a["last"]:
            a["last"] = r["decided"]

    print("  %-9s %-9s %-24s %-7s %5s %5s %5s  %s"
          % ("os", "agent", "check", "kind", "pass", "fail", "??", "last run"))
    print("  " + "-" * 92)
    for k in sorted(agg):
        a = agg[k]
        age = "%s (%dd)" % (a["last"], (TODAY - datetime.date.fromisoformat(a["last"])).days)
        print("  %-9s %-9s %-24s %-7s %5d %5d %5d  %s"
              % (k[0][:9], k[1][:9], k[2][:24], k[3], a["pass"], a["fail"],
                 a["other"], age))
    print()

    # The line that matters: how much of this is a label, and of what kind.
    for kind in ("build", "judge", "volume", "unknown"):
        sel = [r for r in win if r["kind"] == kind]
        if not sel:
            continue
        p = len([r for r in sel if r["result"] == "pass"])
        f = len([r for r in sel if r["result"] == "fail"])
        print("  %-7s %3d runs  %d pass / %d fail   %s"
              % (kind, len(sel), p, f, KIND_MEANS.get(kind, "unreadable")))
    print()

    ext = [r for r in win if r.get("outcome_source") == KIND_SOURCE["build"]
           and r.get("status") == "measured"]
    ep = len([r for r in ext if r.get("outcome_value")])
    en = len(ext) - ep
    print("  EXTERNAL labels in window: %d  (%d pass / %d fail)" % (len(ext), ep, en))
    if not ext:
        print("    Not one build gate ran in this window. The judge and volume")
        print("    rows above are a proxy and our own output respectively, and")
        print("    neither is evidence that anything came back. Widen --days or")
        print("    run a build gate; do not read the other rows as reality.")
    elif ep == 0 or en == 0:
        print("    Single-class: a set that never fails teaches that everything")
        print("    works. The negative class has to be collected on purpose.")
    print()

    if args.write:
        n = write_store(rows)
        print("  wrote %d rows -> %s" % (n, rel(STORE)))
        print("  owner: forge (declared in os/afferent.py OWNER_OVERRIDE).")
        print()

    bad = [r for r in rows if r["kind"] == "unknown"]
    if bad:
        print("  UNCLASSIFIED: %d of %d runs printed no verdict any dialect could"
              % (len(bad), len(rows)))
        print("    read. `python os/gates.py --unclassified` lists them.")
        print()
    if args.strict and bad:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
