#!/usr/bin/env python3
"""S&T Gmail auto-send: the one entry point.

    python os/forge/st-autosend/run.py check   [--queue Q] [--summary]   # who is eligible, and why not
    python os/forge/st-autosend/run.py hooks   [--queue Q]               # the reused-hook check alone
    python os/forge/st-autosend/run.py status                            # ledger, killswitch, cap, slot, pin
    python os/forge/st-autosend/run.py digest  [--day YYYY-MM-DD]        # what went out as Kenneth
    python os/forge/st-autosend/run.py killcheck                         # the decision's kill condition
    python os/forge/st-autosend/run.py manifest [--write]                # hash every file the gate depends on
    <browser-use venv python> os/forge/st-autosend/run.py send-next --live [--headed]

`send-next` sends AT MOST ONE email per invocation. Pacing (>= 20 min apart,
irregular minutes, weekdays 09:00-16:00 ET, 10/day) is enforced from the
ledger, so a scheduler that fires every 10 minutes cannot make a burst.

LIVE REQUIRES ALL OF (any one missing = dry run, nothing transmitted):
  --live, ST_AUTOSEND_ALLOW=1, no KILLSWITCH, an intact ledger chain, the
  `websockets` module, the send window, cap left, the slot open, AND an audit
  pin: MANIFEST.json must match the files on disk, and a file in
  os/forge/audits/ must carry the line `st-autosend-pin: <manifest digest> SHIP`.
  An edit to ANY gate this path imports (human_voice, the outreach gate and
  scorer, the slop lexicon, mailroute) changes the digest and stops live sends
  until ultron re-pins. Kenneth's permission allow-rule naming this one script
  is the last key; it is added only after the audit.
"""
from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import hashlib
import json
import os
import re
import sys
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import policy as P  # noqa: E402
import transport as T  # noqa: E402
from ledger import Ledger, LedgerError  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:  # noqa: BLE001
        pass

ST_QUEUE = P.OUTBOX / "st-emails.json"
AUDITS = P.REPO / "os" / "forge" / "audits"
MANIFEST = HERE / "MANIFEST.json"
PINNED = [  # every file whose behaviour decides what auto-sends
    HERE / "policy.py", HERE / "ledger.py", HERE / "transport.py", HERE / "run.py",
    P.OUTBOUND / "human_voice.py",
    P.OUTREACH / "gate.py", P.OUTREACH / "score.py", P.OUTREACH / "mass.json", P.OUTREACH / "levels.json",
    P.SLOP / "_lib.py", P.SLOP / "score.py", P.SLOP / "lexicon.json",
]


# ---------------------------------------------------------------- inputs

def now_utc() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def queue_path(arg: str | None, now: dt.datetime) -> Path:
    if not arg:
        return P.OUTBOX / "send-day" / f"{P.et_day(now)}.json"
    p = Path(arg)
    p = (P.REPO / p) if not p.is_absolute() else p
    p = p.resolve()
    if P.OUTBOX.resolve() not in p.parents:
        raise SystemExit(f"refused: queue must live under {P.OUTBOX}")
    return p


def load_queue(path: Path) -> list[dict]:
    d = json.loads(path.read_text(encoding="utf-8-sig"))
    items = d if isinstance(d, list) else d.get("emails", [])
    return [x for x in items if isinstance(x, dict)]


def other_live() -> list[dict]:
    try:
        return load_queue(ST_QUEUE)
    except Exception:  # noqa: BLE001
        return []


def evaluate(queue: list[dict], L: Ledger, today: dt.date) -> list[tuple[dict, list[str]]]:
    """Run the full policy over the queue. Gate-load failures deny everything."""
    live = queue + [x for x in other_live() if x.get("id") not in {q.get("id") for q in queue}]
    tx = L.tx_rows()
    sent_hooks = {f"auto-sent {r.get('contact')} {r.get('day')}": P.hook_of(r.get("body", "")) for r in tx}
    sent_bodies = [r.get("body", "") for r in tx]
    try:
        held = P.held_claim_ids()
        rows = P.gate_scores(queue)
    except P.GateUnavailable as exc:
        return [(m, [f"DENY ALL: {exc}"]) for m in queue]
    outcomes = P.outcome_rows()
    touched = L.touched()
    return [(m, P.check_message(m, live, held=held, sent_hooks=sent_hooks, sent_bodies=sent_bodies,
                                ledger_touched=touched, outcomes=outcomes, gate_rows=rows, today=today))
            for m in queue]


