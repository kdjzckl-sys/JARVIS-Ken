#!/usr/bin/env python3
"""Render send-ready EMAIL drafts out of areas/network/contacts/*.md.

The drafts have always existed. They were prose buried inside 200-line contact
files, behind sourcing rationale and evidence blocks, which is why 149 of 149
contacts carry `first_touch: ""`. This turns them into a mailbox.

Hard rules:
  * An address is used ONLY if it appears literally in the contact file. Several
    files carry an explicit "Do NOT construct a @firm.com address" warning; a
    parser that guesses would walk straight into one.
  * Reads the address out of the `**Channel:**` paragraph only -- not from
    evidence URLs, not from source lines, not from a "do not use" note.
  * LinkedIn-channel drafts are excluded by design. There is no API for a
    connection request and CLAUDE.md 6 forbids automating one.
  * Never sends. Emits JSON for the draft-creation step and a review page.

Output:
  areas/network/outbox/emails.json   -- shape consumed by cdp_batch.py
  areas/network/outbox/REVIEW.md     -- what to read before drafting
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reach_audit import classify  # noqa: E402  -- same directory

REPO = Path(__file__).resolve().parents[2]
CONTACTS = REPO / "areas" / "network" / "contacts"
OUT = REPO / "areas" / "network" / "outbox"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
SIGNATURE = "Kenneth Lionel\nSeton Hall University | Stillman School of Business\nB.S. Mathematical Finance, Class of 2029"


def frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm = {}
    for line in text[3:end].splitlines():
        if ":" in line and not line.startswith((" ", "-", "#")):
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def draft_sections(text: str):
    """Yield (heading, body) for each '## Draft ...' section."""
    parts = re.split(r"\n(?=## )", text)
    for p in parts:
        if p.lstrip().startswith("## Draft"):
            yield p.splitlines()[0].strip(), p


def channel_para(section: str) -> str:
    """The **Channel:** paragraph -- stops at the next bolded directive line."""
    m = re.search(r"\*\*Channel:\*\*", section)
    if not m:
        return ""
    rest = section[m.start():]
    out = []
    for line in rest.splitlines():
        if out and re.match(r"\s*\*\*(?!Channel)", line):
            break
        if out and not line.strip():
            break
        out.append(line)
    return "\n".join(out)


def extract_body(section: str, subj_pos: int) -> str:
    """The blockquote immediately after the Subject line."""
    lines = section[subj_pos:].splitlines()[1:]
    body, started = [], False
    for line in lines:
        s = line.strip()
        if s.startswith(">"):
            started = True
            body.append(re.sub(r"^>\s?", "", s))
        elif started and not s:
            body.append("")
        elif started:
            break
    while body and not body[-1].strip():
        body.pop()
    return "\n".join(body).strip()


def main() -> int:
    emails, skipped, flagged, held = [], [], [], []

    for path in sorted(CONTACTS.glob("*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        fm = frontmatter(text)
        name = fm.get("name") or path.stem

        if fm.get("first_touch"):
            skipped.append((path.name, "already has a first_touch"))
            continue
        if fm.get("blocked_by"):
            skipped.append((path.name, f"blocked_by: {fm['blocked_by']}"))
            continue
        if "Prerequisites to send: NONE" not in text:
            skipped.append((path.name, "prerequisites not cleared"))
            continue

        picked = None
        for heading, section in draft_sections(text):
            para = channel_para(section)
            if not para:
                continue
            low = para.lower()
            if "email" not in low.split("**not linkedin**")[0]:
                continue
            if re.match(r"\*\*Channel:\*\*\s*linkedin", para, re.I):
                continue

            addrs = EMAIL_RE.findall(para)
            if not addrs:
                continue

            cc = ""
            ccm = re.search(r"\bcc\b[^\n]*?(" + EMAIL_RE.pattern + ")", para, re.I)
            if ccm:
                cc = ccm.group(1)
            to = next((a for a in addrs if a != cc), addrs[0])

            sm = re.search(r"\*\*Subject:\*\*\s*(.+)", section)
            if not sm:
                continue
            subject = sm.group(1).strip().strip("*").strip().strip("`").strip()
            body = extract_body(section, sm.start())
            if len(body) < 60:
                continue

            # Who is actually on the other end of this address? A draft addressed
            # to the wrong human is worse than an unsent draft -- it introduces
            # Kenneth to a stranger under someone else's name, unrecoverably.
            verdict, why = classify(to, name, fm.get("firm", ""))
            if verdict == "generic":
                flagged.append((name, f"generic role mailbox `{to}` — no named human on the other end"))
            elif verdict == "mismatch":
                held.append((name, to, why, path.name))

            sender = "kenneth.lionel73@gmail.com"
            if re.search(r"seton hall address|shu\.edu|student address", para, re.I):
                sender = "SETON_HALL"
                flagged.append((name, "draft specifies Kenneth's Seton Hall address, not gmail"))

            picked = {
                "id": path.stem,
                "name": name,
                "to": to,
                "cc": cc,
                "subject": subject,
                "body": body,
                "sender": sender,
                "lane": fm.get("network", ""),
                "planned": fm.get("planned_first_touch", ""),
                "source": f"areas/network/contacts/{path.name}",
                "verdict": verdict,
            }
            break

        if picked:
            # Fail closed: a mismatched address never reaches emails.json, which
            # is what the send step consumes. It stays visible in REVIEW.md so
            # the work isn't lost -- it just can't go out until the address is fixed.
            if picked.get("verdict") == "mismatch":
                skipped.append((path.name, f"HELD — address `{picked['to']}` does not belong to {name}"))
            else:
                emails.append(picked)
        else:
            skipped.append((path.name, "no email-channel draft with a published address"))

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "emails.json").write_text(
        json.dumps({"signature": SIGNATURE, "emails": emails}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    lines = [
        "# Email outbox — review before drafting",
        "",
        f"**{len(emails)} email drafts rendered.** Nothing here has been sent or drafted yet.",
        "",
        "Every address below appears verbatim in its contact file. None were constructed.",
        "",
        "| # | Who | Lane | To | Planned | Subject |",
        "|---|---|---|---|---|---|",
    ]
    for i, e in enumerate(emails, 1):
        lines.append(
            f"| {i} | {e['name']} | {e['lane']} | `{e['to']}` | {e['planned'] or '—'} | {e['subject'][:60]} |"
        )
    if held:
        lines += [
            "",
            f"## ⛔ {len(held)} HELD — wrong human on the address",
            "",
            "These drafts are written and ready, but the address on file belongs to",
            "someone else. They are **excluded from `emails.json`** and cannot be sent",
            "until the address is corrected in the contact file.",
            "",
            "| Who | Address on file | Problem | File |",
            "|---|---|---|---|",
        ]
        lines += [f"| {n} | `{a}` | {w} | `{f}` |" for n, a, w, f in sorted(held)]
    if flagged:
        lines += ["", "## ⚠ Wrong-mailbox flags", ""]
        lines += [f"- **{n}** — {r}" for n, r in flagged]
    lines += ["", "## Bodies", ""]
    for i, e in enumerate(emails, 1):
        lines += [
            f"### {i}. {e['name']} — `{e['to']}`" + (f" (cc `{e['cc']}`)" if e["cc"] else ""),
            f"*Subject:* {e['subject']}",
            "",
            "```",
            e["body"],
            "```",
            f"Source: `{e['source']}`",
            "",
        ]
    (OUT / "REVIEW.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"rendered : {len(emails)}")
    print(f"flagged  : {len(flagged)}")
    print(f"skipped  : {len(skipped)}")
    reasons = {}
    for _, r in skipped:
        key = r.split(":")[0]
        reasons[key] = reasons.get(key, 0) + 1
    for r, n in sorted(reasons.items(), key=lambda x: -x[1]):
        print(f"   {n:4}  {r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
