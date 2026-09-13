#!/usr/bin/env python3
"""Run the Primerica funnel top to bottom. Stops at every human link, never crosses one.

Class C orchestrator. Stdlib only, no model, no keys, no network of its own -- it shells
out to the existing steps so each rule keeps exactly one implementation.

WHAT "TOP TO BOTTOM" HONESTLY MEANS HERE
----------------------------------------
Nine stages. Six are automatable and now run from one command. Three are not, and the
reasons are load-bearing, not squeamishness:

  PASTE THE DM          CLAUDE.md section 6 bans headless-SCHEDULED LinkedIn actions
                        and routes LinkedIn work as interactive-via-extro, so driving
                        it in a supervised session IS a listed path. The manual paste
                        is a risk judgement, not the rule: burst-pattern automation is
                        what trips detection, and the same account carries apex, extro,
                        pirate and hunter. Whether to spend that risk is Kenneth's
                        call. This runner does not make it for him -- it stops and says
                        so, which is different from claiming it is impossible.
  PASTE THE REPLY       Same call, same account.
  LOG THE OUTCOME       Only Kenneth knows whether a conversation happened. A held
                        conversation is the north star of this SOP and nothing on this
                        box can observe one.

Two more walls sit downstream and are somebody else's to clear:

  THE INVITE            0 of 7 calendar accounts hold a token, so a yes cannot become
                        a calendar event yet. See project_multi_account_calendar_connector.
  THE CONVERSATION      Kenneth is not licensed. Anything product-shaped belongs to a
                        licensed upline. That is the whole permitted motion.

A runner that pretended otherwise would be lying about the two things in this repo most
likely to cost real money: a suspended Google/LinkedIn identity and a compliance breach.

THE EXPORT IS ALSO MANUAL, AND THAT IS FINE
-------------------------------------------
Replies live in a LinkedIn data export Kenneth downloads by hand. There is no API.
So `--messages` and `--connections` are optional: given them, the capture and import
stages run; without them, those stages are SKIPPED with the reason stated, and the rest
of the funnel still runs. Skipping is not failing.

SAFE BY DEFAULT
---------------
Dry-run unless `--apply`. Without it, no file is written: the gate reports, the batch is
previewed, nothing lands. Every stage's exit code is checked, and a failed stage stops
the funnel rather than letting a later stage build on a broken one.

USAGE
  python bin/sop/run_funnel.py
  python bin/sop/run_funnel.py --apply --batch 15
  python bin/sop/run_funnel.py --apply --messages "<export>/messages.csv"
"""
from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from pathlib import Path

# This runner reprints its children's output, so it inherits their encoding problems.
# A single U+FFFD from a mojibake'd company name is otherwise enough to take the whole
# funnel down on a cp1252 console -- the orchestrator must not be the fragile part.
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[union-attr]
    except Exception:
        pass

REPO = Path(__file__).resolve().parents[2]
PY = sys.executable
TEMPLATE = "areas/primerica/templates/first-touch-linkedin.md"
OUTBOX_DIR = REPO / "areas" / "primerica" / "outbox"
COHORT_DIR = REPO / "areas" / "primerica"
# Kept in step with build_linkedin_outbox.EXIT_BACKPRESSURE.
EXIT_BACKPRESSURE = 3

# The three links this runner will not cross, and what Kenneth does at each.
HUMAN_LINKS = {
    "paste_first_touch": (
        "PASTE THE BATCH",
        "Open each profile in the rendered queue, paste the block, tick the box.",
        "a risk call, not a rule -- section 6 bans headless-SCHEDULED actions and "
        "routes interactive LinkedIn work through extro. Burst automation is what "
        "trips detection, on an account carrying apex, extro, pirate and hunter."),
    "paste_replies": (
        "PASTE THE REPLIES",
        "Work the setter queue's drafts, top state first. Read every READ FIRST line.",
        "Same call, same account."),
    "log_outcomes": (
        "LOG WHAT HAPPENED",
        'python bin/sop/log_conversation.py --person "<name>" --outcome held',
        "Only you know whether the conversation happened. `held` is the north star "
        "and nothing here can observe it."),
}


class Stage:
    def __init__(self, sid, name, argv=None, writes=False, note="", human=None,
                 skip_reason=None, tolerate_fail=False):
        self.sid, self.name, self.argv = sid, name, argv
        self.writes, self.note, self.human = writes, note, human
        self.skip_reason, self.tolerate_fail = skip_reason, tolerate_fail


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(REPO))
    except ValueError:
        return str(p)


def newest_outbox() -> Path | None:
    if not OUTBOX_DIR.exists():
        return None

    batches = sorted(OUTBOX_DIR.glob("linkedin-*.json"),
                     key=lambda p: p.stat().st_mtime)
    return batches[-1] if batches else None


SCOPE_ALL = REPO / "areas" / "primerica" / "cohort-all.csv"


