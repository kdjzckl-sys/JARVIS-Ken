#!/usr/bin/env python3
"""Append-only record of which queued LinkedIn messages were actually pasted.

Class C. Stdlib only, no model, no keys, no network, NO SEND PATH. This file
records that Kenneth sent something. It cannot send anything.

WHY THIS FILE EXISTS
--------------------
The manifest's `paste_queue` stage says it out loud:

    "There is no instrument for 'pasted' -- the checkbox is in Kenneth's head
     and the markdown. The next measurable event after this stage is a reply."

That hole is why the August run can never be scored properly. 99 messages went
out between 8/9 and 8/15 and the only evidence of when is a column in a
spreadsheet Primerica handed him. Everything downstream needs the send time:

  * capture_replies.py defines a reply as their message AFTER his first in the
    thread. With no first-touch timestamp of our own, that definition leans
    entirely on the LinkedIn export.
  * "gone quiet" in setter_queue is an age, and an age needs a t-zero.
  * Cadence is a rate, and a rate needs a denominator with dates on it.

So: paste a message, log it here, and the lane stops guessing.

WHAT IT REFUSES
---------------
  * A person who is not in the named batch. The roster comes from the outbox
    JSON that build_linkedin_outbox wrote -- the same discipline as the send
    gate's provenance. A name that does not join to a queued message is a typo
    or a message nobody drafted, and both should stop the run.
  * A second row for the same person in the same batch, unless --again. On
    LinkedIn a duplicate is not a harmless double-entry, it is a second DM to
    someone who already got one.

PACING IS A FEATURE, NOT A NAG
------------------------------
A burst of near-identical DMs is exactly what LinkedIn's automation detection
looks for, and a restriction takes out apex, extro, pirate and hunter with it.
The run loop counts rows written in the last hour and stops at --pace-cap
(default 10). The cap is on the LOOP, never on the ledger: a message already
pasted always gets recorded.

USAGE
  python bin/sop/log_sent.py --batch areas/primerica/outbox/linkedin-<id>.json --run
  python bin/sop/log_sent.py --batch <outbox.json> --person "Jane Doe"
  python bin/sop/log_sent.py --batch <outbox.json> --status
  python bin/sop/log_sent.py --list
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

REPO = Path(__file__).resolve().parent.parent.parent
ENC = "utf-8-sig"
SENT = REPO / "areas" / "primerica" / "sent.jsonl"

DEFAULT_PACE_CAP = 10          # rows per rolling hour before the run loop stops
PACE_WINDOW_MINS = 60


def now() -> datetime:
    return datetime.now(timezone.utc)


def now_iso() -> str:
    return now().isoformat(timespec="seconds")


def name_key(s: str) -> str:
    """The same normalisation log_conversation uses, so the two ledgers join."""
    return re.sub(r"[^a-z]", "", (s or "").lower())


def body_hash(body: str) -> str:
    return hashlib.sha256((body or "").encode("utf-8")).hexdigest()[:16]


def read_sent() -> list[dict]:
    if not SENT.exists():
        return []
    rows = []
    for line in SENT.read_text(encoding=ENC).splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except Exception:
            continue
    return rows


def load_batch(path: Path) -> tuple[str, list[dict], dict]:
    """Return (batch_id, linkedin messages, raw). The roster is the outbox, not a guess."""
    if not path.is_absolute():
        path = REPO / path
    if not path.exists():
        raise SystemExit("outbox not found: {}".format(path))
    data = json.loads(path.read_text(encoding=ENC))
    msgs = [m for m in data.get("messages", [])
            if isinstance(m, dict) and str(m.get("channel", "")).lower() == "linkedin"]
    batch = str(data.get("batch") or data.get("batch_id") or path.stem)
    return batch, msgs, data


def already(rows, batch, person):
    k = name_key(person)
    for r in rows:
        if r.get("batch") == batch and name_key(r.get("person")) == k:
            return r
    return None


def recent_count(rows, mins=PACE_WINDOW_MINS) -> int:
    cutoff = now() - timedelta(minutes=mins)
    n = 0
    for r in rows:
        try:
            ts = datetime.fromisoformat(str(r.get("ts")))
        except Exception:
            continue
        if ts.tzinfo is None:
            ts = ts.replace(tzinfo=timezone.utc)
        if ts >= cutoff:
            n += 1
    return n


def append(row: dict) -> None:
    SENT.parent.mkdir(parents=True, exist_ok=True)
    with SENT.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def make_row(batch: str, msg: dict, data: dict, note) -> dict:
    return {
        "ts": now_iso(),
        "batch": batch,
        "person": msg.get("name") or msg.get("to_name") or "",
        "profile_url": msg.get("profile_url"),
        "channel": "linkedin",
        "kind": str(msg.get("linkedin_kind", "dm")).lower(),
        "touch": str(data.get("touch", "1")),
        "template": data.get("template"),
        "body_sha256": body_hash(str(msg.get("body", ""))),
        "note": (note or "").strip() or None,
    }


def find_msg(msgs, person):
    k = name_key(person)
    for m in msgs:
        if name_key(m.get("name") or m.get("to_name")) == k:
            return m
    return None


# ----------------------------------------------------------------- commands

def cmd_status(batch, msgs) -> int:
    rows = read_sent()
    done = [m for m in msgs if already(rows, batch, m.get("name") or "")]
    todo = [m for m in msgs if not already(rows, batch, m.get("name") or "")]
    print("batch     : {}".format(batch))
    print("queued    : {}".format(len(msgs)))
    print("logged    : {}".format(len(done)))
    print("remaining : {}".format(len(todo)))
    if todo:
        print("\nnot yet logged:")
        for m in todo:
            print("   . {}".format(m.get("name")))
    recent = recent_count(rows)
    if recent:
        print("\npace      : {} in the last {} min".format(recent, PACE_WINDOW_MINS))
    return 0


def cmd_list() -> int:
    rows = read_sent()
    if not rows:
        print("sent.jsonl is empty. Nothing has been logged as pasted --")
        print("which is not the same as nothing having been pasted.")
        return 0
    for r in rows:
        note = "  -- {}".format(r["note"]) if r.get("note") else ""
        print("{}  {:<7} {}{}".format(
            r["ts"][:16].replace("T", " "), r.get("kind", "dm"),
            r.get("person", "?"), note))
    print("\n{} row(s).".format(len(rows)))
    return 0


def cmd_one(batch, msgs, data, a) -> int:
    msg = find_msg(msgs, a.person)
    if msg is None:
        print("{!r} is not in batch {}.".format(a.person, batch), file=sys.stderr)
        print("The roster comes from the outbox, not from the name you typed --",
              file=sys.stderr)
        print("a name that does not join to a queued message is a typo or an",
              file=sys.stderr)
        print("unqueued message. Both should stop the run.", file=sys.stderr)
        return 2
    rows = read_sent()
    dup = already(rows, batch, a.person)
    if dup and not a.again:
        print("{} is already logged for this batch ({}).".format(a.person, dup["ts"][:16]))
        print("On LinkedIn a duplicate is a second DM to someone who already got one.")
        print("Pass --again if you really did send twice.")
        return 2
    append(make_row(batch, msg, data, a.note))
    print("logged: {} - {}".format(msg.get("name"), batch))
    return 0


def cmd_run(batch, msgs, data, a) -> int:
    if not sys.stdin.isatty():
        print("--run needs a terminal: it prints one message, waits for you to paste",
              file=sys.stderr)
        print("it into LinkedIn, and logs it when you confirm. Run it yourself in your",
              file=sys.stderr)
        print("shell. Nothing here can send, so there is no unattended version.",
              file=sys.stderr)
        return 2

    rows = read_sent()
    todo = [m for m in msgs if not already(rows, batch, m.get("name") or "")]
    if not todo:
        print("all {} message(s) in {} are already logged.".format(len(msgs), batch))
        return 0

    print("PASTE RUN  {}".format(batch))
    print("{} of {} left. Pace cap {}/hour.".format(len(todo), len(msgs), a.pace_cap))
    print("Open the profile, paste the block, send, then press enter.")
    print("  [enter] logged as sent   -   s skip   -   q quit\n")

    written = 0
    for i, m in enumerate(todo):
        recent = recent_count(read_sent())
        if recent >= a.pace_cap:
            print("\nPACE CAP -- {} sent in the last {} min.".format(recent, PACE_WINDOW_MINS))
            print("Stopping the loop here. A burst of near-identical DMs is what trips")
            print("LinkedIn's automation detection, and the restriction takes apex,")
            print("extro, pirate and hunter down with it. Come back in an hour.")
            print("Re-run the same command to resume -- {} left.".format(len(todo) - i))
            break

        body = str(m.get("body", ""))
        print("=" * 72)
        print("{}/{}   {}   -   {}   -   {} chars".format(
            i + 1, len(todo), m.get("name"),
            m.get("linkedin_kind", "dm"), len(body)))
        print("profile: {}".format(m.get("profile_url") or "(none -- find manually)"))
        if m.get("subject"):
            print("subject: {}".format(m.get("subject")))
        print("-" * 72)
        print(body)
        print("-" * 72)

        try:
            ans = input("[enter]=sent  s=skip  q=quit > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nstopped.")
            break
        if ans == "q":
            print("stopped.")
            break
        if ans == "s":
            print("skipped -- not logged.\n")
            continue

        append(make_row(batch, m, data, a.note))
        written += 1
        print("logged.  ({} this run)\n".format(written))

    rows = read_sent()
    done = sum(1 for m in msgs if already(rows, batch, m.get("name") or ""))
    print("\n{} logged this run - {}/{} of the batch recorded.".format(
        written, done, len(msgs)))
    if done < len(msgs):
        print("Re-run the same command to pick up where you stopped.")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Append-only record of which queued LinkedIn messages were "
                    "pasted. Records sends; cannot perform one.")
    ap.add_argument("--batch", help="the outbox JSON the messages came from")
    ap.add_argument("--run", action="store_true",
                    help="interactive one-at-a-time paste run")
    ap.add_argument("--person", help="log a single person from the batch")
    ap.add_argument("--status", action="store_true", help="sent / remaining for a batch")
    ap.add_argument("--list", action="store_true", help="every row, oldest first")
    ap.add_argument("--note")
    ap.add_argument("--again", action="store_true",
                    help="allow a second row for someone already logged in this batch")
    ap.add_argument("--pace-cap", type=int, default=DEFAULT_PACE_CAP,
                    help="stop the run loop after this many in {} min (default {})".format(
                        PACE_WINDOW_MINS, DEFAULT_PACE_CAP))
    a = ap.parse_args(argv)

    if a.list:
        return cmd_list()
    if not a.batch:
        ap.print_help()
        return 1

    batch, msgs, data = load_batch(Path(a.batch))
    if not msgs:
        print("no linkedin messages in {}".format(a.batch), file=sys.stderr)
        return 3

    if a.status:
        return cmd_status(batch, msgs)
    if a.person:
        return cmd_one(batch, msgs, data, a)
    if a.run:
        return cmd_run(batch, msgs, data, a)
    return cmd_status(batch, msgs)


if __name__ == "__main__":
    sys.exit(main())
