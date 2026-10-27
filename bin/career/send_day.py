"""send_day.py - the S&T pull system. Class C, offline, nothing sends.

One question per send day: what are the (up to) 20 best ready emails Kenneth
should send today, and is there enough ready supply behind them?

Sources (SHU mailbox, S&T lane only, verified addresses only):
  1. areas/network/outbox/*/*.md   status: draft-not-sent, email_status: verified
  2. areas/network/outbox/*.json   items with to/subject/body, email_status verified
  3. areas/network/outbox/*/drafts.json follow-ups, included only when
     os/career/outreach/followups.py says that id is DUE.

Excluded: contact already has first_touch (first touches), email_bounced /
email_dead on the contact, cut-by-kenneth, non-S&T lanes, held/ folders, .bak.
Dedup by contact id; the newest draft file wins.

Order: due follow-ups -> small-firm / FI campaigns -> analyst/associate/vp ->
everyone else -> bank/large-firm MD call asks last (md gate; flagged, Kenneth's call).

Usage:
  py -3 bin/career/send_day.py                 # build today's page (cap 20)
  py -3 bin/career/send_day.py --date 2026-10-23 --cap 20
  py -3 bin/career/send_day.py --gate --floor 40   # exit 0 = buffer healthy, 1 = short
Outputs: areas/network/outbox/send-day/<date>.json, SEND.html (via
os/career/outreach/sendpage.py) and supply.json (what the gate read).
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTBOX = ROOT / "areas" / "network" / "outbox"
CONTACTS = ROOT / "areas" / "network" / "contacts"
SMALL_HINTS = ("small-firm", "shu-fi", "2026-10-20-shu")
FENCE = "`" * 3


def front(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    out = {}
    if not m:
        return out
    for line in m.group(1).splitlines():
        mm = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if mm:
            v = mm.group(2).split("  #")[0].strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            out[mm.group(1)] = v
    return out


_contact_cache = {}


def contact(cid):
    if cid not in _contact_cache:
        p = CONTACTS / f"{cid}.md"
        _contact_cache[cid] = front(p.read_text(encoding="utf-8")) if p.exists() else None
    return _contact_cache[cid]


def md_body(text):
    i = text.find("## Body")
    if i < 0:
        return None
    a = text.find(FENCE, i)
    if a < 0:
        return None
    a = text.find("\n", a) + 1
    b = text.find(FENCE, a)
    return text[a:b].strip("\n") if b > a else None


def items_from_json(p):
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return []
    if isinstance(d, dict):
        for v in d.values():
            if isinstance(v, list) and v and isinstance(v[0], dict) and "to" in v[0]:
                return v
        return []
    return d if isinstance(d, list) else []


def due_followups():
    try:
        p = subprocess.run([sys.executable, str(ROOT / "os/career/outreach/followups.py"), "--json"],
                           capture_output=True, text=True, encoding="utf-8", cwd=str(ROOT), timeout=120)
        return {r["id"]: r for r in json.loads(p.stdout) if r.get("state") == "due"}
    except Exception as e:
        print(f"WARN followups.py unreadable: {e}", file=sys.stderr)
        return {}


def collect():
    cands = {}  # id -> item (newest file wins)
    skipped = {}

    def skip(cid, why):
        skipped.setdefault(why, []).append(cid)

    def offer(item, mtime):
        cur = cands.get(item["id"])
        if cur is None or mtime > cur["_mtime"]:
            item["_mtime"] = mtime
            cands[item["id"]] = item

    due = due_followups()

    for p in sorted(OUTBOX.glob("*/*.md")):
        if p.name.lower() == "readme.md" or "held" in p.parts:
            continue
        t = p.read_text(encoding="utf-8")
        f = front(t)
        if f.get("status") != "draft-not-sent":
            continue
        cid = f.get("id") or p.stem
        if f.get("email_status") != "verified" or "@" not in f.get("to", ""):
            skip(cid, "not verified")
            continue
        if f.get("lane") and f["lane"] != "s-and-t":
            continue
        body = md_body(t)
        if not body:
            skip(cid, "no body block")
            continue
        offer({"id": cid, "to": f["to"], "subject": f.get("subject", ""), "body": body,
               "level": f.get("level", ""), "campaign": f.get("campaign", ""),
               "kind": "first", "src": str(p.relative_to(ROOT))}, p.stat().st_mtime)

    for p in sorted(OUTBOX.glob("*.json")):
        if "receipt" in p.name or "held" in p.name or "pre-" in p.name or "failover" in p.name:
            continue
        for it in items_from_json(p):
            cid = it.get("id")
            if not cid or "@" not in str(it.get("to", "")):
                continue
            if it.get("email_status") != "verified":
                continue
            if it.get("lane") and it["lane"] != "s-and-t":
                continue
            if str(it.get("status", "")).startswith("cut"):
                continue
            offer({"id": cid, "to": it["to"], "subject": it.get("subject", ""), "body": it.get("body", ""),
                   "level": it.get("tier", ""), "campaign": it.get("campaign", p.stem),
                   "kind": "first", "src": str(p.relative_to(ROOT))}, p.stat().st_mtime)

    fus = {}
    for p in sorted(OUTBOX.glob("*/drafts.json")):
        for it in items_from_json(p):
            if it.get("id") in due:
                fus[it["id"]] = {"id": it["id"], "to": it["to"], "subject": it.get("subject", ""),
                                 "body": it["body"], "level": it.get("level", ""), "campaign": "follow-up",
                                 "kind": "followup", "verdict": it.get("verdict", "SEND"),
                                 "note": it.get("note", ""), "src": str(p.relative_to(ROOT)),
                                 "_mtime": p.stat().st_mtime}

    ready, rewrite, held_claims = [], [], []
    collect.held_claims = held_claims
    for cid, it in cands.items():
        c = contact(cid)
        if c is None:
            skip(cid, "no contact file")
            continue
        if c.get("first_touch"):
            skip(cid, "already sent")
            continue
        if c.get("email_bounced") or c.get("email_dead"):
            skip(cid, "dead address")
            continue
        if str(c.get("status", "")).startswith("cut"):
            skip(cid, "cut")
            continue
        if c.get("blocked_by"):
            skip(cid, "blocked_by (one door per firm)")
            continue
        if c.get("hold_claim"):
            skip(cid, "hold_claim (Kenneth must confirm a claim)")
            held_claims.append({"id": cid, "claim": c["hold_claim"]})
            continue
        it["small"] = any(h in (it["campaign"] + it["src"]) for h in SMALL_HINTS) or \
            c.get("size_tier") in ("A", "B") or c.get("campaign", "").startswith("small-firm")
        lvl = (it["level"] or c.get("tier", "")).lower()
        it["level"] = lvl
        it["verdict"] = "MD GATE - your call" if (lvl == "md" and not it["small"]) else "SEND"
        claim = unconfirmed_claim(it["body"])
        if claim:
            skip(cid, "unconfirmed claim about Kenneth")
            held_claims.append({"id": cid, "claim": claim})
            continue
        bad = lint(it["body"])
        if bad:
            it["verdict"] = bad
            skip(cid, bad)
            rewrite.append(it)
            continue
        ready.append(it)

    fu_ready, fu_missing = [], []
    for cid in due:
        c = contact(cid) or {}
        if c.get("email_bounced") or c.get("email_dead") or due[cid].get("address_tier") == "pattern":
            continue
        (fu_ready if cid in fus else fu_missing).append(cid)
    collect.rewrite = rewrite
    return ready, [fus[i] for i in fu_ready], fu_missing, skipped


CLAIMS = re.compile(r"\b(two years out|\d+-name|covered \d+ names|sector book|\d+ names on)\b", re.I)
CLAIMS_OK = ROOT / "os" / "career" / "outreach" / "confirmed-claims.json"


def unconfirmed_claim(body):
    """Claims about Kenneth beyond school/year/major need his confirmation (packet-rounding defect,
    six sweeps running). Confirmed phrases live in os/career/outreach/confirmed-claims.json."""
    try:
        ok = [s.lower() for s in json.loads(CLAIMS_OK.read_text(encoding="utf-8"))]
    except Exception:
        ok = []
    for s in re.split(r"(?<=[.?!])\s+", body):
        if CLAIMS.search(s) and not any(o in s.lower() for o in ok):
            return s.strip()
    return None


def lint(body):
    """Standing rules on the ask (Kenneth 10-15, 10-20): every first touch ends in a
    call ask that names Monday, Wednesday or Friday and offers to work around them."""
    b = body.lower()
    if not re.search(r"\b(call|chat|speak|talk|minutes?|coffee)\b", b):
        return "REWRITE: no call ask"
    if re.search(r"\b(tuesday|thursday|saturday|sunday)\b", b):
        return "REWRITE: names a non-M/W/F day"
    if re.search(r"\b\d{1,2}/\d{1,2}\b", b):
        return "REWRITE: hard-coded date in ask"
    if not re.search(r"\bmonday\b.*\bwednesday\b.*\bfriday\b|\bmon(day)?\s*/\s*wed", b, re.S):
        return "REWRITE: ask doesn't name Mon/Wed/Fri"
    return None


def batch_gate(ready, skipped, exempt=frozenset()):
    """The outreach scorer's own verdict on every first touch (ANVIL handoff 10-26, item 2:
    "SEND.html labels them SEND, a verdict from an earlier batch"). Scored as ONE batch, so
    boilerplate share is what these recipients would see if they compared notes. A REWRITE
    leaves the page and goes to rewrite-queue.json with the scorer's fixes. Fail-open on the
    tool (a scorer bug must not blank the page), fail-closed on the message."""
    first = [r for r in ready if r["kind"] == "first" and r["id"] not in exempt]
    if not first:
        return ready
    try:
        sys.path.insert(0, str(ROOT / "os" / "career" / "outreach"))
        import gate  # noqa: E402
        rows = gate.score_queue([{"id": r["id"], "subject": r["subject"], "body": r["body"],
                                  "tier": r["level"] or "unknown"} for r in first])
    except Exception as e:  # noqa: BLE001
        print(f"WARN outreach gate unavailable, verdicts are send_day's own: {e!r}", file=sys.stderr)
        return ready
    keep = []
    for r in ready:
        row = rows.get(r["id"]) if (r["kind"] == "first" and r["id"] not in exempt) else None
        if row and row["verdict"] != "SEND":
            fixes = [f.split(":")[0] for f in row.get("fixes", []) if not f.startswith("CLICHE")]
            r["verdict"] = "REWRITE (gate): " + (", ".join(dict.fromkeys(fixes)) or row["verdict"])
            skipped.setdefault("gate REWRITE", []).append(r["id"])
            collect.rewrite.append(r)
            continue
        keep.append(r)
    return keep


def rank(it):
    if it["kind"] == "followup":
        return (0, it["id"])
    gate = it["verdict"] != "SEND"
    junior = it["level"] in ("analyst", "associate", "vp", "recruiter")
    return (3 if gate else (1 if it["small"] else (2 if junior else 2.5)), it["id"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--cap", type=int, default=20)
    ap.add_argument("--gate", action="store_true")
    ap.add_argument("--floor", type=int, default=40, help="ready first touches needed behind today (2 send days)")
    a = ap.parse_args()

    ready, fus, fu_missing, skipped = collect()
    # One owner per contact (OUTCRY 2026-10-27; ultron P1-2.3 for the manual paths): a first
    # touch that sits in a Gmail pack (*-gmail-eclub-format/drafts.json, its own SEND-GMAIL.html)
    # is sent from THAT page. It still counts as ready supply (the pack copy is the one that was
    # gated), but it gets no SHU card here, so one person can't get two different emails.
    gmail_owned = sorted({str(it.get("id")) for p in OUTBOX.glob("*-gmail-eclub-format/drafts.json")
                          for it in items_from_json(p) if it.get("id")})
    ready = batch_gate(ready, skipped, exempt=set(gmail_owned))
    sendable = [r for r in ready if r["verdict"] == "SEND"]
    supply = {
        "date": a.date, "ready_first_touches": len(sendable), "md_gate_held": len(ready) - len(sendable),
        "small_firm_ready": sum(1 for r in sendable if r["small"]),
        "followups_due_drafted": len(fus), "followups_due_undrafted": fu_missing,
        "skipped": {k: len(v) for k, v in skipped.items()}, "floor": a.floor,
        "held_claims": getattr(collect, "held_claims", []),
    }
    supply["gmail_pack_owned"] = gmail_owned
    short = []
    if len(sendable) < a.floor:
        short.append(f"ready first touches {len(sendable)} < floor {a.floor}")
    if fu_missing:
        short.append(f"{len(fu_missing)} due follow-ups have no draft: {', '.join(fu_missing)}")
    supply["short"] = short

    if a.gate:  # write-free: an hourly gate must not churn git-tracked files (ANVIL, 2026-10-22)
        print(("SHORT: " + "; ".join(short)) if short else
              f"GREEN: {len(sendable)} ready first touches (floor {a.floor}), {len(fus)} follow-ups drafted")
        sys.exit(1 if short else 0)

    outdir = OUTBOX / "send-day"
    outdir.mkdir(exist_ok=True)
    (outdir / "supply.json").write_text(json.dumps(supply, indent=1), encoding="utf-8")
    rw = [{"id": r["id"], "to": r["to"], "level": r["level"], "small": r["small"], "why": r["verdict"],
           "subject": r["subject"], "body": r["body"], "src": r["src"]} for r in getattr(collect, "rewrite", [])]
    (outdir / "rewrite-queue.json").write_text(json.dumps(rw, indent=1, ensure_ascii=False), encoding="utf-8")

    owned = set(gmail_owned)
    today = sorted(fus + [r for r in ready if r["id"] not in owned], key=rank)[: a.cap]
    for it in today:
        it["batch"] = ("follow-up" if it["kind"] == "followup" else
                       ("small-firm" if it.get("small") else "S&T")) + f" | {it['level'] or '?'}"
        it.setdefault("note", "")
        it["note"] = (it["note"] + " " if it["note"] else "") + f"src: {it['src']}"
    clean = [{k: v for k, v in it.items() if not k.startswith("_")} for it in today]
    jp = outdir / f"{a.date}.json"
    jp.write_text(json.dumps(clean, indent=1, ensure_ascii=False), encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "os/career/outreach/sendpage.py"),
                    "--out", str(outdir / "SEND.html"), "--key", f"shu-sendday-{a.date}",
                    "--title", f"Send day {a.date}: {len(clean)} emails", str(jp)], cwd=str(ROOT))
    print(json.dumps(supply, indent=1))
    n_own = sum(1 for r in ready if r["id"] in owned)
    if n_own:
        print(f"\n{n_own} ready first touches live in Gmail packs and are left off this page: "
              "send them from <pack>/SEND-GMAIL.html")
    print(f"\nToday ({a.date}): {len(clean)} cards -> {outdir / 'SEND.html'}")
    for i, it in enumerate(clean, 1):
        print(f"{i:2}. {it['id']:28} {it['batch']:22} {it['verdict']}")
    print("\nAfter sending: py -3 bin/network/mark_sent.py <first-touch ids> --mailbox outlook")
    print("               py -3 bin/network/mark_sent.py <follow-up ids> --mailbox outlook --reengage"
          " && py -3 os/career/outreach/followups.py --sent <follow-up ids>")


if __name__ == "__main__":
    main()