# ---------------------------------------------------------------- manifest / audit pin

def manifest() -> dict:
    files = {}
    for f in PINNED:
        rel = f.relative_to(P.REPO).as_posix()
        files[rel] = hashlib.sha256(f.read_bytes()).hexdigest() if f.exists() else "MISSING"
    digest = hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()
    return {"digest": digest, "files": files}


def pin_state() -> tuple[bool, str]:
    cur = manifest()
    if not MANIFEST.exists():
        return False, "no MANIFEST.json"
    try:
        saved = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return False, "MANIFEST.json unreadable"
    if saved.get("digest") != cur["digest"]:
        changed = [k for k in cur["files"] if cur["files"][k] != saved.get("files", {}).get(k)]
        return False, "files changed since MANIFEST: " + ", ".join(changed)
    line = re.compile(r"^st-autosend-pin:\s*" + cur["digest"] + r"\s+SHIP\s*$", re.M)
    for a in sorted(AUDITS.glob("*.md")) if AUDITS.exists() else []:
        if line.search(a.read_text(encoding="utf-8", errors="replace")):
            return True, f"pinned by {a.name}"
    return False, f"no audit in os/forge/audits carries `st-autosend-pin: {cur['digest'][:16]}... SHIP`"


# ---------------------------------------------------------------- preflight

def preflight(L: Ledger, live: bool, now: dt.datetime) -> list[str]:
    b = []
    if not live:
        b.append("--live not passed")
    if os.environ.get("ST_AUTOSEND_ALLOW") != "1":
        b.append("ST_AUTOSEND_ALLOW != 1")
    if L.killswitch.exists():
        b.append(f"KILLSWITCH present ({L.killswitch})")
    broken = L.verify()
    if broken:
        b.append("ledger chain broken: " + "; ".join(broken[:3]))
    ok, why = pin_state()
    if not ok:
        b.append("audit pin: " + why)
    if T.websockets is None:
        b.append("websockets missing (run under browser-use-agent\\.venv python)")
    b += pacing_blockers(L, now)
    return b


def pacing_blockers(L: Ledger, now: dt.datetime) -> list[str]:
    b = []
    if not P.in_window(now):
        b.append("outside the send window (weekdays 09:00-16:00 ET)")
    if P.cap_left(L.sends_on(P.et_day(now))) <= 0:
        b.append(f"daily cap of {P.DAILY_CAP} reached")
    last = L.last_click()
    if last and now < last + dt.timedelta(minutes=P.MIN_GAP_MIN):
        b.append(f"last send {last.isoformat()} is under {P.MIN_GAP_MIN} min ago")
    slot = L.next_slot()
    if slot and now < slot:
        b.append(f"next slot opens {P.to_eastern(slot).strftime('%H:%M')} ET")
    return b


# ---------------------------------------------------------------- commands

def cmd_check(a) -> int:
    now = now_utc()
    q = queue_path(a.queue, now)
    if not q.exists():
        print(f"no queue at {q}")
        return 0
    L = Ledger()
    res = evaluate(load_queue(q), L, P.to_eastern(now).date())
    ok = [m for m, r in res if not r]
    print(f"queue {q.relative_to(P.REPO)}: {len(ok)}/{len(res)} eligible to auto-send")
    if a.summary:
        from collections import Counter
        c = Counter(re.sub(r"[:(].*", "", x).strip()[:70] for _, r in res for x in r)
        for k, n in c.most_common():
            print(f"  {n:3d}  {k}")
        return 0
    for m, r in res:
        print(f"{'ELIGIBLE' if not r else 'manual  '}  {m.get('id')}  ({m.get('kind')})")
        for x in r:
            print(f"            - {x}")
    return 0


