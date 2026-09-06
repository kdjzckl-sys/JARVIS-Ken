#!/usr/bin/env python3
"""Render a cleared Primerica template against the warm list into an outbox batch.

Class C. Stdlib only, no model, no keys, no network, NO SEND PATH.

WHY THIS FILE EXISTS
--------------------
`bin/sop/manifest/primerica-warm-outreach.json` names `build_outbox` as the owner
of the "Queued to outbox" stage. There was no such script. The lane had a list
importer, a template gate, a send gate and a transmitter, and nothing in between
them -- so the stage that turns "a cleared template" into "a batch the gate can
read" was a name in a manifest.

This is that step and nothing else. It writes a JSON file. It never opens a
socket.

WHAT IT REFUSES
---------------
  * A template with no `.cleared.json` receipt -- ungated copy does not queue.
  * A receipt whose `body_sha256` no longer matches the template. Editing after
    clearance is the failure this hash exists to catch.
  * A null `physical_address` -- CAN-SPAM, and the send gate would deny it later
    anyway. Better here, where the whole batch fails at once.
  * Any recipient the send gate would not accept. The allowed set comes from
    `send_gate.load_verified_recipients("primerica")`, not from a second reading
    of the warm list -- one source, so the builder cannot queue someone the gate
    then denies.
  * Anyone suppressed, anyone who already replied, anyone already sent this touch.

USAGE
  python bin/outbound/build_outbox.py --template areas/primerica/templates/first-touch.md
  python bin/outbound/build_outbox.py --template <t> --limit 10 --preview
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))

import send_gate  # noqa: E402

ENC = "utf-8-sig"
LANE = "primerica"
OUTBOX_DIR = REPO / "areas" / "primerica" / "outbox"
REPLIES = REPO / "areas" / "primerica" / "replies.jsonl"


class Refused(Exception):
    pass


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def rel(path: Path) -> str:
    """Repo-relative when it can be, absolute when it can't. Never raises."""
    try:
        return str(path.relative_to(REPO))
    except ValueError:
        return str(path)


def parse_template(path: Path) -> tuple[dict, str]:
    try:
        raw = path.read_text(encoding=ENC)
    except OSError as exc:
        raise Refused(f"cannot read template: {exc}")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if not m:
        raise Refused("template has no front matter; check_template.py requires it")
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip().lower()] = v.strip()
    return fm, m.group(2)


def require_receipt(path: Path, body: str) -> dict:
    """The template must have passed the gate, and be the version that passed."""
    receipt_path = Path(str(path) + ".cleared.json")
    if not receipt_path.exists():
        raise Refused(
            f"no clearance receipt: {receipt_path.name} is missing. Run:\n"
            f"  python bin/sop/check_template.py {path}"
        )
    try:
        receipt = json.loads(receipt_path.read_text(encoding=ENC))
    except Exception as exc:
        raise Refused(f"receipt unreadable: {exc}")

    actual = hashlib.sha256(body.encode("utf-8")).hexdigest()
    if receipt.get("body_sha256") != actual:
        raise Refused(
            "the template has changed since it was cleared -- the receipt is for an\n"
            "earlier version of this body. Re-gate it:\n"
            f"  python bin/sop/check_template.py {path}"
        )
    return receipt


def first_name(full: str) -> str:
    """Best-effort given name. A blank one is a reason to skip, not to guess."""
    cleaned = re.sub(r"[^\w\s'\-]", " ", str(full or "")).strip()
    if not cleaned:
        return ""
    head = cleaned.split()[0]
    # A single initial personalizes nothing and reads as a mail merge.
    return "" if len(head.strip(".'-")) < 2 else head


def already_sent(touch: str) -> set[str]:
    """Addresses that already received this touch, from .sent.json receipts."""
    seen: set[str] = set()
    if not OUTBOX_DIR.exists():
        return seen
    for receipt in OUTBOX_DIR.glob("*.sent.json"):
        try:
            data = json.loads(receipt.read_text(encoding=ENC))
        except Exception:
            # An unreadable receipt is not proof nobody was sent to. Fail closed
            # on the whole build rather than quietly re-sending to that batch.
            raise Refused(
                f"send receipt unreadable: {receipt.name}. Cannot prove who already "
                "received this touch; refusing to build a batch that might repeat it."
            )
        if str(data.get("touch", touch)) != str(touch):
            continue
        for row in data.get("sent") or data.get("messages") or []:
            if isinstance(row, dict):
                addr = str(row.get("to", "")).strip().lower()
                if addr:
                    seen.add(addr)
    return seen


