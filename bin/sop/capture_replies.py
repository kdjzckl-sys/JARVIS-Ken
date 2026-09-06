#!/usr/bin/env python3
"""Turn LinkedIn threads into captured replies — the back half of the funnel.

Class C. Stdlib only, no model, no keys, no network, no send path.

WHY THIS FILE EXISTS
--------------------
Measured 2026-09-06 (SOP section 0.2): the August run sent 99 first messages and
logged ONE result. The sends are not the gap. What was never built is the step
that turns a send into a known outcome, so three weeks of replies have been
sitting in LinkedIn unread by anything that counts.

The manifest has always named `replies.jsonl` as the evidence for the `replied`
stage and pointed its owner at an "imap poll". IMAP is the wrong instrument here
— these conversations happened on LinkedIn, and the export's `messages.csv` is
the reply record. This reads it.

WHAT A REPLY IS
---------------
Deterministic, not inferred: within one conversation, a message from the other
party that is timestamped AFTER Kenneth's first message in that thread. An
inbound message that opened the thread is not a reply to anything.

CLASSIFICATION IS TRIAGE, NOT TRUTH
-----------------------------------
The rules below sort replies into the four buckets the SOP names. They are
keyword rules on the first substantive reply and they are wrong sometimes. Every
reply that does not match a rule cleanly is written as `unclassified` and stays
Kenneth's to read — the failure mode worth avoiding is a confident wrong label on
a person he knows, not an unlabeled row.

`opt_out` is the one bucket tuned for recall over precision. A false positive
costs one un-sent message. A false negative sends touch two to somebody who
asked you to stop, which SOP section 8 calls out by name.

PRIVACY
-------
`replies.jsonl` holds real messages from real people. It is gitignored, it stays
on the box, and nothing here transmits it. Class A.

USAGE
  python bin/sop/capture_replies.py --messages <export>/messages.csv --me "Kenneth Lionel"
  python bin/sop/capture_replies.py --messages <m.csv> --me "<name>" --scope areas/primerica/prior-contact.csv
  python bin/sop/capture_replies.py --messages <m.csv> --me "<name>" --dry-run
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
ENC = "utf-8-sig"
REPLIES = REPO / "areas" / "primerica" / "replies.jsonl"
SUPPRESSION = REPO / "areas" / "auctus" / "cruise" / "suppression.txt"

csv.field_size_limit(10 ** 7)

# Ordered. First match wins, so the destructive-to-miss bucket is checked first.
RULES = [
    ("opt_out", 0.95, [
        r"\bstop\b", r"\bunsubscribe\b", r"\bremove me\b", r"\btake me off\b",
        r"\bdo ?n'?t (contact|message|email|text) me\b", r"\bdo not contact\b",
        r"\bleave me alone\b", r"\bstop (messaging|contacting|reaching)\b",
        r"\bnot interested in (receiving|getting)\b", r"\bopt(ing)? out\b",
        r"\bplease stop\b", r"\bblock(ing)? you\b", r"\breport(ing)? (this|you)\b",
    ]),
    ("not_interested", 0.80, [
        r"\bnot interested\b", r"\bno,? ?thank(s| you)\b", r"\bi'?ll pass\b",
        r"\bgonna pass\b", r"\bgoing to pass\b", r"\bnot for me\b",
        r"\bnot looking\b", r"\bi'?m good\b", r"\bno thanks\b",
        r"\bnot a (good )?fit\b", r"\bnot at this time\b", r"\bhard pass\b",
    ]),
    ("interested", 0.70, [
        r"\b(sure|yes|yeah|yep|absolutely|definitely)\b",
        r"\bsounds (good|great|interesting)\b", r"\bi'?d be (interested|down|happy)\b",
        r"\blet'?s (do|talk|chat|set|connect)\b", r"\bhappy to (chat|talk|connect|hop)\b",
        r"\btell me more\b", r"\bwhen (works|are you free|is good)\b",
        r"\bwhat time\b", r"\bi'?m free\b", r"\bavailable\b", r"\bsend me\b",
        r"\bdown to (chat|talk|connect)\b", r"\blove to\b",
    ]),
]

QUESTION = [r"\?", r"\bwhat (is|are|do|does|kind)\b", r"\bhow (do|does|would|much|long)\b",
            r"\bwho (is|are)\b", r"\bwhich\b", r"\bwhy\b", r"\bcan you (explain|tell)\b"]


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def name_key(s: str) -> str:
    return re.sub(r"[^a-z]", "", (s or "").lower())


def parse_dt(s: str):
    s = (s or "").strip().replace(" UTC", "")
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def classify(text: str) -> tuple[str, float]:
    """Return (bucket, confidence). Unmatched text is unclassified, never guessed."""
    low = (text or "").strip().lower()
    if not low:
        return "unclassified", 0.0
    for bucket, conf, pats in RULES:
        for p in pats:
            if re.search(p, low):
                return bucket, conf
    if any(re.search(p, low) for p in QUESTION):
        return "question", 0.60
    return "unclassified", 0.0


def load_scope(path: Path | None) -> set[str] | None:
    """Restrict to a named cohort. Without it, EVERY LinkedIn thread is in scope."""
    if not path:
        return None
    keys = set()
    for row in csv.reader(path.read_text(encoding=ENC, errors="replace").splitlines()):
        for cell in row:
            k = name_key(cell)
            if len(k) >= 4:
                keys.add(k)
    return keys


def existing_keys(path: Path) -> set[str]:
    """Dedupe key of already-captured replies, so a re-run appends nothing twice."""
    seen = set()
    if not path.exists():
        return seen
    for line in path.read_text(encoding=ENC).splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            row = json.loads(line)
        except Exception:
            continue
        seen.add("{}|{}".format(row.get("thread_id"), row.get("first_reply_at")))
    return seen


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Capture LinkedIn replies into replies.jsonl. Never sends.")
    ap.add_argument("--messages", required=True)
    ap.add_argument("--me", required=True, help="Kenneth's display name exactly as LinkedIn writes it")
    ap.add_argument("--scope", help="CSV of the cohort to limit to (e.g. the prior-contact sheet)")
    ap.add_argument("--out", default=str(REPLIES))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    src = Path(a.messages)
    if not src.exists():
        print(f"not found: {src}", file=sys.stderr)
        return 1

    me = name_key(a.me)
    scope = load_scope(Path(a.scope)) if a.scope else None

    rows = list(csv.DictReader(src.read_text(encoding=ENC, errors="replace").splitlines()))
    threads: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        threads[(r.get("CONVERSATION ID") or "").strip()].append(r)

    captured, no_reply, out_of_scope, inbound_only = [], 0, 0, 0

    for cid, msgs in threads.items():
        msgs = [m for m in msgs if parse_dt(m.get("DATE"))]
        msgs.sort(key=lambda m: parse_dt(m.get("DATE")))
        if not msgs:
            continue

        mine = [i for i, m in enumerate(msgs) if name_key(m.get("FROM")) == me]
        if not mine:
            inbound_only += 1
            continue

        first_mine = mine[0]
        after = [m for m in msgs[first_mine + 1:] if name_key(m.get("FROM")) != me]

        counterpart = next((m.get("FROM") for m in msgs if name_key(m.get("FROM")) != me), "")
        if not counterpart:
            counterpart = (msgs[first_mine].get("TO") or "").split(",")[0].strip()

        if scope is not None and name_key(counterpart) not in scope:
            out_of_scope += 1
            continue

        if not after:
            no_reply += 1
            continue

        # The first reply carrying actual words. A bare attachment or an empty
        # cell is a reply event but not something a rule can read.
        substantive = next((m for m in after if (m.get("CONTENT") or "").strip()), after[0])
        text = (substantive.get("CONTENT") or "").strip()
        bucket, conf = classify(text)
        sent_at = parse_dt(msgs[first_mine].get("DATE"))
        reply_at = parse_dt(substantive.get("DATE"))
        hours = round((reply_at - sent_at).total_seconds() / 3600, 1) if sent_at and reply_at else None

        captured.append({
            "kind": "reply",
            "channel": "linkedin",
            "thread_id": cid,
            "from": counterpart,
            "profile_url": (substantive.get("SENDER PROFILE URL") or "").strip(),
            "my_first_message_at": sent_at.isoformat() if sent_at else None,
            "first_reply_at": reply_at.isoformat() if reply_at else None,
            "hours_to_reply": hours,
            "reply_count": len(after),
            "classification": bucket,
            "confidence": conf,
            "text": text,
            "source": "linkedin-export-backfill",
            "captured_at": now_iso(),
        })

    captured.sort(key=lambda r: r["first_reply_at"] or "")
    counts: dict[str, int] = defaultdict(int)
    for r in captured:
        counts[r["classification"]] += 1

    print(f"messages     : {src}")
    print(f"threads      : {len(threads)}")
    if scope is not None:
        print(f"scope        : {a.scope}  ({out_of_scope} threads outside it)")
    print(f"inbound-only : {inbound_only}  (they opened it -- not a reply to anything)")
    print(f"no reply     : {no_reply}")
    print(f"REPLIES      : {len(captured)}")
    print()
    for bucket in ("opt_out", "interested", "question", "not_interested", "unclassified"):
        n = counts.get(bucket, 0)
        if n:
            print(f"  {bucket:<15} {n:>4}")
    if counts.get("unclassified"):
        print(f"\n  {counts['unclassified']} reply(ies) matched no rule. Those are yours to read,")
        print("  not the classifier's to guess at.")

    opt_outs = [r for r in captured if r["classification"] == "opt_out"]
    if opt_outs:
        print(f"\n!! {len(opt_outs)} OPT-OUT(S) -- route today, before anything else:")
        for r in opt_outs:
            print(f"   {r['from']}  ({r['first_reply_at']})")
        print("   SOP section 5 step 9: an ignored opt-out from someone who knows you")
        print("   is worse than a bounce. These do not receive touch two.")

    if a.dry_run:
        print("\ndry run -- nothing written.")
        return 0

    out_path = Path(a.out)
    if not out_path.is_absolute():
        out_path = REPO / out_path
    seen = existing_keys(out_path)
    fresh = [r for r in captured
             if "{}|{}".format(r["thread_id"], r["first_reply_at"]) not in seen]

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("a", encoding="utf-8", newline="\n") as fh:
        for r in fresh:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\nappended {len(fresh)} new reply row(s) to {out_path}")
    if len(fresh) != len(captured):
        print(f"({len(captured) - len(fresh)} already captured on an earlier run)")
    print("Class A -- gitignored, stays on this box.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
