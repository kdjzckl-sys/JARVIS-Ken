#!/usr/bin/env python3
"""The S&T outreach line. One command per stage, and `status` names the next one.

The problem this solves is not drafting. It is that the lane has produced 49
passes, 131 contacts and ZERO sends, because the work fell between tools: extro
wrote prose into contact files, nothing turned prose into a mailbox, nothing
turned a mailbox into a Gmail draft, and nothing wrote back when Kenneth sent
one. Every handoff was a person remembering to run something.

So: six stages, each with exactly one command, each deriving its state from
disk rather than from a stored flag. Run `status` and it tells you the single
next command. That is the whole design.

    sourced  --resolve-->  addressed  --draft-->  drafted
             --queue-->    queued     --gmail-->  in-gmail
                                      --outlook-> in-outlook (SHU, S&T only)
             (Kenneth sends by hand)  --sync-->   sent / replied / bounced
             --learn-->  scored

INTERPRETER: openpyxl lives only under the py launcher on this box.

    py -3 bin/network/st_line.py status

WHAT THIS NEVER DOES:
  * Never sends. Not one stage puts a message on the wire. `gmail` and
    `outlook` create DRAFTS in Kenneth's mailbox and stop.
  * Never fails over on a sending limit. A Gmail limit/abuse banner HALTS both
    mailboxes (os/career/outreach/mailroute.py, rule 4). Failover to SHU Outlook
    is for transport faults only, takes verified addresses only, and each
    mailbox is capped at 20 drafts a day.
  * Never writes a constructed address into `email:`. Patterns are a separate,
    labelled tier and they are hypotheses (see email_patterns.py).
  * Never automates LinkedIn. CLAUDE.md 6, account risk, not negotiable.
  * Never invents a talking point, a title, or a mutual connection.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
CONTACTS = REPO / "areas" / "network" / "contacts"
OUTBOX = REPO / "areas" / "network" / "outbox"
LEARNING = REPO / "areas" / "network" / "learning"
TODAY = dt.date.today().isoformat()
BOM = "\ufeff"

sys.path.insert(0, str(HERE))
import email_patterns  # noqa: E402
from sheet_sync import (  # noqa: E402
    DEFAULT_SHEET,
    crm_contacts,
    email_status,
    read_contact,
    stage_of,
    unrankable,
)

# The CDP drafter lives outside the repo with the browser-use profiles.
CDP_DIR = Path(r"C:\Users\lionelke\browser-use-agent")
CDP_SCRIPT = CDP_DIR / "cdp_draft_batch.py"
CDP_PYTHON = CDP_DIR / ".venv" / "Scripts" / "python.exe"
GMAIL_PROFILE = "kenneth-lionel73"
MAILBOX_GMAIL_DRY = "(dry run) kenneth.lionel73@gmail.com"

STAGES = ["sourced", "drafted", "queued", "in-gmail", "sent", "replied"]


# ------------------------------------------------------------------ helpers


def set_field(path: Path, key: str, value: str, only_if_empty: bool = True) -> bool:
    """Set one frontmatter field in place. Returns True if the file changed.

    Preserves BOM state — downstream PowerShell tooling is picky, and a stripped
    BOM has silently broken .ps1 parsing on this box before.
    """
    raw = path.read_text(encoding="utf-8-sig", errors="replace")
    had_bom = path.read_bytes().startswith(b"\xef\xbb\xbf")
    end = raw.find("\n---", 3)
    if not raw.startswith("---") or end == -1:
        return False
    head, tail = raw[:end], raw[end:]
    pat = re.compile(r"(?m)^" + re.escape(key) + r":[ \t]*(.*)$")
    m = pat.search(head)
    safe = '"' + value.replace('"', "'") + '"' if value else '""'
    if m:
        current = m.group(1).strip().strip('"')
        if current and only_if_empty:
            return False
        head = head[: m.start()] + f"{key}: {safe}" + head[m.end():]
    else:
        head = head.rstrip("\n") + f"\n{key}: {safe}"
    path.write_text((BOM if had_bom else "") + (head + tail).lstrip(BOM),
                    encoding="utf-8", newline="\n")
    return True


def has_draft_section(path: Path) -> bool:
    """A real `## Draft` with something under it — not the placeholder stub."""
    txt = path.read_text(encoding="utf-8-sig", errors="replace")
    m = re.search(r"(?m)^##\s+Draft\b", txt)
    if not m:
        return False
    body = txt[m.end():]
    body = re.split(r"(?m)^##\s", body)[0].strip()
    return len(body) > 40 and "_Not written yet._" not in body


def lane_files(lane: str = "s-and-t"):
    for p in sorted(CONTACTS.glob("*.md")):
        if p.name == "README.md":
            continue
        fm, _, _ = read_contact(p)
        if fm.get("network") == lane:
            yield p, fm


# ------------------------------------------------------------------- stages


def stage_resolve(dry: bool) -> dict:
    """Give every contact an address tier: verified, pattern, or honestly none.

    Only ever WRITES `email_pattern:`. A verified `email:` is Kenneth's or a
    first-party page's to supply; this stage cannot promote anything into it.
    """
    wrote, blocked, unknown_firm, already = [], [], [], 0
    for path, fm in lane_files():
        if fm.get("email") or fm.get("email_pattern"):
            already += 1
            continue
        name, firm = fm.get("name", ""), fm.get("firm", "")
        key, addrs, spec = email_patterns.candidates(name, firm)
        if not key:
            unknown_firm.append((path.stem, firm))
            continue
        if not addrs:
            blocked.append((path.stem, spec.get("blocked", "unparseable name")))
            continue
        basis = (
            f"{key} published format ({spec['confidence']} confidence), "
            f"constructed {TODAY} by bin/network/email_patterns.py. "
            f"HYPOTHESIS — never observed."
        )
        if not dry:
            set_field(path, "email_pattern", addrs[0])
            set_field(path, "email_pattern_basis", basis)
        wrote.append((path.stem, addrs[0], spec["confidence"]))
    return {"wrote": wrote, "blocked": blocked,
            "unknown_firm": unknown_firm, "already": already}


def stage_draft_report() -> dict:
    """Who is addressable and still has no draft. Writing the draft is judgment
    work — an agent or Kenneth does that. This stage only says who is waiting,
    and refuses to pretend a template is a personal message."""
    waiting, ready, no_channel = [], [], []
    for path, fm in lane_files():
        addr, status = email_status(fm)
        drafted = has_draft_section(path) and fm.get("headline")
        if status == "none" and not fm.get("linkedin"):
            no_channel.append(path.stem)
        elif drafted:
            ready.append((path.stem, fm.get("tier", ""), status))
        else:
            waiting.append((path.stem, fm.get("tier", ""), status, addr))
    return {"waiting": waiting, "ready": ready, "no_channel": no_channel}


def stage_queue(dry: bool, include_pattern: bool = False) -> dict:
    """Drafted + addressed contacts -> outbox/emails.json for the Gmail step.

    Refuses a contact whose headline is not unique across the queue: a repeated
    subject line is the single clearest tell of a mass mail, and Kenneth's
    stated requirement is a unique headline per person.
    """
    OUTBOX.mkdir(parents=True, exist_ok=True)
    items, skipped, held = [], [], []
    seen_subjects = {}
    for path, fm in lane_files():
        addr, status = email_status(fm)
        if status == "none" or not has_draft_section(path) or not fm.get("headline"):
            continue
        # Already emailed: the next message is a follow-up in that thread, never
        # a second first touch. Queueing these is how aadi-thayyar and
        # micheal-brown were set to be cold-emailed twice (found 2026-09-30).
        if fm.get("first_touch"):
            skipped.append((path.stem, f"already sent {fm['first_touch']} -- follow up in-thread"))
            continue
        if fm.get("email_bounced"):
            skipped.append((path.stem, f"address bounced: {fm['email_bounced']}"))
            continue
        # A constructed address is a hypothesis. Sent history: 20% of finance and
        # 41% of Auctus cold mail bounced, and jpmorgan's published format failed
        # outright. Guessed addresses wait until confirmed or --include-pattern.
        if status == "pattern" and not include_pattern:
            held.append(path.stem)
            continue
        subject = fm["headline"].strip()
        norm = re.sub(r"\W+", " ", subject.lower()).strip()
        if norm in seen_subjects:
            skipped.append((path.stem, f"headline duplicates {seen_subjects[norm]}"))
            continue
        seen_subjects[norm] = path.stem
        txt = path.read_text(encoding="utf-8-sig", errors="replace")
        # A file can hold several drafts (a LinkedIn note, a retired variant, a
        # rewrite) and file order is not reliable. Ignore LinkedIn/retired ones,
        # then ship the heading with the latest WRITTEN date -- "send <date>" is
        # a schedule, not a vintage, and would otherwise outrank today's draft.
        # Undated headings rank lowest; the later heading wins a tie.
        ms = [mm for mm in re.finditer(r"(?m)^##\s+Draft\b[^\n]*\n", txt)
              if not re.search(r"(?i)linkedin|retired|do not send", mm.group(0))]

        def _dated(mm):
            h = re.sub(r"(?i)send\s+\d{4}-\d{2}-\d{2}", "", mm.group(0))
            ds = re.findall(r"\d{4}-\d{2}-\d{2}", h)
            return max(ds) if ds else ""

        m = max(reversed(ms), key=_dated) if ms else None
        section = re.split(r"(?m)^##\s", txt[m.end():])[0] if m else ""
        # The fenced block IS the email — everything outside it is metadata for
        # Kenneth (channel, word count, VERIFY notes) that must never ship. Fall
        # back to stripping prefixes only for older hand-written drafts that
        # predate the fence convention.
        fence = re.search(r"```[a-z]*\n(.*?)```", section, re.S)
        if fence:
            body = fence.group(1).strip()
        else:
            body = re.sub(r"(?m)^>.*$", "", section).strip()
            body = re.sub(r"(?m)^\*\*[A-Za-z ]+:\*\*.*$", "", body).strip()
        if len(body) < 60:
            skipped.append((path.stem, "draft body too short after stripping notes"))
            continue
        items.append({
            "id": path.stem,
            "name": fm.get("name", path.stem),
            "to": addr,
            "subject": subject,
            "body": body,
            "tier": fm.get("tier", ""),
            "email_status": status,
            "planned": fm.get("planned_first_touch") or fm.get("next_touch") or "",
        })
    payload = {
        "generated": dt.datetime.now().isoformat(timespec="seconds"),
        "lane": "s-and-t",
        "signature": (
            "Kenneth Lionel\n"
            "Seton Hall University | Stillman School of Business\n"
            "B.S. Mathematical Finance, Class of 2029"
        ),
        "emails": items,
    }
    if not dry:
        (OUTBOX / "st-emails.json").write_text(
            json.dumps(payload, indent=1, ensure_ascii=False), encoding="utf-8")
        for it in items:
            set_field(CONTACTS / f"{it['id']}.md", "queued_at", TODAY)
    return {"queued": items, "skipped": skipped, "held": held}


LAB = REPO / "os" / "career" / "outreach"


def gate_queue(src, dry=False):
    """Hand the queue to the outreach gate. Thin on purpose.

    The scoring, the split and the blocked-file write all live in
    `os/career/outreach/gate.py`, because this module only runs under the `py`
    launcher (openpyxl) and anything inside it is unreachable from that layer's
    test suite -- the code deciding what reaches Kenneth's mailbox had no tests
    at all while it lived here. It was also the fifth copy of the same scoring
    setup, which is how a gate starts disagreeing with the scorer it applies.

    Fail-open on the tool: if the lab cannot be imported the batch proceeds with
    a warning. A scoring bug must not be able to stop a send Kenneth has decided
    to make.
    """
    try:
        sys.path.insert(0, str(LAB))
        import gate  # noqa: PLC0415
    except Exception as exc:  # noqa: BLE001
        print(f"  [gate] outreach lab unavailable ({exc}) -- proceeding UNGATED")
        return None
    return gate.run(src, dry=dry)


sys.path.insert(0, str(LAB))
import mailroute as mbx  # noqa: E402
import mailbox_cdp  # noqa: E402

FAILOVER_LOG = OUTBOX / "mailbox-failover.jsonl"


def _log_failover(rows: list[dict]) -> None:
    if not rows:
        return
    OUTBOX.mkdir(parents=True, exist_ok=True)
    with FAILOVER_LOG.open("a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def _gated(src: Path, dry: bool, gate: bool) -> bool:
    """The ONE gate both mailboxes pass through. False = nothing may be drafted."""
    if gate:
        res = gate_queue(src, dry)
        if res is not None and not res["kept"]:
            print("Nothing cleared the outreach gate. No draft created.")
            return False
    else:
        print("  [gate] BYPASSED by --no-gate. Every queued message will be drafted.")
    return True


def stage_outlook(dry: bool, limit: int, gate: bool = True, only: list[str] | None = None,
                  reasons: dict[str, str] | None = None, gated: bool = False) -> int:
    """Draft the gated queue into SHU Outlook. S&T only, verified addresses only."""
    src = OUTBOX / "st-emails.json"
    if not src.exists():
        print("No st-emails.json. Run `queue` first.")
        return 1
    if not gated and not _gated(src, dry, gate):
        return 1
    try:
        rep = mailbox_cdp.draft_outlook(src, limit, dry, only=only)
    except mbx.LaneRefused as exc:
        print(f"  [outlook] REFUSED: {exc}")
        return 2
    if reasons is not None and not dry:
        _log_failover([mbx.failover_row(cid, reasons.get(cid, "manual --mailbox outlook"))
                       for cid in rep["todo"]] +
                      [{**mbx.failover_row(cid, reasons.get(cid, "manual --mailbox outlook"), to="none"),
                        "refused": "pattern address -- outlook takes verified only"}
                       for cid in rep["unverified"]])
    print(f"OUTLOOK ({mbx.MAILBOXES['outlook']['address']})  cap room today: {rep['cap_room']}"
          + ("  (dry run)" if dry else ""))
    print(f"  to draft     : {len(rep['todo'])}  {', '.join(rep['todo'][:12])}")
    if rep["unverified"]:
        print(f"  HELD (guessed address, never via SHU): {len(rep['unverified'])}")
    if rep["in_gmail"]:
        print(f"  skipped, already drafted in Gmail: {len(rep['in_gmail'])}")
    if rep.get("error") == "cdp-unreachable":
        print("\n  SHU Chrome is not up on :9223. Start it (sign-in is yours):\n  "
              + mailbox_cdp.chrome_line("outlook"))
        return 2
    if dry:
        return 0
    for r in rep["failed"]:
        print(f"  FAILED {r['id']}: {r.get('save') or r.get('error') or r.get('reason')}")
    n = sum(set_field(CONTACTS / f"{r['id']}.md", "outlook_draft_at", TODAY)
            for r in rep["landed"] if (CONTACTS / f"{r['id']}.md").exists())
    print(f"  landed {len(rep['landed'])}; stamped outlook_draft_at on {n} contact file(s)."
          + ("" if rep.get("reconciled") else "  (Drafts folder NOT reconciled -- check it by eye)"))
    return 0 if rep["landed"] or not rep["todo"] else 1


def stage_gmail(dry: bool, limit: int, gate: bool = True, mailbox: str = "gmail",
                failover: bool = True, cap: int | None = None) -> int:
    """Hand the queue to the CDP drafter. Creates DRAFTS only.

    `--mailbox outlook` sends the whole batch to SHU Outlook instead. Otherwise a
    read-only probe of the Gmail window decides: a sending-limit banner HALTS
    (nothing drafted anywhere), a transport fault fails over, anything else
    drafts in Gmail, and per-message hard failures afterwards fail over singly.
    """
    src = OUTBOX / "st-emails.json"
    if not src.exists():
        print("No st-emails.json. Run `queue` first.")
        return 1
    if mailbox == "outlook":
        return stage_outlook(dry, limit, gate, reasons={})
    if not CDP_SCRIPT.exists():
        print(f"CDP drafter missing: {CDP_SCRIPT}")
        return 1
    if not _gated(src, dry, gate):
        return 1
    queue = json.loads(src.read_text(encoding="utf-8-sig")).get("emails", [])
    g_rows = mailbox_cdp.read_receipt(mailbox_cdp.gmail_receipt(src))
    o_landed = mbx.landed_ids(mailbox_cdp.read_receipt(mailbox_cdp.outlook_receipt(src)))
    pending = [e["id"] for e in queue
               if e["id"] not in mbx.landed_ids(g_rows) and e["id"] not in o_landed]
    day_cap = mbx.DAILY_CAP if cap is None else cap
    if cap is not None and cap != mbx.DAILY_CAP:
        print(f"  [cap] OVERRIDE: --cap {cap} replaces the {mbx.DAILY_CAP}/day default for "
              "THIS RUN ONLY (Kenneth's explicit call). Drafts only; nothing sends.")
    limit = min(limit, mbx.cap_remaining(g_rows, TODAY, day_cap))
    print(f"  [cap] gmail drafts today {mbx.drafted_today(g_rows, TODAY)}/{day_cap}; "
          f"this run limit {limit}")
    skip = mbx.skip_rows_for_gmail(o_landed & {e["id"] for e in queue}, g_rows,
                                   dt.datetime.now().strftime("%Y-%m-%dT%H:%M:%S"))
    if skip and not dry:
        with mailbox_cdp.gmail_receipt(src).open("a", encoding="utf-8") as rf:
            for r in skip:
                rf.write(json.dumps(r) + "\n")
    if skip:
        print(f"  {len(skip)} already drafted in SHU Outlook; marked so the Gmail drafter skips them.")
    if limit <= 0:
        print("  Daily Gmail draft cap reached. Nothing drafted.")
        return 0
    probe = {"cdp": True, "title": MAILBOX_GMAIL_DRY, "text": ""} if dry else mailbox_cdp.probe_gmail()
    action, why = mbx.preflight(probe)
    if action == mbx.HALT:
        print(f"\n  HALT: {why}.\n  The Gmail account is flagged. Nothing is drafted in either "
              "mailbox. Fix the batch (verified addresses, distinct copy) before resuming.")
        _log_failover([{**mbx.failover_row(cid, why, to="none"), "halted": True}
                       for cid in pending[:limit]])
        return 3
    if action == mbx.FAILOVER:
        print(f"  [failover] Gmail unusable: {why}")
        if not failover:
            return 2
        return stage_outlook(dry, limit, gate, only=pending[:limit],
                             reasons={c: why for c in pending[:limit]}, gated=True)
    cmd = [str(CDP_PYTHON), str(CDP_SCRIPT), "--emails", str(src),
           "--profile", GMAIL_PROFILE, "--limit", str(limit)]
    if dry:
        print("DRY RUN — would execute:\n  " + " ".join(cmd))
        return 0
    print("Launching CDP drafter. Chrome must be running with the "
          f"{GMAIL_PROFILE} profile on port 9222 (the script will tell you if not).")
    started = dt.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    rc, out = proc.returncode, (proc.stdout or "") + (proc.stderr or "")
    print(out.rstrip())
    # Stamp from the RECEIPT, which the drafter reconciles against the Drafts
    # folder itself. Stamping from the exit code would re-import the exact bug
    # that made the first run claim 8/8 with 2 on disk.
    receipt = src.with_suffix(".receipt.jsonl")
    if receipt.exists():
        # Only GMAIL-drafted rows: skip markers for SHU drafts are not Gmail drafts.
        landed = mbx.landed_ids(mailbox_cdp.read_receipt(receipt), "gmail")
        n = sum(set_field(CONTACTS / f"{cid}.md", "gmail_draft_at", TODAY)
                for cid in landed if (CONTACTS / f"{cid}.md").exists())
        print(f"Stamped gmail_draft_at on {n} contact file(s).")
    rows = [r for r in mailbox_cdp.read_receipt(receipt)
            if str(r.get("ts", "")) >= started and r.get("mailbox", "gmail") == "gmail"]
    if mbx.run_hit_limit(rows, out):
        print("\n  HALT: the Gmail run surfaced a sending limit. Nothing fails over to SHU.")
        return 3
    ran = list(dict.fromkeys([r["id"] for r in rows if "id" in r] + pending[:limit]))
    bad = mbx.message_failures(rows, ran, rc)
    if bad and failover:
        print(f"\n  [failover] {len(bad)} hard Gmail failure(s) -> SHU Outlook")
        stage_outlook(False, len(bad), gate, only=list(bad), reasons=bad, gated=True)
    return rc


# ------------------------------------------------------------------- status


def cmd_status() -> None:
    crm = dict(crm_contacts("s-and-t"))
    counts = {s: 0 for s in STAGES}
    tiers, addrs = {}, {"verified": 0, "pattern": 0, "none": 0}
    untiered = []
    for path, fm in lane_files():
        counts[stage_of(fm)] = counts.get(stage_of(fm), 0) + 1
        t = fm.get("tier") or ""
        if t:
            tiers[t] = tiers.get(t, 0) + 1
        else:
            untiered.append((path.stem, unrankable(fm.get("role", ""))))
        addrs[email_status(fm)[1]] += 1

    total = len(crm)
    print(f"S&T LINE — {total} contacts\n")
    print("STAGE")
    for s in STAGES:
        bar = "#" * min(40, counts[s])
        print(f"  {s:<10} {counts[s]:>4}  {bar}")

    print("\nTIER (target: analyst+associate ~40%, vp ~30%, md ~25%)")
    jr = tiers.get("analyst", 0) + tiers.get("associate", 0)
    known = sum(tiers.values()) or 1
    for t in ["analyst", "associate", "vp", "md", "recruiter"]:
        n = tiers.get(t, 0)
        print(f"  {t:<12} {n:>4}  {100*n/known:>5.1f}%")
    print(f"  {'untiered':<12} {len(untiered):>4}"
          f"   ({sum(1 for _, u in untiered if u)} are seat-not-rank titles, "
          "correctly left blank)")
    print(f"\n  junior+mid share: {100*jr/known:.1f}%  "
          f"(target >=40%)  {'OK' if 100*jr/known >= 40 else 'BELOW TARGET'}")

    print("\nADDRESS")
    for k in ["verified", "pattern", "none"]:
        print(f"  {k:<10} {addrs[k]:>4}")

    print("\nNEXT COMMAND")
    if addrs["none"] > addrs["verified"] + addrs["pattern"]:
        print("  py -3 bin/network/st_line.py resolve")
    elif counts["drafted"] == 0 and counts["queued"] == 0:
        print("  py -3 bin/network/st_line.py draft      # lists who is waiting")
    elif counts["drafted"] > 0:
        print("  py -3 bin/network/st_line.py queue")
    elif counts["queued"] > 0:
        print("  py -3 bin/network/st_line.py gmail")
    else:
        print("  Kenneth sends from Gmail, then:")
        print("  python bin/network/mark_sent.py <slug> [<slug> ...]")


def cmd_learn() -> None:
    """Report what the lane has actually learned. Honest about zero."""
    LEARNING.mkdir(parents=True, exist_ok=True)
    ledger = LEARNING / "outcomes.jsonl"
    rows = []
    if ledger.exists():
        for line in ledger.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    # A bounced send never reached a reader, so it cannot be in a reply-rate
    # denominator. It is counted, and it is a deliverability number instead.
    bounced = [r for r in rows if r.get("sent_at") and r.get("bounced_at")]
    sent = [r for r in rows if r.get("sent_at") and not r.get("bounced_at")]
    replied = [r for r in rows if r.get("replied_at")]
    print(f"LEARNING LEDGER — {ledger}")
    print(f"  outcomes recorded : {len(rows)}")
    print(f"  bounced           : {len(bounced)}  (excluded from reply rates)")
    print(f"  delivered         : {len(sent)}")
    print(f"  replied           : {len(replied)}")
    if not sent:
        print("\n  Nothing has been sent, so there is NOTHING TO LEARN FROM YET.")
        print("  Every reply-rate number this layer could print would be invented.")
        print("  The learning layer is wired and will score the first real batch;")
        print("  it will not manufacture a baseline out of an empty ledger.")
        return
    by = {}
    for r in sent:
        k = r.get("tier") or "(untiered)"
        d = by.setdefault(k, {"sent": 0, "replied": 0})
        d["sent"] += 1
        if r.get("replied_at"):
            d["replied"] += 1
    print("\n  REPLY RATE BY TIER (the number that decides where to spend time)")
    for k, d in sorted(by.items()):
        rate = 100 * d["replied"] / d["sent"] if d["sent"] else 0
        print(f"    {k:<12} {d['replied']:>3}/{d['sent']:<3}  {rate:>5.1f}%")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("stage", choices=["status", "resolve", "draft", "queue",
                                      "gmail", "outlook", "sync", "learn"])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--include-pattern", action="store_true",
                    help="queue guessed (email_pattern) addresses too")
    ap.add_argument("--no-gate", action="store_true",
                    help="skip the outreach gate on `gmail` (says so loudly)")
    ap.add_argument("--mailbox", choices=["gmail", "outlook"], default="gmail",
                    help="`gmail --mailbox outlook` drafts the batch in SHU Outlook "
                         "(S&T only, verified addresses only)")
    ap.add_argument("--no-failover", action="store_true",
                    help="never move a Gmail transport failure to SHU Outlook")
    ap.add_argument("--cap", type=int, default=None,
                    help="one-run override of the per-mailbox daily draft cap "
                         "(Kenneth's call only; default mailroute.DAILY_CAP)")
    a = ap.parse_args()

    if a.stage == "status":
        cmd_status()
    elif a.stage == "resolve":
        r = stage_resolve(a.dry_run)
        verb = "would write" if a.dry_run else "wrote"
        print(f"RESOLVE: {verb} {len(r['wrote'])} pattern address(es); "
              f"{r['already']} already had one")
        for slug, addr, conf in r["wrote"][:40]:
            print(f"  + {slug:<28} {addr:<40} ({conf})")
        if r["blocked"]:
            print(f"\n  BLOCKED ({len(r['blocked'])}) — name cannot support a format:")
            for slug, why in r["blocked"]:
                print(f"    - {slug}: {why}")
        if r["unknown_firm"]:
            print(f"\n  NO PUBLISHED FORMAT ON FILE ({len(r['unknown_firm'])}):")
            for slug, firm in r["unknown_firm"][:30]:
                print(f"    - {slug}: {firm}")
    elif a.stage == "draft":
        r = stage_draft_report()
        print(f"DRAFT-READY : {len(r['ready'])}")
        print(f"WAITING     : {len(r['waiting'])} addressable, no draft yet")
        for slug, tier, status, addr in r["waiting"][:40]:
            print(f"  - {slug:<28} {tier:<10} {status:<9} {addr}")
        print(f"NO CHANNEL  : {len(r['no_channel'])} (no address AND no LinkedIn)")
    elif a.stage == "queue":
        r = stage_queue(a.dry_run, a.include_pattern)
        verb = "would queue" if a.dry_run else "queued"
        print(f"QUEUE: {verb} {len(r['queued'])} -> {OUTBOX / 'st-emails.json'}")
        for it in r["queued"]:
            print(f"  + {it['id']:<28} [{it['email_status']}] {it['subject'][:60]}")
        if r["skipped"]:
            print(f"\n  SKIPPED ({len(r['skipped'])}):")
            for slug, why in r["skipped"]:
                print(f"    - {slug}: {why}")
        if r["held"]:
            print(f"\n  HELD ({len(r['held'])}) -- guessed address, not queued. "
                  "Confirm the address (set `email:`) or pass --include-pattern.")
    elif a.stage == "gmail":
        return stage_gmail(a.dry_run, a.limit, gate=not a.no_gate, mailbox=a.mailbox,
                           failover=not a.no_failover, cap=a.cap)
    elif a.stage == "outlook":
        return stage_outlook(a.dry_run, a.limit, gate=not a.no_gate, reasons={})
    elif a.stage == "sync":
        # Reads Gmail Sent + replies + bounces back into the ledger. Writes
        # unless --dry-run, mirroring every other stage here.
        # Both mailboxes into ONE ledger, deduped on the contact slug: Gmail over
        # CDP, SHU Outlook from the connector export (mail_sync --outlook).
        cmd = [sys.executable, str(HERE / "mail_sync.py"), "--outlook"]
        return subprocess.call(cmd if a.dry_run else cmd + ["--apply"])
    elif a.stage == "learn":
        cmd_learn()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
