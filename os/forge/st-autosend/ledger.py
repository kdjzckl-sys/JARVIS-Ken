#!/usr/bin/env python3
"""The S&T auto-send ledger: one append-only, hash-chained JSONL OUTSIDE the repo.

Why outside: every row carries the recipient and the full text that went out
as Kenneth (the morning brief must show it). That is Class A contact data, and
os/forge is auto-committed and pushed. Location: %LOCALAPPDATA%\\jarvis\\st-autosend\\.
There is deliberately NO environment override for the live path (ultron 10-22
P2-1: an env override let the command channel skip its anchor check). Tests
pass a directory explicitly.

Rows (field `ev`):
  CLICKING   written BEFORE the Send click, with the full subject + body.
             A crash after this row can never produce a second send: every
             later run counts CLICKING as sent, for the cap and for dedupe.
  SENT       subject found in Gmail Sent after the click.
  UNCONFIRMED clicked, not found in Sent. Never retried automatically.
  FAILED     the compose was refused before any click (no send happened).
  HELD       a message was eligible on file but held at send time (inbox hit,
             inconclusive search, ...).
  KILL       the lane was killed; the KILLSWITCH file was written with it.

Integrity: each row stores `prev` (hash of the previous row) and `h`
(sha256 of prev + canonical row). verify() walks the chain; a broken chain
refuses every live run until Kenneth looks.

One run at a time: an OS-level lock on `run.lock` (msvcrt on Windows), so
two schedulers can never interleave two sends inside one 20-minute gap.
(ultron 10-21 P1-2: a cap checked before CLICKING is written, raced, went 7/5.)
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
from pathlib import Path

LIVE_DIR = Path(os.environ.get("LOCALAPPDATA") or (Path.home() / "AppData" / "Local")) / "jarvis" / "st-autosend"
TX = ("CLICKING", "SENT", "UNCONFIRMED")   # rows that mean "this may have gone out"
GENESIS = "0" * 64


class LedgerError(Exception):
    pass


class Ledger:
    def __init__(self, root: Path | None = None):
        self.root = Path(root) if root else LIVE_DIR
        self.path = self.root / "ledger.jsonl"
        self.killswitch = self.root / "KILLSWITCH"
        self.lockpath = self.root / "run.lock"
        self._lockfh = None

    # ------------------------------------------------------------ lock
    def lock(self) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        fh = open(self.lockpath, "a+b")
        try:
            if os.name == "nt":
                import msvcrt
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            fh.close()
            raise LedgerError("another st-autosend run holds the lock; refusing") from exc
        self._lockfh = fh

    def unlock(self) -> None:
        if self._lockfh is None:
            return
        try:
            if os.name == "nt":
                import msvcrt
                self._lockfh.seek(0)
                msvcrt.locking(self._lockfh.fileno(), msvcrt.LK_UNLCK, 1)
        except OSError:
            pass
        self._lockfh.close()
        self._lockfh = None

    def __enter__(self):
        self.lock()
        return self

    def __exit__(self, *a):
        self.unlock()

    # ------------------------------------------------------------ read
    def rows(self) -> list[dict]:
        if not self.path.exists():
            return []
        out = []
        for i, line in enumerate(self.path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise LedgerError(f"ledger line {i} is not JSON; refusing") from exc
        return out

    @staticmethod
    def _hash(prev: str, row: dict) -> str:
        body = {k: v for k, v in row.items() if k not in ("h", "prev")}
        blob = prev + json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        return hashlib.sha256(blob.encode("utf-8")).hexdigest()

    def verify(self) -> list[str]:
        prev, bad = GENESIS, []
        for i, r in enumerate(self.rows(), 1):
            if r.get("prev") != prev:
                bad.append(f"row {i}: prev link broken")
            if r.get("h") != self._hash(prev, r):
                bad.append(f"row {i}: hash mismatch (row edited)")
            prev = r.get("h") or ""
        return bad

    # ------------------------------------------------------------ write
    def append(self, ev: str, **fields) -> dict:
        self.root.mkdir(parents=True, exist_ok=True)
        rows = self.rows()
        prev = rows[-1]["h"] if rows else GENESIS
        row = {"ev": ev, "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), **fields}
        row["prev"] = prev
        row["h"] = self._hash(prev, row)
        line = json.dumps(row, ensure_ascii=False) + "\n"
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(line)
            f.flush()
            os.fsync(f.fileno())
        return row

    def kill(self, reasons: list[str]) -> None:
        """Write the KILLSWITCH (Kenneth deletes it; nothing here ever does)."""
        self.root.mkdir(parents=True, exist_ok=True)
        self.killswitch.write_text(
            "S&T auto-send KILLED " + dt.datetime.now().isoformat(timespec="seconds") + "\n"
            + "\n".join("- " + r for r in reasons)
            + "\n\nDelete this file only after reading why. The lane reverts to the manual send pack.\n",
            encoding="utf-8")
        self.append("KILL", reasons=reasons)

    # ------------------------------------------------------------ derived
    def tx_rows(self) -> list[dict]:
        """One row per send attempt that may have gone out, by `send_id`.
        A CLICKING later upgraded to SENT/UNCONFIRMED counts once."""
        by: dict[str, dict] = {}
        for r in self.rows():
            if r.get("ev") in TX and r.get("send_id"):
                by.setdefault(r["send_id"], {}).update(r)
        return list(by.values())

    def sends_on(self, day: str) -> int:
        return sum(1 for r in self.tx_rows() if r.get("day") == day)

    def last_click(self) -> dt.datetime | None:
        ts = [r["clicked_at"] for r in self.tx_rows() if r.get("clicked_at")]
        return dt.datetime.fromisoformat(max(ts)) if ts else None

    def next_slot(self) -> dt.datetime | None:
        ts = [r["next_slot"] for r in self.rows() if r.get("next_slot")]
        return dt.datetime.fromisoformat(ts[-1]) if ts else None

    def paused_until(self) -> tuple[dt.datetime, str] | None:
        """The latest run-level PAUSE (ultron re-gate R-P2-2): (until, why)."""
        ps = [r for r in self.rows() if r.get("ev") == "PAUSE" and r.get("until")]
        if not ps:
            return None
        return dt.datetime.fromisoformat(ps[-1]["until"]), str(ps[-1].get("why") or "")

    def first_live_day(self) -> dt.date | None:
        days = [r["day"] for r in self.tx_rows() if r.get("day")]
        return dt.date.fromisoformat(min(days)) if days else None

    def touched(self) -> dict[str, list[dict]]:
        out: dict[str, list[dict]] = {}
        for r in self.tx_rows():
            out.setdefault(r.get("contact", ""), []).append(r)
        return out

    def bounced(self) -> set[str]:
        """Contacts the lane itself saw bounce (BOUNCE rows), independent of mail_sync."""
        return {r.get("contact", "") for r in self.rows() if r.get("ev") == "BOUNCE"}

    def sent_ids(self) -> list[str]:
        return [r.get("contact", "") for r in self.tx_rows()]

    def unresolved_clicking(self) -> list[dict]:
        return [r for r in self.tx_rows() if r.get("ev") == "CLICKING"]

    def digest(self, day: str) -> str:
        """Every email that went out as Kenneth on `day` (ET): recipient,
        subject, full text. The morning brief reads this."""
        rows = [r for r in self.tx_rows() if r.get("day") == day]
        if not rows:
            return f"# S&T auto-send, {day}\n\nNothing went out as you.\n"
        out = [f"# S&T auto-send, {day}", "", f"{len(rows)} email(s) went out as you from {rows[0].get('sender', '?')}.", ""]
        for r in rows:
            state = {"SENT": "confirmed in Sent", "UNCONFIRMED": "clicked, NOT found in Sent; check Gmail",
                     "CLICKING": "clicked, never reconciled; check Gmail"}.get(r.get("ev"), r.get("ev"))
            out += [f"## {r.get('to')} ({r.get('contact')}), {r.get('kind')}",
                    f"Subject: {r.get('subject')}", f"State: {state}, clicked {r.get('clicked_at')}", "",
                    r.get("body", ""), ""]
        return "\n".join(out)
