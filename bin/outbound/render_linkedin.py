#!/usr/bin/env python3
"""LinkedIn outreach renderer — drafts to a copy-paste queue. Never transmits.

There is no LinkedIn API for connection requests, DMs, or people search. The
only way to automate LinkedIn *outreach* is to drive a logged-in session, which
CLAUDE.md section 6 forbids on account-ban risk. So this does the honest
version: agents draft, this renders a work queue, Kenneth pastes.

That is not a downgrade. A connection note is 300 characters — the paste is
about eight seconds. The drafting is the part that took time, and that is the
part this automates.

What it enforces, since LinkedIn silently truncates rather than erroring:
  * connection note  <= 300 chars (hard LinkedIn limit)
  * DM subject       <= 200 chars
  * DM body          <= 1900 chars (practical; LinkedIn allows more, replies drop)

Usage:
  python bin/outbound/render_linkedin.py --outbox <file.json>
  python bin/outbound/render_linkedin.py --outbox <file.json> --out queue.md
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

REPO = Path(__file__).resolve().parents[2]

LIMITS = {"connect": 300, "dm": 1900, "subject": 200}


def render(msg: dict, idx: int) -> tuple[str, list[str]]:
    warn: list[str] = []
    kind = str(msg.get("linkedin_kind", "connect")).lower()
    if kind not in ("connect", "dm"):
        warn.append(f"unknown linkedin_kind {kind!r}; treating as 'connect'")
        kind = "connect"

    name = msg.get("name") or msg.get("lead_slug") or "(unknown)"
    profile = msg.get("profile_url") or "(no profile URL — find manually)"
    body = str(msg.get("body", "")).strip()
    subject = str(msg.get("subject", "")).strip()

    if not body:
        warn.append("empty body")
    if len(body) > LIMITS[kind]:
        warn.append(
            f"body is {len(body)} chars, over the {LIMITS[kind]} limit for a "
            f"{kind} — LinkedIn truncates silently, so trim before pasting"
        )
    if kind == "dm" and subject and len(subject) > LIMITS["subject"]:
        warn.append(f"subject is {len(subject)} chars, over {LIMITS['subject']}")
    if kind == "connect" and subject:
        warn.append("connection notes have no subject line; it will be ignored")

    lines = [
        f"### {idx + 1}. {name}  ·  `{kind}`  ·  {len(body)}/{LIMITS[kind]} chars",
        "",
        f"- [ ] sent",
        f"- profile: {profile}",
    ]
    if kind == "dm" and subject:
        lines.append(f"- subject: {subject}")
    for w in warn:
        lines.append(f"- **WARN:** {w}")
    lines += ["", "```", body, "```", ""]
    return "\n".join(lines), warn


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Render LinkedIn drafts to a paste queue.")
    ap.add_argument("--outbox", required=True)
    ap.add_argument("--out", help="output .md path (default: alongside the outbox)")
    args = ap.parse_args(argv)

    path = Path(args.outbox)
    if not path.is_absolute():
        path = REPO / path
    if not path.exists():
        print(f"outbox not found: {path}", file=sys.stderr)
        return 3

    data = json.loads(path.read_text(encoding="utf-8-sig"))
    msgs = [m for m in data.get("messages", [])
            if isinstance(m, dict) and str(m.get("channel", "")).lower() == "linkedin"]
    if not msgs:
        print("no messages with channel='linkedin' in this outbox.")
        return 0

    batch = str(data.get("batch_id") or path.stem)
    stamp = dt.datetime.now(dt.timezone.utc).date().isoformat()

    body_parts, total_warn = [], 0
    for i, m in enumerate(msgs):
        rendered, warn = render(m, i)
        body_parts.append(rendered)
        total_warn += len(warn)

    doc = "\n".join([
        f"# LinkedIn paste queue — {batch}",
        "",
        f"Rendered {stamp}. **{len(msgs)} messages.** Nothing here has been sent.",
        "",
        "Open each profile, paste the block, send. Tick the box as you go.",
        "Pace them out — a burst of connection requests is what trips LinkedIn's",
        "automation detection, and the ban takes out apex, extro, pirate and",
        "hunter at the same time.",
        "",
        "---",
        "",
        *body_parts,
    ])

    out = Path(args.out) if args.out else path.with_name(f"{path.stem}.linkedin.md")
    if not out.is_absolute():
        out = REPO / out
    out.write_text(doc, encoding="utf-8")

    print(f"messages : {len(msgs)}")
    print(f"warnings : {total_warn}")
    print(f"queue    : {out}")
    print("nothing transmitted — LinkedIn has no send path here by design.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