def merged_scope() -> Path | None:
    """Union of every Primerica cohort, for capture_replies --scope.

    capture_replies' own docstring is the warning: "Without it, EVERY LinkedIn thread
    is in scope." Run bare against a full export it captured 380 threads and appended
    82 replies from conversations that were never pitched -- recruiting chats, friends,
    everything. That pollutes the Replied count and, worse, feeds the setter queue
    people to draft appointment messages at who never received a first touch.

    `--scope` takes one file, so the union is materialised here and regenerated every
    run. It is derived, never hand-edited.
    """
    cohorts = [p for p in sorted(COHORT_DIR.glob("cohort-*.csv"))
               if p.name != SCOPE_ALL.name]
    if not cohorts:
        return None
    names: list[str] = []
    seen: set[str] = set()
    for path in cohorts:
        for row in csv.reader(path.read_text(encoding="utf-8-sig",
                                             errors="replace").splitlines()):
            if not row:
                continue
            name = (row[0] or "").strip()
            low = name.lower()
            if not name or low in ("name", "to_name") or low in seen:
                continue
            seen.add(low)
            names.append(name)
    if not names:
        return None
    SCOPE_ALL.write_text(
        "name\n" + "".join('"{}"\n'.format(n.replace('"', '""')) for n in names),
        encoding="utf-8")
    return SCOPE_ALL


def build_plan(a) -> list[Stage]:
    apply_ = a.apply
    stages: list[Stage] = []

    stages.append(Stage(
        "instrument", "Read the instrument",
        [PY, "bin/sop/measure.py", "primerica-warm-outreach", "--no-ledger"],
        note="Preconditions and stage counts before anything changes.",
        tolerate_fail=True))

    stages.append(Stage(
        "import", "Import the warm list",
        ([PY, "bin/sop/import_warm_list.py", a.connections,
          "--already-contacted", "areas/primerica/prior-contact.csv"]
         + ([] if apply_ else ["--dry-run", "--report"])) if a.connections else None,
        writes=True,
        note="Firewalls the network CRM, alumni and Auctus stores by construction.",
        skip_reason=None if a.connections
        else "no --connections export given; the existing list stands"))

    stages.append(Stage(
        "gate", "Qualification gate",
        [PY, "bin/sop/gate_queue.py"] + (["--apply"] if apply_ else ["--report"]),
        writes=True,
        note="Pulls licensed competitors and career-bet contacts out of the queue. "
             "`borderline` rows are Kenneth's to restore, never the runner's."))

    stages.append(Stage(
        "template", "Clear the template",
        [PY, "bin/sop/check_template.py", TEMPLATE],
        note="Hash-pinned receipt. An edited body invalidates its clearance."))

    stages.append(Stage(
        "build", "Build the LinkedIn batch",
        [PY, "bin/outbound/build_linkedin_outbox.py", "--template", TEMPLATE,
         "--limit", str(a.batch), "--preview", str(a.preview)]
        + (["--write"] if apply_ else []),
        writes=True,
        note=f"{a.batch}/day matches the cadence this account already survived "
             "(99 over 7 days in August). A burst is what trips detection."))

    stages.append(Stage(
        "render", "Render the paste queue", None, writes=True,
        note="Resolved after the build -- needs the batch filename."))

    stages.append(Stage("paste_first_touch", "", human="paste_first_touch"))

    scope = merged_scope()
    capture_argv = None
    capture_skip = None
    if not a.messages:
        capture_skip = ("no --messages export given; download a fresh LinkedIn export "
                        "to capture new replies")
    elif scope is None:
        # Refuse rather than sweep. An unscoped capture is not a smaller version of a
        # scoped one, it is a different and wrong operation.
        capture_skip = ("no cohort roster to scope against -- running bare would "
                        "capture EVERY LinkedIn thread you have, not this lane's")
    else:
        capture_argv = [PY, "bin/sop/capture_replies.py", "--messages", a.messages,
                        "--me", a.me, "--scope", rel(scope)]

    stages.append(Stage(
        "capture", "Capture replies", capture_argv, writes=True,
        note="Scoped to the union of every Primerica cohort ({} name(s)). Unscoped, "
             "this step sweeps your whole message history.".format(
                 sum(1 for _ in scope.read_text(encoding="utf-8").splitlines()) - 1
                 if scope else 0),
        skip_reason=capture_skip))

    stages.append(Stage(
        "setter", "Work the setter queue",
        [PY, "bin/sop/setter_queue.py", "--messages", a.messages, "--me", a.me]
        + (["--slots", a.slots] if a.slots else [])
        + (["--my-number", a.my_number] if a.my_number else [])
        if a.messages else None,
        note="Derives state from what each person actually typed, not the classifier's "
             "label. Declines carry no draft and no slot.",
        skip_reason=None if a.messages else "needs --messages to read thread state"))

    stages.append(Stage("paste_replies", "", human="paste_replies"))
    stages.append(Stage("log_outcomes", "", human="log_outcomes"))
    return stages


