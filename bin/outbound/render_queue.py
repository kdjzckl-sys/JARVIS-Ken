#!/usr/bin/env python3
"""Render Kenneth's APPROVED draft queue into per-channel paste sheets.

The consumer end of the cockpit approval loop, and the piece that was missing.

`/network` on the cockpit (:3001) appends exactly one line to
`areas/network/draft-queue.jsonl` every time Kenneth presses **Yes** on a parsed
extro/pirate draft. Until this script existed, nothing read that file: the
approve button fed a queue with no consumer, which is why `draft-queue.jsonl`
had never even been created.

This closes that loop and does nothing else.

WHAT IT NEVER DOES
------------------
  * It never transmits. There is no socket, no SMTP, no API client in this file.
  * It never writes into `contacts/*.md` or `alumni/*.md` -- those are agent-owned
    and a write there collides with a daily extro/pirate pass.
  * It never rewrites `draft-queue.jsonl`. The queue is append-only by
    construction on the UI side; this reader preserves that.
  * It never invents a recipient address, a profile URL, or a channel.

WHY THERE IS NO EMAIL SEND PATH HERE
------------------------------------
`bin/outbound/send_gate.py` + `send_gmail.py` are the sanctioned Auctus email
path, and they are deliberately NOT wired in. Measured on the live corpus
2026-08-24: 0 of 122 extro contacts and 0 alumni rows carry an email address.
pirate's own gate says "Never guess an email." The gate would deny every one of
these on provenance anyway. An email-channel draft therefore renders to a sheet
that says the address is unknown, rather than to a send.

CHANNEL ROUTING
---------------
The draft parser declares a channel per draft and `network-parse.mjs` states the
contract outright: "The queue line carries `channel`, and its consumer routes on
it." This is that consumer.

  linkedin                  -> handed to render_linkedin.py (char limits live there)
  email                     -> manual sheet; address unknown, stated as such
  x / dm / text / phone /
  in-person                 -> manual sheet for that channel
  unspecified               -> REFUSED, listed separately. The parser refuses to
                               guess a channel because a guess is a wrong-channel
                               send; this refuses for the same reason.

Usage:
  python bin/outbound/render_queue.py              # render everything not yet rendered
  python bin/outbound/render_queue.py --dry-run    # show what would render, write nothing
  python bin/outbound/render_queue.py --all        # ignore receipts, re-render the whole queue
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

REPO = Path(__file__).resolve().parents[2]
QUEUE = REPO / "areas" / "network" / "draft-queue.jsonl"
RECEIPTS = REPO / "areas" / "network" / "draft-queue.rendered.jsonl"
PASTE_DIR = REPO / "areas" / "network" / "paste"
CONTACTS_DIR = REPO / "areas" / "network" / "contacts"
PIPELINE = REPO / "areas" / "network" / "alumni" / "pipeline.md"
RENDER_LINKEDIN = REPO / "bin" / "outbound" / "render_linkedin.py"

LINKEDIN_RE = re.compile(r"https://(?:[a-z]{2,3}\.)?linkedin\.com/in/[A-Za-z0-9_%-]+")

# Channels the parser can declare. Anything else is treated as unspecified.
KNOWN = {"linkedin", "email", "x", "dm", "text", "phone", "in-person"}


# -- identity resolution --------------------------------------------------

def slugify_name(name: str) -> str:
    """Mirror of slugifyName() in jarvis-ui/apps/web/lib/network.ts.

    Must stay in lockstep: the fund lane's queue slug is `fund-<slugifyName>`,
    so a drift here silently fails to resolve every pirate draft.
    """
    s = str(name).lower()
    s = re.sub(r"['’]\d{2}\b", " ", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = re.sub(r"^-+|-+$", "", s)
    return s[:70]


def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8-sig")
    except Exception:
        return ""


def resolve_contact(slug: str) -> dict:
    """extro lane: `areas/network/contacts/<slug>.md`."""
    path = CONTACTS_DIR / f"{slug}.md"
    text = read_text(path)
    if not text:
        return {"name": slug, "profile_url": "", "source": "", "found": False, "text": ""}
    m = re.search(r"^name:\s*(.+)$", text, re.M)
    name = m.group(1).strip().strip('"') if m else slug
    prof = LINKEDIN_RE.search(text)
    return {
        "name": name,
        "profile_url": prof.group(0) if prof else "",
        "source": f"areas/network/contacts/{slug}.md",
        "found": True,
        "text": text,
    }


def resolve_fund(slug: str) -> dict:
    """pirate lane: rows live in `alumni/pipeline.md`, not per-file.

    The queue slug is `fund-<slugifyName(row.name)>`, so resolution is a reverse
    lookup over the pipeline table's first cell.
    """
    base = slug[len("fund-"):]
    text = read_text(PIPELINE)
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or not cells[0]:
            continue
        if slugify_name(cells[0]) == base:
            prof = LINKEDIN_RE.search(line)
            return {
                "name": cells[0],
                "profile_url": prof.group(0) if prof else "",
                "source": "areas/network/alumni/pipeline.md",
                "found": True,
                "text": line,
            }
    return {
        "name": base.replace("-", " ").title(),
        "profile_url": "",
        "source": "areas/network/alumni/pipeline.md",
        "found": False,
        "text": "",
    }


def resolve(slug: str) -> dict:
    return resolve_fund(slug) if slug.startswith("fund-") else resolve_contact(slug)


def linkedin_kind(entry: dict, ident: dict) -> tuple[str, bool]:
    """connect vs dm, read from the source file's own Channel declaration.

    Returns (kind, inferred). When the file does not say, this defaults to
    `connect` -- the STRICTER 300-char limit -- so an over-long body surfaces as
    a warning in the rendered sheet instead of being silently truncated by
    LinkedIn at paste time. Failing loud is the whole point of the default.
    """
    text = ident.get("text") or ""
    for line in text.splitlines():
        if not re.match(r"^\s*\**channel\b", line, re.I):
            continue
        low = line.lower()
        if "connection" in low or "connect" in low:
            return "connect", False
        if "dm" in low or "direct message" in low or "message" in low:
            return "dm", False
    return "connect", True


# -- queue + receipts -----------------------------------------------------

def line_key(raw: str) -> str:
    return hashlib.sha256(raw.strip().encode("utf-8")).hexdigest()[:16]


def load_queue() -> tuple[list[dict], int]:
    """Read the append-only queue. Returns (entries, malformed_count)."""
    text = read_text(QUEUE)
    entries: list[dict] = []
    malformed = 0
    for raw in text.splitlines():
        if not raw.strip():
            continue
        try:
            obj = json.loads(raw)
        except Exception:
            malformed += 1
            continue
        if not isinstance(obj, dict):
            malformed += 1
            continue
        obj["_key"] = line_key(raw)
        entries.append(obj)
    return entries, malformed


def load_receipts() -> set[str]:
    keys: set[str] = set()
    for raw in read_text(RECEIPTS).splitlines():
        if not raw.strip():
            continue
        try:
            keys.add(str(json.loads(raw).get("key", "")))
        except Exception:
            continue
    keys.discard("")
    return keys


def append_receipts(records: list[dict]) -> None:
    """Append-only, mirroring the UI's own write discipline on the queue."""
    RECEIPTS.parent.mkdir(parents=True, exist_ok=True)
    existing = read_text(RECEIPTS)
    prefix = "\n" if existing and not existing.endswith("\n") else ""
    with RECEIPTS.open("a", encoding="utf-8") as fh:
        fh.write(prefix + "".join(json.dumps(r) + "\n" for r in records))


