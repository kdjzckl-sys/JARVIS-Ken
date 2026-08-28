#!/usr/bin/env python3
"""One-shot: park the enterprise-targets goal after its single overnight run.

Kenneth asked for the enterprise target loop to run "for just today" -- one
night, not a standing stream. The goal-runner has no expiry field: an `active`
goal is driven EVERY night until its gate goes green, and this goal's gate is a
checklist with items only Kenneth can close (a decision-maker conversation),
so it would never green out on its own and would quietly burn ~$8/night forever.
That is exactly the stuck-loop the goals README warns about.

So the scoping is external: a one-shot scheduled task fires the morning after
the run and flips `status: active` -> `status: paused`. Paused goals are skipped
by the runner and drop off the HUD, but the file and its findings survive, so
resuming is a one-word edit.

Idempotent: if the goal is already paused (or gone), it exits 0 and still
removes its own scheduled task.
"""
import os
import re
import subprocess
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
GOAL = os.path.join(REPO, "goals", "enterprise-fortune-targets.md")
TASK = "JARVIS-Pause-Enterprise-Goal"
# The extra overnight passes Kenneth approved on 2026-08-27 (+$16). One-shot
# tasks, so they are spent once they fire -- but a spent one-shot task stays
# registered in the scheduler, and a stale JARVIS-* task is exactly the kind of
# thing that gets re-enabled by accident months later. Clear them with the goal.
EXTRA_PASSES = ["JARVIS-Enterprise-Pass-0430", "JARVIS-Enterprise-Pass-0615"]


def main():
    if os.path.exists(GOAL):
        with open(GOAL, encoding="utf-8") as f:
            text = f.read()
        new = re.sub(r"^status:\s*active\s*$", "status: paused",
                     text, count=1, flags=re.MULTILINE)
        if new != text:
            new = new.replace(
                "status: paused",
                "status: paused\npaused: 2026-08-28  # one-night scope; edit to active to resume",
                1)
            tmp = GOAL + ".tmp"
            with open(tmp, "w", encoding="utf-8", newline="\n") as f:
                f.write(new)
            os.replace(tmp, GOAL)
            print("paused enterprise-fortune-targets")
        else:
            print("already paused or not active -- no change")
    else:
        print("goal file missing -- nothing to pause")

    # Remove every one-shot task in this overnight batch, including this one,
    # so nothing lingers in the scheduler after the single-night window closes.
    for name in (EXTRA_PASSES + [TASK]):
        r = subprocess.run(["schtasks", "/Delete", "/TN", name, "/F"],
                           capture_output=True, text=True)
        print("removed %s" % name if r.returncode == 0
              else "already gone: %s" % name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