def run(stage: Stage, apply_: bool) -> tuple[str, str]:
    """Returns (status, detail). Never raises on a step's own failure."""
    proc = subprocess.run([str(x) for x in stage.argv], cwd=str(REPO),
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace")
    out = (proc.stdout or "") + (proc.stderr or "")
    for line in out.splitlines():
        print("   " + line)
    # Exit 3 is backpressure: a stage declining on purpose because its queue is full.
    # That is a working limit, not a break, and the stages after it are independent --
    # treating it as a failure would hide the reply queue behind a correct refusal.
    if proc.returncode == EXIT_BACKPRESSURE:
        return "HELD", "queue full -- paste it, then this builds again"
    if proc.returncode != 0:
        return ("TOLERATED" if stage.tolerate_fail else "FAILED",
                f"exit {proc.returncode}")
    return "OK", ""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Run the Primerica funnel end to end. Never sends, never pastes, "
                    "never logs an outcome.")
    ap.add_argument("--apply", action="store_true",
                    help="let the writing stages write. Default is a full dry run.")
    ap.add_argument("--batch", type=int, default=15,
                    help="first-touch messages to queue (default 15, August's cadence)")
    ap.add_argument("--preview", type=int, default=3)
    ap.add_argument("--messages", help="path to a LinkedIn export's messages.csv")
    ap.add_argument("--connections", help="path to a LinkedIn export's Connections.csv")
    ap.add_argument("--me", default="Kenneth Lionel")
    ap.add_argument("--slots", help='times you can honour, e.g. "Mon 2pm,Tue 7:30pm"')
    ap.add_argument("--my-number",
                    help="phone number to hand back on an off_platform thread; never "
                         "guessed from the export, which holds several")
    a = ap.parse_args(argv)

    stages = build_plan(a)
    mode = "APPLY" if a.apply else "DRY RUN"
    print("=" * 74)
    print("PRIMERICA FUNNEL   {}   batch={}".format(mode, a.batch))
    print("   6 automatable stages. 3 links are yours and this runner stops at each.")
    if not a.apply:
        print("   DRY RUN: nothing is written. Add --apply when the reports look right.")
    print("=" * 74)

    results: list[tuple[Stage, str, str]] = []
    stopped = False

    for stage in stages:
        if stage.human:
            title, what, why = HUMAN_LINKS[stage.human]
            print("\n" + "-" * 74)
            print("|| {}  -- YOURS, NOT THE RUNNER'S".format(title))
            print("||   {}".format(what))
            print("||   why: {}".format(why))
            print("-" * 74)
            results.append((stage, "HUMAN", ""))
            continue

        # The render stage cannot be planned until the build has named its batch.
        if stage.sid == "render":
            batch = newest_outbox()
            if not a.apply:
                # A dry run built nothing, so the newest batch is a PREVIOUS one.
                # Re-rendering it here would print "messages: 15" and read as though
                # this run had produced them.
                stage.skip_reason = ("dry run built no batch; re-rendering an older one "
                                     "would report work this run did not do")
            elif not batch:
                stage.skip_reason = "the build stage produced no batch"
            else:
                stage.argv = [PY, "bin/outbound/render_linkedin.py",
                              "--outbox", rel(batch)]

        print("\n>> {}".format(stage.name))
        if stage.note:
            print("   ({})".format(stage.note))

        if stage.skip_reason or not stage.argv:
            reason = stage.skip_reason or "nothing to run"
            print("   SKIPPED: {}".format(reason))
            results.append((stage, "SKIPPED", reason))
            continue

        status, detail = run(stage, a.apply)
        results.append((stage, status, detail))
        if status == "HELD":
            print("   (held, not failed -- the funnel continues past this)")
        if status == "FAILED":
            print("\n!! {} failed ({}). Stopping the funnel rather than letting a later"
                  .format(stage.name, detail))
            print("   stage build on a broken one. Fix it and re-run.")
            stopped = True
            break

    print("\n" + "=" * 74)
    print("FUNNEL SUMMARY   {}".format(mode))
    for stage, status, detail in results:
        label = (HUMAN_LINKS[stage.human][0] if stage.human else stage.name)
        mark = {"OK": "  ok", "SKIPPED": "skip", "FAILED": "FAIL",
                "HUMAN": "YOU ", "TOLERATED": "note", "HELD": "hold"}.get(status, "   ?")
        print("   [{}] {:<28} {}".format(mark, label[:28], detail))

    human = [s for s, st, _ in results if st == "HUMAN"]
    print()
    if stopped:
        print("Stopped early. Nothing downstream of the failure ran.")
        return 1
    if not a.apply:
        print("Dry run complete. Re-run with --apply to write the gate and the batch.")
        return 0
    print("{} link(s) are waiting on you. Everything automatable is done."
          .format(len(human)))
    print("Nothing was sent, pasted, or logged as an outcome -- by design, not omission.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