# -- rendering ------------------------------------------------------------

def render_manual(channel: str, items: list[dict], stamp: str) -> str:
    """Paste sheet for every channel that is not LinkedIn."""
    head = [
        f"# {channel} paste queue -- {stamp}",
        "",
        f"**{len(items)} approved draft(s).** Nothing here has been sent, and nothing",
        "in this repo can send it. You approved these in the cockpit; this is the",
        "same text, ordered, with the lookup already done.",
        "",
    ]
    if channel == "email":
        head += [
            "> **No address is on file for any of these.** Measured 2026-08-24: 0 of 122",
            "> contacts and 0 alumni rows carry an email address, and the agents are",
            "> forbidden from guessing one. Look the address up, or send this over the",
            "> channel the contact actually has.",
            "",
        ]
    head += ["---", ""]

    parts: list[str] = []
    for i, it in enumerate(items):
        ident = it["_ident"]
        parts += [
            f"### {i + 1}. {ident['name']}  |  `{channel}`  |  {len(str(it.get('body', '')))} chars",
            "",
            "- [ ] sent",
        ]
        if ident.get("profile_url"):
            parts.append(f"- profile: {ident['profile_url']}")
        if not ident.get("found"):
            parts.append(f"- **WARN:** no source file resolved for slug `{it.get('slug', '')}`")
        if it.get("subject"):
            parts.append(f"- subject: {it['subject']}")
        parts += [
            f"- approved: {it.get('ts', '')}",
            f"- file: `{ident.get('source', '')}`",
            "",
            "```",
            str(it.get("body", "")).strip(),
            "```",
            "",
        ]
    return "\n".join(head + parts)


def render_refused(items: list[dict], stamp: str) -> str:
    parts = [
        f"# REFUSED -- no channel declared -- {stamp}",
        "",
        f"**{len(items)} approved draft(s) could not be routed.** The draft parser",
        "refuses to guess a channel because a guessed channel is a wrong-channel",
        "send, and this refuses for the same reason rather than defaulting them",
        "into LinkedIn.",
        "",
        "Fix: add a `**Channel:**` line to the draft in its source file, then",
        "re-approve. Until then these are parked here, not lost.",
        "",
        "---",
        "",
    ]
    for i, it in enumerate(items):
        ident = it["_ident"]
        parts += [
            f"### {i + 1}. {ident['name']}  |  slug `{it.get('slug', '')}`",
            f"- file: `{ident.get('source', '')}`",
            f"- approved: {it.get('ts', '')}",
            "",
            "```",
            str(it.get("body", "")).strip(),
            "```",
            "",
        ]
    return "\n".join(parts)


