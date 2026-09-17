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
             (Kenneth sends by hand)  --sent-->   sent  --learn-->  scored

INTERPRETER: openpyxl lives only under the py launcher on this box.

    py -3 bin/network/st_line.py status

WHAT THIS NEVER DOES:
  * Never sends. Not one stage puts a message on the wire. `gmail` creates
    DRAFTS in Kenneth's mailbox and stops.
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


def stage_queue(dry: bool) -> dict:
    """Drafted + addressed contacts -> outbox/emails.json for the Gmail step.

    Refuses a contact whose headline is not unique across the queue: a repeated
    subject line is the single clearest tell of a mass mail, and Kenneth's
    stated requirement is a unique headline per person.
    """
    OUTBOX.mkdir(parents=True, exist_ok=True)
    items, skipped = [], []
    seen_subjects = {}
    for path, fm in lane_files():
        addr, status = email_status(fm)
        if status == "none" or not has_draft_section(path) or not fm.get("headline"):
            continue
        subject = fm["headline"].strip()
        norm = re.sub(r"\W+", " ", subject.lower()).strip()
        if norm in seen_subjects:
            skipped.append((path.stem, f"headline duplicates {seen_subjects[norm]}"))
            continue
        seen_subjects[norm] = path.stem
        txt = path.read_text(encoding="utf-8-sig", errors="replace")
        m = re.search(r"(?m)^##\s+Draft\b[^\n]*\n", txt)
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
    return {"queued": items, "skipped": skipped}


LAB = REPO / "os" / "career" / "outreach"


