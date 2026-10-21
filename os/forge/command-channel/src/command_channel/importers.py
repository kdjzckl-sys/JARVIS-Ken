"""Read-only backfill of EXISTING send logs into the actions ledger.

Sources are opened read-only and never written. Idempotent: every imported
line carries source={"importer", "record_id"}, and a record already in the
ledger is skipped. Dry-run unless write=True.

Source survey (2026-10-21):
  FOUND, imported
    auctus-audit   bin/outbound/audit.jsonl. Transport records only (CLICKING,
                   SENT, UNCONFIRMED, SEND_FAILED). Gate decisions (ALLOW/DENY/
                   SUPPRESS/REFUSED) are not actions and are skipped. The log
                   has no id field and is append-only, so record_id is the
                   sha256 of the raw source line. It holds no body text: text
                   is null and the subject goes in `note`.
  FOUND, deliberately not imported
    runtime/autosend/*.sent.json   receipts of the same CLICKING/SENT events
                   already in audit.jsonl; importing both would double count.
    areas/network/learning/outcomes.jsonl   Kenneth's MANUAL sends (mark_sent.py),
                   not agent actions, and rewritten in place by mark_reply.py.
    areas/network/outbox/*.receipt.jsonl    draft receipts, not sends.
  NOT FOUND
    S&T Outlook backup auto-send log: the lane was never built
    (os/career/MEMORY.md 2026-10-05; bin/network/outlook_send.py absent).
    LinkedIn send log, hermes-mail send log: none exist (sends were manual / drafts only).
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterator, Optional

from . import common as c
from . import ledger

AUCTUS_DECISION = "ratified-lane:decisions/2026-09-28-auctus-email-auto-send.md"
_AUDIT_OUTCOME = {"CLICKING": "CLICKING", "SENT": "SENT", "UNCONFIRMED": "UNCONFIRMED", "SEND_FAILED": "FAILED"}


@dataclass
class ImportReport:
    importer: str
    source: str
    found: bool
    seen: int = 0
    candidates: int = 0
    already: int = 0
    added: int = 0
    invalid: list[str] = field(default_factory=list)

    def as_dict(self) -> dict:
        return self.__dict__.copy()


def _read_lines(p: Path) -> Iterator[tuple[int, bytes]]:
    with open(p, "rb") as f:                       # read-only, binary: record_id hashes raw bytes
        for n, line in enumerate(f, 1):
            line = line.rstrip(b"\r\n")
            if line.strip():
                yield n, line


def auctus_audit(root: Path) -> tuple[Path, Callable[[], Iterator[tuple[str, dict]]]]:
    src = root / "bin" / "outbound" / "audit.jsonl"

    def gen() -> Iterator[tuple[str, dict]]:
        for n, raw in _read_lines(src):
            try:
                r = json.loads(raw.decode("utf-8-sig"))
            except Exception:
                yield f"line{n}", {"_invalid": "unparseable"}
                continue
            if not isinstance(r, dict) or r.get("decision") not in _AUDIT_OUTCOME:
                continue
            rid = c.sha256_hex(raw)
            to = r.get("to")
            subject = r.get("subject")
            reasons = r.get("reasons") or []
            note = "; ".join(x for x in ([f"subject: {subject}"] if subject else [])
                             + [f"batch: {r.get('batch')}"] + [str(x) for x in reasons][:3])
            yield rid, {
                "ts_utc": r.get("ts"), "lane": "auctus-autosend", "channel": "email",
                "actor": "send_cdp" if r.get("transport") == "cdp" else "send_gmail",
                "as_identity": None, "recipient": to if isinstance(to, str) else None, "text": None,
                "trigger": "auctus-autosend batch", "approved_by": AUCTUS_DECISION, "approval_id": None,
                "outcome": _AUDIT_OUTCOME[r["decision"]], "kind": "email.cold", "note": note[:500] or None,
            }
    return src, gen


IMPORTERS = {"auctus-audit": auctus_audit}


def run(write: bool = False, root: Optional[Path] = None) -> list[dict]:
    root = root or c.REPO
    have = ledger.source_keys() if ledger.path().exists() else set()
    out = []
    for name, factory in IMPORTERS.items():
        src, gen = factory(root)
        rep = ImportReport(name, str(src), src.is_file())
        if rep.found:
            for rid, rec in gen():
                rep.seen += 1
                if "_invalid" in rec:
                    rep.invalid.append(f"{rid}: {rec['_invalid']}")
                    continue
                rep.candidates += 1
                if (name, rid) in have:
                    rep.already += 1
                    continue
                try:
                    c.parse_ts(rec["ts_utc"])
                except Exception:
                    rep.invalid.append(f"{rid[:12]}: bad ts")
                    continue
                if write:
                    rec["ts_et"] = c.to_eastern(c.parse_ts(rec["ts_utc"])).isoformat(timespec="seconds")
                    ledger.append({**rec, "source": {"importer": name, "record_id": rid,
                                                     "path": src.relative_to(root).as_posix()}})
                    have.add((name, rid))
                rep.added += 1
        out.append(rep.as_dict() | {"mode": "write" if write else "dry-run"})
    return out


NOT_IMPORTED = [
    ("runtime/autosend/*.sent.json", "FOUND, not imported: duplicates audit.jsonl CLICKING/SENT records"),
    ("areas/network/learning/outcomes.jsonl", "FOUND, not imported: Kenneth's manual sends, rewritten in place"),
    ("areas/network/outbox/*.receipt.jsonl", "FOUND, not imported: draft receipts, not sends"),
    ("S&T Outlook backup auto-send log", "NOT FOUND: lane never built (bin/network/outlook_send.py absent)"),
    ("LinkedIn send log", "NOT FOUND: LinkedIn actions to date were manual"),
    ("hermes-mail send log", "NOT FOUND: hermes-mail is drafts-only and not registered"),
]
