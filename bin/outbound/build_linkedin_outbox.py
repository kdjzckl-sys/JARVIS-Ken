#!/usr/bin/env python3
"""Build the LinkedIn paste queue from the gated warm list. NEVER transmits.

Class C. Stdlib only, no model, no keys, no network, no send path.

THE GAP THIS CLOSES
-------------------
`render_linkedin.py` renders an outbox JSON into a paste queue, and SOP section 2
tells you to run it against `<linkedin-outbox.json>`. **Nothing has ever produced that
file.** `build_outbox.py` serves the 7-address email lane -- it takes its recipients
from the send gate's loader, which reads `warm-list.json -> contacts[]`. The 464-row
`linkedin_only` bucket, which is the entire real channel of this lane, had no builder
at all.

That is the same defect as `build_outbox` on 2026-09-06 (a stage owner named in the
manifest with no script behind it) and the setter queue on 2026-09-12 (a step nothing
referenced). Three times now the missing piece was not the hard part -- it was the
join between two working halves.

WHAT IT REFUSES
---------------
  * A template with no `.cleared.json` receipt, or a receipt whose `body_sha256` no
    longer matches -- reusing `require_receipt` from build_outbox so the hash rule has
    exactly one implementation.
  * A template whose `channel` is not `linkedin`. The email template and the DM
    template are cleared separately and are not interchangeable.
  * Any row outside `linkedin_only`. `contacts`, `review` and `prior_contact` are not
    reachable from here -- SOP section 4.1, the buckets never merge.
  * Any row carrying `gate_reason` or `status: gated`, even if it somehow sits in
    `linkedin_only`. gate_queue.py moves those out; this is the belt to that braces.
  * Anyone already touched: a prior_contact name, a logged conversation outcome, a
    captured reply, or `touches > 0`. A warm network is finite and non-renewable, and
    a duplicate first touch spends a contact to say nothing.
  * A row with no usable first name. Personalizing nothing reads as a mail merge, so
    it skips rather than guesses.

Identity here is a NAME and a profile URL, not an email -- so the email-keyed
exclusions in build_outbox (`already_sent`, `replied`) do not apply and are
deliberately not reused. Name matching is the honest instrument for this channel.

USAGE
  python bin/outbound/build_linkedin_outbox.py --template areas/primerica/templates/first-touch-linkedin.md --limit 25
  python bin/outbound/build_linkedin_outbox.py --template <t.md> --limit 25 --write
  then: python bin/outbound/render_linkedin.py --outbox areas/primerica/outbox/<batch>.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))

from build_outbox import Refused, first_name, parse_template, require_receipt  # noqa: E402

ENC = "utf-8-sig"
LANE = "primerica"
LIST = REPO / "areas" / "primerica" / "warm-list.json"
LEDGER = REPO / "areas" / "primerica" / "conversations.jsonl"
REPLIES = REPO / "areas" / "primerica" / "replies.jsonl"
SENT = REPO / "areas" / "primerica" / "sent.jsonl"
OUTBOX_DIR = REPO / "areas" / "primerica" / "outbox"

DM_LIMIT = 1900       # render_linkedin's practical cap; replies drop above it
CONNECT_LIMIT = 300   # LinkedIn's hard cap on a connection note


class Backpressure(Refused):
    """The queue is full. A normal state of a working pipeline, not a fault.

    Exits 3 so an orchestrator can tell "declined on purpose" from "broke". Treating
    backpressure as a failure stops every downstream stage, which is how a correct
    refusal to build hides the reply queue Kenneth actually needed to see.
    """


EXIT_BACKPRESSURE = 3


def cap_for(form: str) -> int:
    return CONNECT_LIMIT if form == "connect" else DM_LIMIT


def name_key(s) -> str:
    return re.sub(r"[^a-z]", "", str(s or "").lower())


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding=ENC).splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except Exception:
                continue
    return out


def already_queued() -> dict[str, str]:
    """Anyone sitting in an outbox batch already.

    A batch on disk marks nobody as touched -- `touches` stays 0 until a reply or a
    logged outcome. So without this, building twice queues the SAME people twice and
    Kenneth pastes to them twice. There is no instrument for "pasted" (the checkbox is
    in a markdown file), so the fail-closed reading is that anyone already queued is
    spoken for. An unreadable batch fails the whole build rather than risking a repeat.
    """
    out: dict[str, str] = {}
    if not OUTBOX_DIR.exists():
        return out
    for path in sorted(OUTBOX_DIR.glob("linkedin-*.json")):
        try:
            doc = json.loads(path.read_text(encoding=ENC))
        except Exception as exc:
            raise Refused(
                f"outbox batch unreadable: {path.name} ({exc}). Cannot prove who is "
                "already queued; refusing to build a batch that might repeat a touch.")
        for msg in doc.get("messages") or []:
            if isinstance(msg, dict):
                key = name_key(msg.get("name") or msg.get("to_name"))
                if key:
                    out.setdefault(key, f"already queued in {path.name}")
    return out


def open_wip() -> int:
    """Queued people who have not been pasted yet -- the real backlog.

    The pacing rule was a comment until this existed. Three runs of the orchestrator
    queued 45 people in fifteen minutes while none had been pasted, because a batch
    file does not mark anyone as touched and nothing checked the backlog. Advisory
    pacing is not pacing.

    Until 2026-09-16 "pasted" had no instrument, so this inferred it from a reply or
    an outcome. That proxy cannot tell "pasted, still silent" from "never pasted",
    and it resolves both as backlog -- so a batch that WAS fully pasted kept blocking
    the next one until people answered, which is the one thing Kenneth does not
    control. `sent.jsonl` is now the direct signal; the reply and outcome sets stay in
    the union so August's threads, sent before the ledger existed, still count as done.
    """
    worked = {name_key(r.get("person")) for r in load_jsonl(SENT)}
    worked |= {name_key(r.get("person")) for r in load_jsonl(LEDGER)}
    worked |= {name_key(r.get("from")) for r in load_jsonl(REPLIES)}
    return sum(1 for key in already_queued() if key not in worked)


def excluded_names() -> tuple[set[str], dict[str, str]]:
    """Everyone already touched or already queued, and why. Fails closed."""
    if not LIST.exists():
        raise Refused(f"warm list missing: {LIST}. Build it first -- /primerica step 2.")
    try:
        data = json.loads(LIST.read_text(encoding=ENC))
    except Exception as exc:
        raise Refused(f"warm list unreadable: {exc}. Cannot prove who was already "
                      "contacted; refusing to build a batch that might repeat a touch.")

    why: dict[str, str] = {}
    for row in data.get("prior_contact") or []:
        why.setdefault(name_key(row.get("name")), "already contacted (prior_contact)")
    for row in load_jsonl(LEDGER):
        why.setdefault(name_key(row.get("person")),
                       f"has a logged outcome ({row.get('outcome')})")
    for row in load_jsonl(REPLIES):
        why.setdefault(name_key(row.get("from")), "already replied")
    for key, reason in already_queued().items():
        why.setdefault(key, reason)
    return set(why), why


def build(tpl_path: Path, limit: int):
    meta, body = parse_template(tpl_path)
    require_receipt(tpl_path, body)

    channel = str(meta.get("channel", "")).strip().lower()
    if channel != "linkedin":
        raise Refused(
            f"template channel is {channel!r}, not 'linkedin'. The email template and "
            "the DM template are cleared separately and are not interchangeable.")

    form = str(meta.get("linkedin_form", "dm")).strip().lower()
    if form not in ("dm", "connect"):
        raise Refused(f"unknown linkedin_form: {form!r}. Expected 'dm' or 'connect'.")
    cap = CONNECT_LIMIT if form == "connect" else DM_LIMIT

    data = json.loads(LIST.read_text(encoding=ENC))
    queue = data.get("linkedin_only") or []
    if not queue:
        raise Refused("linkedin_only is empty. Nothing to build.")

    skip_keys, skip_why = excluded_names()
    messages, skipped = [], []

    for row in queue:
        name = (row.get("name") or "").strip()
        key = name_key(name)

        if row.get("gate_reason") or str(row.get("status", "")).lower() == "gated":
            skipped.append((name, f"GATED: {row.get('gate_reason', 'status=gated')}"))
            continue
        if key in skip_keys:
            skipped.append((name, skip_why[key]))
            continue
        try:
            if int(str(row.get("touches") or 0)) > 0:
                skipped.append((name, f"touches={row.get('touches')}"))
                continue
        except ValueError:
            skipped.append((name, f"touches unparseable: {row.get('touches')!r}"))
            continue

        first = first_name(name)
        if not first:
            skipped.append((name or "(blank)", "no usable first name"))
            continue
        if not (row.get("linkedin") or "").strip():
            skipped.append((name, "no profile URL -- nowhere to paste it"))
            continue

        text = body.replace("{{first_name}}", first)
        left = re.findall(r"\{\{(\w+)\}\}", text)
        if left:
            skipped.append((name, f"unfilled token(s): {', '.join(sorted(set(left)))}"))
            continue
        if len(text) > cap:
            skipped.append((name, f"{len(text)} chars over the {form} cap of {cap}"))
            continue

        messages.append({
            # render_linkedin.py filters on a PER-MESSAGE `channel` and reads `name`.
            # A top-level channel is invisible to it, and the failure is silent:
            # "no messages with channel='linkedin'" on a file full of them.
            "channel": "linkedin",
            "name": name,
            "to_name": name,
            "profile_url": (row.get("linkedin") or "").strip(),
            "linkedin_kind": form,
            "body": text,
            "company": row.get("company") or "",
            "title": row.get("title") or "",
            "consent_basis": row.get("consent_basis") or "",
        })
        if len(messages) >= limit:
            break

    return meta, messages, skipped, form


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Build the LinkedIn paste queue from the gated warm list. "
                    "Never transmits -- Kenneth pastes, CLAUDE.md section 6.")
    ap.add_argument("--template", required=True)
    ap.add_argument("--limit", type=int, default=25,
                    help="max messages in this batch (default 25)")
    ap.add_argument("--preview", type=int, default=3,
                    help="print the first N fully rendered bodies (default 3)")
    ap.add_argument("--write", action="store_true",
                    help="write the outbox + cohort files. Default is dry-run.")
    ap.add_argument("--max-open", type=int, default=None,
                    help="refuse to build while this many queued people are still "
                         "unpasted (default: the --limit for this run)")
    ap.add_argument("--force", action="store_true",
                    help="build anyway despite an unpasted backlog. Say why out loud.")
    a = ap.parse_args(argv)

    tpl = Path(a.template)
    if not tpl.is_absolute():
        tpl = REPO / tpl
    if not tpl.exists():
        print(f"template not found: {tpl}", file=sys.stderr)
        return 1

    ceiling = a.max_open if a.max_open is not None else a.limit
    try:
        backlog = open_wip()
        if backlog >= ceiling and not a.force:
            raise Backpressure(
                f"{backlog} queued contact(s) have not been pasted yet (ceiling "
                f"{ceiling}). Building another batch does not create outreach, it "
                "creates a bigger backlog -- and pacing is the one thing protecting "
                "the account. Paste the existing queue, or pass --force with a reason.")
        meta, messages, skipped, form = build(tpl, a.limit)
    except Backpressure as exc:
        print(f"HELD: {exc}", file=sys.stderr)
        return EXIT_BACKPRESSURE
    except Refused as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 1

    print("LINKEDIN OUTBOX   {}".format("WRITE" if a.write else "DRY RUN"))
    print("   template   {}  (channel=linkedin, form={})".format(tpl.name, form))
    print("   queued     {}".format(len(messages)))
    print("   skipped    {}".format(len(skipped)))
    print()

    if skipped:
        reasons: dict[str, int] = {}
        for _, why in skipped:
            head = why.split(":")[0].split("(")[0].strip()
            reasons[head] = reasons.get(head, 0) + 1
        print("SKIPPED, by reason -- a skip is information, not noise:")
        for why, n in sorted(reasons.items(), key=lambda kv: -kv[1]):
            print("   {:>4}  {}".format(n, why))
        print()

    for msg in messages[:max(0, a.preview)]:
        print("-" * 72)
        print("{}  ({}{})".format(msg["to_name"],
                                  msg["title"] or "no title",
                                  " @ " + msg["company"] if msg["company"] else ""))
        print("   {}".format(msg["profile_url"]))
        print("   {} chars of the {} cap".format(len(msg["body"]), cap_for(form)))
        print()
        print("   " + msg["body"])
        print()
    if messages:
        print("-" * 72)

    if not messages:
        print("Nothing to queue. Every remaining row was skipped for a reason above.")
        return 0

    if not a.write:
        print("DRY RUN. Nothing written. Re-run with --write to create the outbox.")
        print("Read the first few bodies above before you do -- a template flaw that")
        print("reaches {} people is recoverable and one that reaches every remaining"
              .format(len(messages)))
        print("row is not.")
        return 0

    OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    batch = f"linkedin-{date.today().isoformat()}-{stamp[-6:]}"
    out = OUTBOX_DIR / f"{batch}.json"
    out.write_text(json.dumps({
        "lane": LANE,
        "batch": batch,
        "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "channel": "linkedin",
        "linkedin_form": form,
        "template": str(tpl.relative_to(REPO)) if tpl.is_relative_to(REPO) else str(tpl),
        "touch": meta.get("touch", 1),
        "compliance_approval": meta.get("compliance_approval", ""),
        "_paste": "Hand-pasted by Kenneth. CLAUDE.md section 6 bans headless-SCHEDULED "
                  "LinkedIn actions and routes LinkedIn work as interactive-via-extro, "
                  "so interactive driving is permitted -- the manual paste is a risk "
                  "judgement about burst detection on an account carrying five lanes, "
                  "not a prohibition. Nothing in this file transmits either way.",
        "messages": messages,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # capture_replies --scope wants a cohort roster to measure this batch against.
    cohort = REPO / "areas" / "primerica" / f"cohort-{batch}.csv"
    cohort.write_text(
        "name,profile_url\n" + "".join(
            '"{}","{}"\n'.format(m["to_name"].replace('"', '""'), m["profile_url"])
            for m in messages), encoding="utf-8")

    print("wrote {} message(s)".format(len(messages)))
    print("   outbox  {}".format(out.relative_to(REPO)))
    print("   cohort  {}".format(cohort.relative_to(REPO)))
    print()
    print("Next, and it does not send either:")
    print("   python bin/outbound/render_linkedin.py --outbox {}".format(
        out.relative_to(REPO)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