def gate_queue(src, dry=False):
    """Score the queue through os/career/outreach and split it pass / fail.

    Why HERE and not at `queue`: this is the last point at which a message is
    still only a file. `gmail` puts it in the Drafts folder Kenneth actually
    sends from, and a draft sitting in Gmail carries no score with it -- the
    eight drafts created on 2026-09-15 were the pre-gate copy, and nothing in
    the mailbox said so. A scorer that does not sit on the path to the mailbox
    is a report, not a gate.

    Fail-closed on the messages, open on the tool: if the lab cannot be
    imported the batch proceeds with a loud warning, because a scoring bug must
    not be able to stop a send Kenneth has decided to make.

    The blocked set is written to st-emails.blocked.json with its reasons, and
    st-emails.json is rewritten to the passing subset. Nothing is lost: the
    queue is DERIVED, and `queue` regenerates all of it from the contact files,
    which are the source of truth.
    """
    try:
        sys.path.insert(0, str(LAB))
        import score as lab  # noqa: PLC0415
    except Exception as exc:  # noqa: BLE001
        print(f"  [gate] outreach lab unavailable ({exc}) -- proceeding UNGATED")
        return None

    d = json.loads(src.read_text(encoding="utf-8-sig"))
    emails = d.get("emails", [])
    if not emails:
        return None
    items = [{"id": e["id"], "subject": e.get("subject", ""),
              "body": e.get("body", ""),
              "level": e.get("tier") or "unknown",
              "anchors": lab.anchors_for(e["id"])} for e in emails]
    lex = lab.Lexicon(LAB / "mass.json")
    levels = lab.load_json(LAB / "levels.json", {}) or {}
    th = levels.get("thresholds", {"max_mass": 40, "min_signal": 60})
    rows = {r["id"]: r for r in lab.score_batch(items, lex, levels, th)}

    keep = [e for e in emails if rows[e["id"]]["verdict"] == "SEND"]
    drop = [e for e in emails if rows[e["id"]]["verdict"] != "SEND"]
    if not drop:
        print(f"  [gate] {len(keep)}/{len(emails)} cleared the outreach gate")
        return {"kept": keep, "dropped": []}

    blocked = src.with_name("st-emails.blocked.json")
    if not dry:
        blocked.write_text(json.dumps(
        {"generated": dt.datetime.now().isoformat(timespec="seconds"),
         "why": "Held back by os/career/outreach. Rewrite, re-run `queue`, then `gmail`.",
         "blocked": [{"id": e["id"], "level": rows[e["id"]]["level"],
                      "mass": rows[e["id"]]["mass"]["score"],
                      "boilerplate_share": rows[e["id"]]["mass"]["boilerplate_share"],
                      "signal": rows[e["id"]]["signal"]["score"],
                      "fixes": rows[e["id"]]["fixes"]} for e in drop]},
        indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"  [gate] {len(keep)}/{len(emails)} cleared; {len(drop)} HELD BACK")
    for e in drop:
        r = rows[e["id"]]
        print(f"    - {e['id']:<24} MASS {r['mass']['score']:>5.0f}  "
              f"boiler {r['mass']['boilerplate_share']:>3.0f}%  "
              f"SIGNAL {r['signal']['score']:>5.0f}")
        for f in r["fixes"][:2]:
            print(f"        {f[:96]}")
    print(f"    reasons in full: {blocked}")

    if not dry:
        d["emails"] = keep
        d["gated_by"] = "os/career/outreach"
        d["gated_at"] = dt.datetime.now().isoformat(timespec="seconds")
        src.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return {"kept": keep, "dropped": drop}


def stage_gmail(dry: bool, limit: int, gate: bool = True) -> int:
    """Hand the queue to the CDP drafter. Creates DRAFTS only."""
    src = OUTBOX / "st-emails.json"
    if not src.exists():
        print("No st-emails.json. Run `queue` first.")
        return 1
    if not CDP_SCRIPT.exists():
        print(f"CDP drafter missing: {CDP_SCRIPT}")
        return 1
    if gate:
        res = gate_queue(src, dry)
        if res is not None and not res["kept"]:
            print("Nothing cleared the outreach gate. No draft created.")
            return 1
    else:
        print("  [gate] BYPASSED by --no-gate. Every queued message will be drafted.")
    cmd = [str(CDP_PYTHON), str(CDP_SCRIPT), "--emails", str(src),
           "--profile", GMAIL_PROFILE, "--limit", str(limit)]
    if dry:
        print("DRY RUN — would execute:\n  " + " ".join(cmd))
        return 0
    print("Launching CDP drafter. Chrome must be running with the "
          f"{GMAIL_PROFILE} profile on port 9222 (the script will tell you if not).")
    rc = subprocess.call(cmd)
    # Stamp from the RECEIPT, which the drafter reconciles against the Drafts
    # folder itself. Stamping from the exit code would re-import the exact bug
    # that made the first run claim 8/8 with 2 on disk.
    receipt = src.with_suffix(".receipt.jsonl")
    if receipt.exists():
        state: dict[str, bool] = {}
        for line in receipt.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    r = json.loads(line)
                    state[r["id"]] = bool(r.get("ok"))
                except (json.JSONDecodeError, KeyError):
                    pass
        n = sum(set_field(CONTACTS / f"{cid}.md", "gmail_draft_at", TODAY)
                for cid, ok in state.items()
                if ok and (CONTACTS / f"{cid}.md").exists())
        print(f"Stamped gmail_draft_at on {n} contact file(s).")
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
    sent = [r for r in rows if r.get("sent_at")]
    replied = [r for r in rows if r.get("replied_at")]
    print(f"LEARNING LEDGER — {ledger}")
    print(f"  outcomes recorded : {len(rows)}")
    print(f"  sent              : {len(sent)}")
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
                                      "gmail", "learn"])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--no-gate", action="store_true",
                    help="skip the outreach gate on `gmail` (says so loudly)")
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
        r = stage_queue(a.dry_run)
        verb = "would queue" if a.dry_run else "queued"
        print(f"QUEUE: {verb} {len(r['queued'])} -> {OUTBOX / 'st-emails.json'}")
        for it in r["queued"]:
            print(f"  + {it['id']:<28} [{it['email_status']}] {it['subject'][:60]}")
        if r["skipped"]:
            print(f"\n  SKIPPED ({len(r['skipped'])}):")
            for slug, why in r["skipped"]:
                print(f"    - {slug}: {why}")
    elif a.stage == "gmail":
        return stage_gmail(a.dry_run, a.limit, gate=not a.no_gate)
    elif a.stage == "learn":
        cmd_learn()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
