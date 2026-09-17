#!/usr/bin/env python3
"""Render send-ready EMAIL drafts out of areas/network/contacts/*.md.

The drafts have always existed. They were prose buried inside 200-line contact
files, behind sourcing rationale and evidence blocks, which is why 149 of 149
contacts carry `first_touch: ""`. This turns them into a mailbox.

Hard rules:
  * An address is used ONLY if it appears literally in the contact file. Several
    files carry an explicit "Do NOT construct a @firm.com address" warning; a
    parser that guesses would walk straight into one. NOTHING is constructed
    here -- no pattern, no format, no inference. `email_pattern:` is never read.
  * Two sources, in this order (changed 2026-09-17):
      1. the `**Channel:**` paragraph of the draft;
      2. the contact's `email:` field, when the paragraph names no address.
    `email:` became the canonical location on 2026-09-17 and by contract holds
    a personal address retrieved from a first-party page. Reading prose alone
    used to be equivalent to reading the record; it stopped being so.
  * A front desk never outranks a named human. If the paragraph's address is
    `generic` and `email:` holds a verified personal one, the personal address
    wins and the swap is printed. It only ever upgrades in that direction.
  * Provenance is passed to classify() as `retrieved=True` for a field address.
    Without it the send path re-litigates a first-party retrieval with a name
    regex, which HELD Kimberly Unger's draft over `kimu@stany.org` -- her real
    address, off her own organisation's SEC letterhead.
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
    upgraded = []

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
            # FALLBACK TO THE `email:` FIELD, added 2026-09-17.
            #
            # When this was written the only place an address lived was the
            # **Channel:** prose, so reading prose WAS reading the record. That
            # stopped being true on 2026-09-17: `email:` is now the canonical
            # field per CRM-SPEC, carries 100 verified addresses, and by
            # contract holds a personal address retrieved from a first-party
            # page. A draft that says "Channel: email" while the field beside it
            # holds the address is exactly the "fact written only as narrative"
            # gap this CRM has been bitten by before -- in reverse.
            #
            # The docstring rule still holds: the address must appear LITERALLY
            # in the contact file, and `email:` does. Nothing is constructed.
            from_field = False
            if not addrs and fm.get("email"):
                addrs = [fm["email"]]
                from_field = True
            if not addrs:
                continue

            cc = ""
            ccm = re.search(r"\bcc\b[^\n]*?(" + EMAIL_RE.pattern + ")", para, re.I)
            if ccm:
                cc = ccm.group(1)
            to = next((a for a in addrs if a != cc), addrs[0])

            # PREFER THE VERIFIED PERSONAL ADDRESS OVER A FRONT DESK.
            #
            # The **Channel:** prose often names the org inbox that was all the
            # lane had when the draft was written. If `email:` now holds a
            # verified PERSONAL address for the same contact, that is strictly
            # better and should win. Measured 2026-09-17: this was addressing
            # Melissa Rosario at `sbdc@wpunj.edu`, a shared SBDC mailbox, while
            # her own `rosariojimenezm@wpunj.edu` sat in the field beside it.
            #
            # Only ever upgrades generic -> personal. A prose address that names
            # a human is left alone, because the draft's author may have had a
            # reason for it that the frontmatter does not record.
            field_addr = (fm.get("email") or "").strip()
            if field_addr and field_addr.lower() != to.lower():
                to_generic = classify(to, name, fm.get("firm", ""))[0] == "generic"
                field_named = classify(field_addr, name, fm.get("firm", ""),
                                       retrieved=True)[0] == "named"
                if to_generic and field_named:
                    upgraded.append((name, to, field_addr))
                    to, from_field = field_addr, True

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
            # `retrieved` is true when the address is the contact's own `email:`
            # field, which means it cleared the CRM's first-party gate. Without
            # this, the send path re-litigated provenance with a name regex and
            # HELD Kimberly Unger's draft over `kimu@stany.org` -- her real
            # address, off her own organisation's SEC letterhead.
            verdict, why = classify(to, name, fm.get("firm", ""),
                                    retrieved=from_field or to == fm.get("email", ""))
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

    for nm, old_to, new_to in upgraded:
        print(f"upgraded : {nm}: {old_to} -> {new_to} (front desk -> verified personal)")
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