def cmd_hooks(a) -> int:
    now = now_utc()
    q = queue_path(a.queue, now)
    queue = load_queue(q)
    live = queue + other_live()
    L = Ledger()
    others_sent = {f"auto-sent {r.get('contact')}": P.hook_of(r.get("body", "")) for r in L.tx_rows()}
    bad = 0
    for m in queue:
        hook = P.hook_of(str(m.get("body") or ""))
        others = {f"live draft {x.get('id')}": P.hook_of(str(x.get("body") or ""))
                  for x in live if x.get("id") != m.get("id")}
        others.update(others_sent)
        r = P.hook_reuse(hook, others)
        bad += bool(r)
        print(f"{'REUSED' if r else 'unique'}  {m.get('id')}")
        for x in r[:3]:
            print(f"        - {x}")
    print(f"\n{len(queue) - bad}/{len(queue)} opening hooks unique")
    return 0


def cmd_status(a) -> int:
    now = now_utc()
    L = Ledger()
    day = P.et_day(now)
    print(f"state dir : {L.root}")
    print(f"killswitch: {'PRESENT' if L.killswitch.exists() else 'none'}")
    broken = L.verify()
    print(f"ledger    : {len(L.rows())} rows, chain {'BROKEN: ' + '; '.join(broken[:2]) if broken else 'intact'}")
    print(f"today ET  : {day}, {L.sends_on(day)}/{P.DAILY_CAP} sent")
    print(f"unresolved: {len(L.unresolved_clicking())} CLICKING")
    ok, why = pin_state()
    print(f"audit pin : {'OK, ' if ok else 'NOT LIVE, '}{why}")
    pb = pacing_blockers(L, now)
    print(f"pacing    : {'open' if not pb else '; '.join(pb)}")
    return 0


def cmd_digest(a) -> int:
    L = Ledger()
    day = a.day or P.et_day(now_utc())
    text = L.digest(day)
    print(text)
    return 0


def cmd_killcheck(a) -> int:
    L = Ledger()
    reasons = P.kill_reasons(L.sent_ids(), P.outcome_rows(), limit_seen=False)
    if not reasons:
        print(f"kill condition: clear ({len(L.sent_ids())} auto-sends so far)")
        return 0
    if L.killswitch.exists():
        print("kill condition met; KILLSWITCH already present")
    else:
        L.kill(reasons)
        print("KILLED: " + "; ".join(reasons))
    return 2


def cmd_manifest(a) -> int:
    m = manifest()
    if a.write:
        MANIFEST.write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {MANIFEST.relative_to(P.REPO)}")
    print(f"digest {m['digest']}")
    for k, v in m["files"].items():
        print(f"  {v[:16]}  {k}")
    return 0


def cmd_send_next(a) -> int:
    now = now_utc()
    try:
        L = Ledger()
        L.lock()
    except LedgerError as exc:
        print(f"refused: {exc}")
        return 3
    try:
        return asyncio.run(_send_next(a, L, now))
    finally:
        L.unlock()