def replied() -> set[str]:
    """A reply ends the sequence. It does not matter which way it went."""
    out: set[str] = set()
    if not REPLIES.exists():
        return out
    for line in REPLIES.read_text(encoding=ENC).splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            row = json.loads(line)
        except Exception:
            continue
        addr = str(row.get("from") or row.get("to") or "").strip().lower()
        if addr:
            out.add(addr)
    return out


def build(args) -> int:
    template = Path(args.template)
    if not template.is_absolute():
        template = REPO / template

    fm, body = parse_template(template)
    receipt = require_receipt(template, body)

    subject = fm.get("subject", "").strip()
    if not subject:
        raise Refused("template front matter has no `subject:`; the send gate requires one")
    touch = fm.get("touch", "1").strip()

    cfg = send_gate.load_config()          # denies on a null physical_address
    address = str(cfg["physical_address"]).strip()
    suppressed = send_gate.load_suppression()
    allowed = send_gate.load_verified_recipients(LANE)   # contacts[] only

    skip_sent = already_sent(touch)
    skip_replied = replied()

    limit = args.limit if args.limit is not None else int(cfg["daily_cap"])

    messages, skipped = [], []
    for addr, name in sorted(allowed.items()):
        if addr in suppressed:
            skipped.append((addr, "suppressed"))
            continue
        if addr in skip_replied:
            skipped.append((addr, "already replied — out of the sequence"))
            continue
        if addr in skip_sent:
            skipped.append((addr, f"already received touch {touch}"))
            continue
        given = first_name(name)
        if not given:
            skipped.append((addr, "no usable first name — personalization would be fake"))
            continue
        if len(messages) >= limit:
            skipped.append((addr, f"over the {limit}-message cap for this batch"))
            continue

        rendered = (body
                    .replace("{{first_name}}", given)
                    .replace("{{name}}", str(name))
                    .replace("{{physical_address}}", address)
                    .strip())
        if "{{" in rendered:
            leftover = re.findall(r"\{\{[^}]+\}\}", rendered)
            raise Refused(
                f"unsubstituted token(s) in the rendered body: {', '.join(sorted(set(leftover)))}"
            )
        msg = {
            "to": addr,
            "subject": subject.replace("{{first_name}}", given),
            "body": rendered,
            "lead_slug": None,
            "recipient_name": name,
            "touch": touch,
        }

        # Run the send gate's own checker now, so this builder's contract is
        # "everything I queue, the gate accepts." Otherwise a row the gate will
        # deny -- an address whose local part trips the enrichment-pattern
        # heuristic, say -- surfaces later as a confusing deny on a live batch
        # instead of here, where the fix is free.
        ok, reasons, _ = send_gate.check_message(msg, len(messages), cfg, suppressed, allowed)
        if not ok:
            skipped.append((addr, "the send gate would deny this: " + "; ".join(reasons)))
            continue

        messages.append(msg)

    batch_id = f"{date.today().isoformat()}-touch{touch}"
    payload = {
        "batch_id": batch_id,
        "lane": LANE,
        "built_at": now_iso(),
        "template": rel(template),
        "template_body_sha256": receipt.get("body_sha256"),
        "compliance_approval": receipt.get("compliance_approval"),
        "touch": touch,
        "messages": messages,
    }

    print(f"template     : {rel(template)}  (touch {touch})")
    print(f"receipt      : clean, body hash matches")
    print(f"sendable set : {len(allowed)} addresses in warm-list contacts[]")
    print(f"queued       : {len(messages)}  (cap {limit})")
    print(f"skipped      : {len(skipped)}")
    for addr, why in skipped[:20]:
        print(f"  - {addr}: {why}")
    if len(skipped) > 20:
        print(f"  ... {len(skipped) - 20} more")

    if args.preview:
        for msg in messages[: args.preview]:
            print("\n" + "-" * 62)
            print(f"To      : {msg['to']}")
            print(f"Subject : {msg['subject']}")
            print()
            print(msg["body"])
        print("\n" + "-" * 62)

    if args.dry_run:
        print("\ndry run — nothing written.")
        return 0
    if not messages:
        print("\nnothing to queue; no outbox written.")
        return 1

    OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTBOX_DIR / f"{batch_id}.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nwrote {out}")
    print("This is queued, not authorized and not sent. Next:")
    print(f"  python bin/outbound/send_gate.py authorize --outbox {rel(out)} --lane primerica")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Render a cleared Primerica template into an outbox batch. Never sends.")
    ap.add_argument("--template", required=True)
    ap.add_argument("--limit", type=int, default=None,
                    help="max messages in this batch (default: the gate's daily_cap)")
    ap.add_argument("--preview", type=int, metavar="N", default=0,
                    help="print the first N fully rendered bodies")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    try:
        return build(args)
    except (Refused, send_gate.Denied) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