def render_linkedin_via_sibling(items: list[dict], stamp: str, out: Path) -> tuple[bool, str]:
    """Build an outbox and hand it to render_linkedin.py.

    Deliberately shells out instead of reimplementing: the character limits and
    the truncation warnings are that script's job, and two copies of a limit is
    how one of them goes stale.
    """
    if not RENDER_LINKEDIN.exists():
        return False, f"render_linkedin.py not found at {RENDER_LINKEDIN}"

    messages = []
    for it in items:
        ident = it["_ident"]
        kind, inferred = linkedin_kind(it, ident)
        messages.append({
            "channel": "linkedin",
            "linkedin_kind": kind,
            "lead_slug": it.get("slug", ""),
            "name": ident["name"] + ("  [kind inferred: no Channel line in source]" if inferred else ""),
            "profile_url": ident.get("profile_url", ""),
            "subject": it.get("subject", ""),
            "body": str(it.get("body", "")).strip(),
        })

    PASTE_DIR.mkdir(parents=True, exist_ok=True)
    outbox = PASTE_DIR / f".{stamp}-linkedin.outbox.json"
    outbox.write_text(
        json.dumps({"batch_id": f"network-approved-{stamp}", "messages": messages}, indent=2),
        encoding="utf-8",
    )
    proc = subprocess.run(
        [sys.executable, str(RENDER_LINKEDIN), "--outbox", str(outbox), "--out", str(out)],
        capture_output=True, text=True,
    )
    try:
        outbox.unlink()
    except Exception:
        pass
    if proc.returncode != 0:
        return False, (proc.stderr or proc.stdout).strip()
    return True, (proc.stdout or "").strip()


# -- main -----------------------------------------------------------------

def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(
        description="Render approved network drafts into per-channel paste sheets. Never sends.")
    ap.add_argument("--dry-run", action="store_true", help="report only; write nothing")
    ap.add_argument("--all", action="store_true", help="ignore receipts; re-render the whole queue")
    args = ap.parse_args(argv)

    if not QUEUE.exists():
        print(f"no queue yet: {QUEUE}")
        print("nothing has been approved. Open http://127.0.0.1:3001/network and press Yes.")
        return 0

    entries, malformed = load_queue()
    if malformed:
        print(f"WARN: {malformed} unparseable line(s) in the queue -- skipped, not deleted.")

    done: set[str] = set() if args.all else load_receipts()
    pending = [e for e in entries if e["_key"] not in done]

    print(f"queue    : {len(entries)} approved line(s)")
    print(f"rendered : {len(entries) - len(pending)} already")
    print(f"pending  : {len(pending)}")
    if not pending:
        print("nothing to do.")
        return 0

    # Resolve identity once per entry, then bucket by channel.
    buckets: dict[str, list[dict]] = {}
    no_profile = 0
    for e in pending:
        e["_ident"] = resolve(str(e.get("slug", "")))
        ch = str(e.get("channel", "")).strip().lower()
        if ch not in KNOWN:
            ch = "unspecified"
        if ch == "linkedin" and not e["_ident"].get("profile_url"):
            no_profile += 1
        buckets.setdefault(ch, []).append(e)

    stamp = dt.date.today().isoformat()
    for ch in sorted(buckets):
        print(f"  {ch:<12} {len(buckets[ch])}")
    if no_profile:
        print(f"NOTE: {no_profile} LinkedIn draft(s) have no profile URL in their source "
              f"file -- the sheet says so; you search the name by hand.")

    if args.dry_run:
        print("\ndry run -- nothing written.")
        return 0

    PASTE_DIR.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    receipts: list[dict] = []

    for ch, items in sorted(buckets.items()):
        out = PASTE_DIR / f"{stamp}-{ch}.md"
        if ch == "linkedin":
            ok, msg = render_linkedin_via_sibling(items, stamp, out)
            if not ok:
                print(f"FAILED to render linkedin sheet: {msg}")
                print("no receipts written for that bucket -- re-run after fixing.")
                continue
        elif ch == "unspecified":
            out.write_text(render_refused(items, stamp), encoding="utf-8")
        else:
            out.write_text(render_manual(ch, items, stamp), encoding="utf-8")
        written.append(out)
        for it in items:
            receipts.append({
                "key": it["_key"],
                "slug": it.get("slug", ""),
                "channel": ch,
                "rendered_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
                "sheet": str(out.relative_to(REPO)).replace("\\", "/"),
            })

    if receipts:
        append_receipts(receipts)

    print()
    for p in written:
        print(f"sheet    : {p.relative_to(REPO)}")
    print(f"receipts : {len(receipts)} recorded in {RECEIPTS.relative_to(REPO)}")
    print("nothing transmitted -- this script has no send path by design.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
