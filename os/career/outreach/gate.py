#!/usr/bin/env python3
"""The gate itself: score a queue, split it, and hold back what fails.

    py -3 gate.py <queue.json>              # report only
    py -3 gate.py <queue.json> --apply      # rewrite the queue to the cleared subset

`bin/network/st_line.py gmail` calls `run()` before handing the queue to the CDP
drafter. It lives HERE rather than in st_line for two reasons:

  * st_line runs only under the `py` launcher (openpyxl), so anything inside it
    is unreachable from this layer's test suite. The code that decides what
    reaches Kenneth's mailbox had no tests at all while it sat there.
  * the scoring setup was already written out four times -- score.py, cli.py,
    snapshot.py and st_line. A fifth copy is how two of them drift apart and the
    gate starts disagreeing with the scorer it claims to apply.

WHY THE GATE IS AT `gmail` AND NOT AT `queue`

  `gmail` is the last point at which a message is still only a file. Once it is
  in the Drafts folder it carries no score with it -- the eight drafts created on
  2026-09-15 were the pre-gate copy and nothing in the mailbox said so. A scorer
  that does not sit on the path to the mailbox is a report, not a gate.

FAIL-CLOSED ON THE MESSAGES, FAIL-OPEN ON THE TOOL

  A message that fails is held back. But if this layer itself cannot load, the
  batch proceeds with a warning: a scoring bug must not be able to stop a send
  Kenneth has decided to make.

NOTHING IS LOST WHEN SOMETHING IS HELD BACK

  The queue is DERIVED. `st_line.py queue` regenerates all of it from the contact
  files, which are the source of truth. Held-back messages are written to
  st-emails.blocked.json with their scores and fix lists.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import score as sc  # noqa: E402


def score_queue(emails):
    """Score a list of queue entries. Returns {id: scored row}.

    Boilerplate share is computed across THIS batch, which is the comparison its
    recipients could make if they compared notes.
    """
    items = [{"id": e["id"], "subject": e.get("subject", ""),
              "body": e.get("body", ""),
              "level": e.get("tier") or "unknown",
              "anchors": sc.anchors_for(e["id"])} for e in emails]
    lex = sc.Lexicon(HERE / "mass.json")
    levels = sc.load_json(HERE / "levels.json", {}) or {}
    th = levels.get("thresholds", {"max_mass": 40, "min_signal": 60})
    return {r["id"]: r for r in sc.score_batch(items, lex, levels, th)}


def split(emails, rows):
    keep = [e for e in emails if rows[e["id"]]["verdict"] == "SEND"]
    drop = [e for e in emails if rows[e["id"]]["verdict"] != "SEND"]
    return keep, drop


def blocked_payload(drop, rows):
    return {
        "generated": dt.datetime.now().isoformat(timespec="seconds"),
        "why": ("Held back by os/career/outreach. Rewrite the draft in the contact "
                "file, re-run `st_line.py queue`, then `gmail`."),
        "blocked": [{"id": e["id"],
                     "level": rows[e["id"]]["level"],
                     "mass": rows[e["id"]]["mass"]["score"],
                     "boilerplate_share": rows[e["id"]]["mass"]["boilerplate_share"],
                     "signal": rows[e["id"]]["signal"]["score"],
                     "fixes": rows[e["id"]]["fixes"]} for e in drop],
    }


def run(src, dry=False, echo=print):
    """Gate the queue at `src`. Returns None when there is nothing to do.

    With dry=True nothing on disk changes -- writing the blocked file or
    rewriting the queue from inside a dry run is the same class of defect as a
    scorer that reports on a file it just altered.
    """
    src = Path(src)
    try:
        d = json.loads(src.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        echo("  [gate] cannot read %s (%s) -- proceeding UNGATED" % (src, exc))
        return None
    emails = d.get("emails", [])
    if not emails:
        return None

    rows = score_queue(emails)
    keep, drop = split(emails, rows)

    if not drop:
        echo("  [gate] %d/%d cleared the outreach gate" % (len(keep), len(emails)))
        return {"kept": keep, "dropped": [], "rows": rows}

    blocked = src.with_name("st-emails.blocked.json")
    if not dry:
        blocked.write_text(json.dumps(blocked_payload(drop, rows), indent=2,
                                      ensure_ascii=False) + "\n", encoding="utf-8")

    echo("  [gate] %d/%d cleared; %d HELD BACK%s"
         % (len(keep), len(emails), len(drop),
            "  (dry run - nothing written)" if dry else ""))
    for e in drop:
        r = rows[e["id"]]
        echo("    - %-24s MASS %5.0f  boiler %3.0f%%  SIGNAL %5.0f"
             % (e["id"], r["mass"]["score"], r["mass"]["boilerplate_share"],
                r["signal"]["score"]))
        for f in r["fixes"][:2]:
            echo("        %s" % f[:96])
    if not dry:
        echo("    reasons in full: %s" % blocked)
        d["emails"] = keep
        d["gated_by"] = "os/career/outreach"
        d["gated_at"] = dt.datetime.now().isoformat(timespec="seconds")
        src.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n",
                       encoding="utf-8")
    return {"kept": keep, "dropped": drop, "rows": rows}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("queue")
    ap.add_argument("--apply", action="store_true",
                    help="rewrite the queue to the cleared subset (default: report only)")
    a = ap.parse_args()
    res = run(a.queue, dry=not a.apply)
    if res is None:
        print("Nothing to gate.")
        return 0
    return 0 if res["kept"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