async def _send_next(a, L: Ledger, now: dt.datetime) -> int:
    blockers = preflight(L, a.live, now)
    q = queue_path(a.queue, now)
    if not q.exists():
        print(f"no queue at {q}; nothing to send")
        return 0
    today = P.to_eastern(now).date()
    res = evaluate(load_queue(q), L, today)
    eligible = [m for m, r in res if not r]
    print(f"queue {q.name}: {len(eligible)}/{len(res)} eligible")
    if not eligible:
        return 0
    m = eligible[0]
    if blockers:
        print(f"DRY RUN. would send -> {m['id']} ({m.get('kind')}): {m.get('subject')}")
        for b in blockers:
            print(f"  because: {b}")
        return 0

    s = T.Session(headed=a.headed)
    send_id = uuid.uuid4().hex
    try:
        s.start()
        who = await s.signed_in_as()
        if who != T.SENDER:
            raise T.Refused(f"profile is signed in as {who or 'nobody'!r}, not {T.SENDER}")
        lim, ndr = await s.limit_state()
        if lim is None or ndr is None:
            L.append("HELD", contact=m["id"], why="limit/NDR search unreadable: holding the run")
            print("HELD: could not read the limit/NDR state")
            return 1
        if lim > 0:
            L.kill([f"{lim} Google sending-limit notice(s) in the last 24h"])
            print("KILLED: Google sending limit seen")
            return 2
        if ndr > 0:
            L.append("HELD", contact=m["id"], why=f"{ndr} mailer-daemon notice(s) in the last 24h; Kenneth looks first")
            print("HELD: a bounce notice arrived in the last 24h")
            return 1
        await s.positive_control()
        if L.unresolved_clicking():
            subj = {T.norm(x) for x in await s.sent_subjects()}
            if not subj:
                print("cannot read Sent to reconcile an earlier CLICKING row; holding")
                return 1
            for r in L.unresolved_clicking():
                L.append("SENT" if T.norm(r.get("subject", "")) in subj else "UNCONFIRMED", send_id=r["send_id"])
        heard = await s.ever_heard_from(m["to"])
        if heard is not False:
            why = "this address has written to Kenneth: his conversation" if heard else "reply search inconclusive"
            L.append("HELD", contact=m["id"], why=why)
            print(f"HELD {m['id']}: {why}")
            return 1

        def before_click() -> None:
            t = now_utc()
            if L.killswitch.exists():
                raise T.Refused("KILLSWITCH appeared before the click")
            pb = pacing_blockers(L, t)
            if pb:
                raise T.Refused("pacing closed before the click: " + "; ".join(pb))
            L.append("CLICKING", send_id=send_id, contact=m["id"], to=m["to"], subject=m["subject"],
                     body=m["body"], kind=m.get("kind"), day=P.et_day(t), clicked_at=t.isoformat(),
                     next_slot=P.next_slot(t).isoformat(), sender=T.SENDER)

        try:
            out = await s.send(m["to"], m["subject"], m["body"], before_click)
        except T.Refused as exc:
            L.append("FAILED", contact=m["id"], why=str(exc))
            print(f"NOT SENT {m['id']}: {exc}")
            return 1
        except Exception as exc:  # noqa: BLE001
            clicked = any(r.get("send_id") == send_id for r in L.tx_rows())
            out = {"status": "clicked" if clicked else "error", "why": repr(exc)}
        if out["status"] != "clicked":
            L.append("FAILED", contact=m["id"], why=f"{out['status']}: {out.get('why', '')}")
            print(f"NOT SENT {m['id']}: {out.get('why')}")
            return 1
        await asyncio.sleep(5)
        subj = {T.norm(x) for x in await s.sent_subjects()}
        if not subj:
            print("clicked; Sent unreadable, row stays CLICKING (counts as sent)")
            return 1
        ev = "SENT" if T.norm(m["subject"]) in subj else "UNCONFIRMED"
        L.append(ev, send_id=send_id)
        print(f"{ev}: {m['id']} <{m['to']}>")
        (L.root / f"digest-{P.et_day(now)}.md").write_text(L.digest(P.et_day(now)), encoding="utf-8")
        return 0
    except T.Refused as exc:
        print(f"refused: {exc}")
        return 3
    finally:
        s.stop()


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="S&T Gmail auto-send", allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", allow_abbrev=False)
    c.add_argument("--queue")
    c.add_argument("--summary", action="store_true")
    h = sub.add_parser("hooks", allow_abbrev=False)
    h.add_argument("--queue")
    sub.add_parser("status", allow_abbrev=False)
    d = sub.add_parser("digest", allow_abbrev=False)
    d.add_argument("--day")
    sub.add_parser("killcheck", allow_abbrev=False)
    mf = sub.add_parser("manifest", allow_abbrev=False)
    mf.add_argument("--write", action="store_true")
    s = sub.add_parser("send-next", allow_abbrev=False)
    s.add_argument("--queue")
    s.add_argument("--live", action="store_true")
    s.add_argument("--headed", action="store_true")
    a = ap.parse_args(argv)
    return {"check": cmd_check, "hooks": cmd_hooks, "status": cmd_status, "digest": cmd_digest,
            "killcheck": cmd_killcheck, "manifest": cmd_manifest, "send-next": cmd_send_next}[a.cmd](a)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
