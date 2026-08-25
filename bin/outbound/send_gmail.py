#!/usr/bin/env python3
"""Gmail transport adapter — the ONLY thing that puts bytes on the wire.

It does not decide anything. It reads an authorized set produced by
send_gate.py and transmits exactly that, or refuses. Every authorization
decision lives in the gate; every check here is a RE-verification, because time
passes between authorize and send and state can change in that gap.

Deliberate refusals:
  * Refuses a raw outbox. Only `*.authorized.json` written by the gate is input.
  * Re-checks the killswitch AT SEND TIME, and again before every message. The
    gate may have authorized ten minutes ago; a killswitch dropped since must
    stop the batch mid-flight, not merely block the next one.
  * Refuses an authorized set older than MAX_AGE_MIN. A stale authorization is
    not an authorization — the suppression list may have changed since.
  * Authenticates AS the configured sender_identity. It cannot send Auctus mail
    from a mailbox the gate did not authorize.
  * Idempotent. A receipt records what actually went out; a re-run skips those
    rather than double-sending. An unreadable receipt fails closed.

Credential: env var AUCTUS_GMAIL_APP_PASSWORD (a Google App Password).
Never a file, never a repo value, never an argument — argv is visible in `ps`.

Usage:
  python bin/outbound/send_gmail.py --authorized <f.authorized.json>          # dry run
  python bin/outbound/send_gmail.py --authorized <f.authorized.json> --live   # transmit
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import smtplib
import ssl
import sys
import time
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
CONFIG_PATH = HERE / "gate.config.json"
KILLSWITCH = HERE / "KILLSWITCH"
AUDIT_LOG = HERE / "audit.jsonl"

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

# An authorized set older than this is refused. The suppression list, the
# killswitch, and the daily cap can all have moved since the gate ran.
MAX_AGE_MIN = 30

# Seconds between sends. Consumer Gmail flags burst patterns, and a human does
# not send 25 messages in four seconds.
SEND_DELAY_SEC = 20


class Refused(Exception):
    """Hard stop. Nothing is transmitted."""


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def audit(rec: dict) -> None:
    rec.setdefault("ts", now().isoformat())
    rec.setdefault("gate_version", 1)
    with AUDIT_LOG.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")


def load_config() -> dict:
    if not CONFIG_PATH.exists():
        raise Refused(f"config missing: {CONFIG_PATH}")
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))
    if not cfg.get("sender_identity"):
        raise Refused("sender_identity is unset in gate.config.json")
    if not cfg.get("physical_address"):
        raise Refused("physical_address is unset in gate.config.json (CAN-SPAM)")
    return cfg


def preflight(requested_live: bool) -> tuple[bool, list[str]]:
    blockers: list[str] = []
    if not requested_live:
        blockers.append("--live not passed")
    if os.environ.get("AUCTUS_ALLOW_SEND") != "1":
        blockers.append("AUCTUS_ALLOW_SEND != 1")
    if KILLSWITCH.exists():
        blockers.append("killswitch present")
    if not os.environ.get("AUCTUS_GMAIL_APP_PASSWORD"):
        blockers.append("AUCTUS_GMAIL_APP_PASSWORD unset")
    return (not blockers), blockers


def load_authorized(path: Path) -> tuple[str, list[dict]]:
    if not path.name.endswith(".authorized.json"):
        raise Refused(
            f"not a gate-authorized set: {path.name}. This adapter transmits only "
            "files named '*.authorized.json' written by send_gate.py. Run the gate."
        )
    if not path.exists():
        raise Refused(f"authorized set not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8-sig"))

    stamp = data.get("authorized_at")
    if not stamp:
        raise Refused("authorized set has no 'authorized_at' timestamp")
    try:
        when = dt.datetime.fromisoformat(stamp)
    except Exception as exc:
        raise Refused(f"unparseable authorized_at: {exc}")

    age_min = (now() - when).total_seconds() / 60
    if age_min > MAX_AGE_MIN:
        raise Refused(
            f"authorized set is {age_min:.0f} min old (max {MAX_AGE_MIN}). Re-run "
            "the gate — suppression and cap state may have changed since."
        )
    if age_min < -5:
        raise Refused("authorized_at is in the future; refusing (clock skew or tampering)")

    msgs = data.get("messages")
    if not isinstance(msgs, list) or not msgs:
        raise Refused("authorized set has no messages")
    return str(data.get("batch_id") or path.stem), msgs


def receipt_path(auth_path: Path) -> Path:
    return auth_path.with_name(auth_path.name.replace(".authorized.json", ".sent.json"))


def already_sent(auth_path: Path) -> set[str]:
    rp = receipt_path(auth_path)
    if not rp.exists():
        return set()
    try:
        data = json.loads(rp.read_text(encoding="utf-8-sig"))
    except Exception:
        raise Refused(f"receipt exists but is unreadable: {rp}. Refusing to re-send.")
    return {str(r["to"]).lower() for r in data.get("sent", []) if r.get("to")}


def build(msg: dict, cfg: dict) -> EmailMessage:
    em = EmailMessage()
    em["From"] = cfg["sender_identity"]
    em["To"] = msg["to"]
    em["Subject"] = msg["subject"]
    em["Date"] = formatdate(localtime=True)
    em["Message-ID"] = make_msgid(domain="gmail.com")
    if msg.get("reply_to"):
        em["Reply-To"] = msg["reply_to"]
    em.set_content(msg["body"])
    return em


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Gmail transport for gate-authorized mail.")
    ap.add_argument("--authorized", required=True)
    ap.add_argument("--live", action="store_true")
    args = ap.parse_args(argv)

    cfg = load_config()
    path = Path(args.authorized)
    if not path.is_absolute():
        path = REPO / path
    batch_id, messages = load_authorized(path)
    sent_before = already_sent(path)
    is_live, blockers = preflight(args.live)

    print(f"batch     : {batch_id}")
    print(f"sender    : {cfg['sender_identity']}")
    print(f"messages  : {len(messages)}")
    if sent_before:
        print(f"skipping  : {len(sent_before)} already transmitted (idempotent re-run)")
    print(f"mode      : {'LIVE' if is_live else 'DRY RUN'}")
    for b in blockers:
        print(f"  dry-run because: {b}")

    todo = [m for m in messages if str(m.get("to", "")).lower() not in sent_before]
    if not todo:
        print("nothing left to send.")
        return 0

    if not is_live:
        for m in todo:
            print(f"  WOULD SEND -> {m['to']}  |  {m['subject']}")
        print("\ndry run — no connection opened, nothing transmitted.")
        return 0

    pw = os.environ["AUCTUS_GMAIL_APP_PASSWORD"]
    ctx = ssl.create_default_context()
    results: list[dict] = []

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as s:
            s.starttls(context=ctx)
            s.login(cfg["sender_identity"], pw)
            print(f"authenticated as {cfg['sender_identity']}")

            for i, m in enumerate(todo):
                # Re-check between every message: a killswitch dropped mid-batch
                # must stop the remainder, not merely block the next batch.
                if KILLSWITCH.exists():
                    print("KILLSWITCH appeared mid-batch — stopping.")
                    audit({"batch": batch_id, "decision": "ABORT", "live": True,
                           "reasons": ["killswitch mid-batch"]})
                    break
                try:
                    s.send_message(build(m, cfg))
                    results.append({"to": m["to"], "subject": m["subject"],
                                    "lead": m.get("lead_slug"), "ts": now().isoformat()})
                    audit({"batch": batch_id, "decision": "SENT", "to": m["to"],
                           "lead": m.get("lead_slug"), "live": True, "reasons": []})
                    print(f"  sent -> {m['to']}")
                except Exception as exc:
                    audit({"batch": batch_id, "decision": "SEND_FAILED", "to": m.get("to"),
                           "live": True, "reasons": [repr(exc)]})
                    print(f"  FAILED -> {m.get('to')}: {exc}", file=sys.stderr)
                if i < len(todo) - 1:
                    time.sleep(SEND_DELAY_SEC)
    finally:
        if results:
            rp = receipt_path(path)
            prior: list = []
            if rp.exists():
                try:
                    prior = json.loads(rp.read_text(encoding="utf-8-sig")).get("sent", [])
                except Exception:
                    prior = []
            rp.write_text(json.dumps({"batch_id": batch_id, "sent": prior + results},
                                     indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"receipt: {rp}")

    print(f"\ntransmitted {len(results)} of {len(todo)}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Refused as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        audit({"decision": "REFUSED", "reasons": [str(exc)], "live": False})
        sys.exit(2)
