# -*- coding: utf-8 -*-
"""The daily career sweep. Class C: no LLM, no keys. Runs as JARVIS-Career-Sweep at 06:30.

    python bin/career/sweep.py            # scan boards, verify apply URLs, route CVs, export drafts
    python bin/career/sweep.py --no-net   # skip the two network steps (offline smoke test)

WHY THIS EXISTS. The LLM pass (JARVIS-Agent-Hunter, 08:00) was budget-skipped on four of the
five days before 2026-09-03 because it draws from the shared $30 pool after the overnight
loops have spent it. A pass that does not run finds nothing. This sweep costs $0, cannot be
budget-skipped, and does the deterministic 80%: which first-party boards posted something
new since yesterday, which apply URLs drifted, which role has no resume routed, and the
review drafts. It writes ONE file hunter and Kenneth both read first:

    areas/career/leads/latest.md

Hunter's 08:00 prompt reads that file before it searches anything, so the expensive model
call starts from a diff instead of from zero.

Steps, in order (each reported, none silently skipped):
  1. boards.py scan      -> areas/career/leads/<date>-boards.json   (net-new vs previous file)
  2. boards.py verify    -> apply-URL drift on every live role
  3. cv_route.py check   -> MISSING / REVIEW resume routing
  4. drafts.py           -> areas/career/drafts/*.md + README index
  5. write latest.md + append sweep-log.csv

NEVER submits, never touches a portal, never edits a role file except cv_route `fix`
which fills BLANK cv_variant fields only (run here on purpose - a blank field is a wrong
resume waiting to happen).

Python: C:/Users/lionelke/AppData/Local/Python/bin/python.exe
"""

import argparse
import datetime as dt
import glob
import io
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
LEADS = os.path.join(REPO, "areas", "career", "leads")
LATEST = os.path.join(LEADS, "latest.md")
LOG = os.path.join(LEADS, "sweep-log.csv")
PY = sys.executable


def run(args, timeout=600):
    """Run a sibling tool, capture everything. A crash is reported, not swallowed."""
    try:
        r = subprocess.run([PY] + args, cwd=REPO, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
        return r.returncode, (r.stdout or "") + (("\n[stderr]\n" + r.stderr) if r.stderr.strip() else "")
    except subprocess.TimeoutExpired:
        return 124, "TIMEOUT after %ds" % timeout
    except Exception as e:  # noqa: BLE001
        return 1, "%s: %s" % (type(e).__name__, e)


def board_files():
    return sorted(glob.glob(os.path.join(LEADS, "*-boards.json")))


def load(p):
    with io.open(p, encoding="utf-8") as fh:
        return json.load(fh)


def net_new(today_path):
    """Rows in today's sweep whose URL was not in the most recent NON-EMPTY previous sweep.

    A failed run leaves a snapshot that is technically present and semantically empty.
    Diffing against it reports the entire pull as net-new (2026-09-15: the headline said 100,
    the truth was 25). Walk backwards to the last baseline that actually has rows.
    """
    cutoff = os.path.basename(today_path)
    files = [f for f in board_files() if os.path.basename(f) < cutoff]
    cur = load(today_path)
    for prev_path in reversed(files):
        try:
            prev_rows = load(prev_path).get('rows', [])
        except Exception:  # noqa: BLE001 - an unreadable snapshot is not a baseline
            continue
        if not prev_rows:
            continue
        prev_urls = {r.get('url') for r in prev_rows}
        return ([r for r in cur.get('rows', []) if r.get('url') not in prev_urls],
                os.path.basename(prev_path))
    return cur.get('rows', []), None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--no-net", action="store_true", help="skip scan + verify (offline smoke)")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    os.makedirs(LEADS, exist_ok=True)
    today = dt.date.today().isoformat()
    now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    sections, summary = [], {"date": today}

    # 1. scan
    scan_out, fresh, prev_name, scan_meta = "", [], None, {}
    scan_failed = False
    if a.no_net:
        scan_out = "(skipped: --no-net)"
    else:
        rc, scan_out = run([os.path.join(HERE, "boards.py"), "scan"])
        today_path = os.path.join(LEADS, "%s-boards.json" % today)
        if rc == 0 and os.path.exists(today_path):
            scan_meta = {k: v for k, v in load(today_path).items() if k != "rows"}
            fresh, prev_name = net_new(today_path)
        else:
            scan_failed = True
            scan_out = "SCAN FAILED rc=%s\n%s" % (rc, scan_out)
    summary.update(boards=scan_meta.get("boards_swept", ""), postings=scan_meta.get("postings_seen", ""),
                   relevant=scan_meta.get("student_relevant", ""), not_on_board=scan_meta.get("not_yet_on_board", ""),
                   net_new="SCAN FAILED" if scan_failed else len(fresh))
    if scan_failed:
        s = ["## 1. Net-new postings - SCAN FAILED. **THIS IS NOT A ZERO.**", "",
             "**The board scan did not complete, so this run does not know what posted today.**",
             "",
             "A failed fetch and a quiet day are indistinguishable in a count, so this section "
             "refuses to print one. Do NOT read this run as 'nothing new'. Re-run "
             "`python bin/career/boards.py scan`, then sweep.py, before trusting any net-new "
             "figure - and treat every deadline on the board as unverified for today.", "",
             "```", (scan_out.strip()[-1500:] or "(no output captured)"), "```"]
    elif fresh:
        s = ["## 1. Net-new postings since the previous sweep (%s)" % (prev_name or "no previous file"), ""]
        s.append("**%d new** first-party posting(s). These are LEADS - the five-field gate still applies; "
                 "read the posting for class year before scoring." % len(fresh))
        s.append("")
        s.append("| Employer | Title | Location | URL |")
        s.append("|---|---|---|---|")
        for r in fresh:
            s.append("| %s | %s | %s | %s |" % (r.get("employer", ""), r.get("title", "")[:80], r.get("location", "")[:40], r.get("url", "")))
    else:
        s = ["## 1. Net-new postings since the previous sweep (%s)" % (prev_name or "no previous file"), ""]
        s.append("None. %s postings seen across %s boards; %s student-relevant; %s not yet on the board (all already seen yesterday)."
                 % (scan_meta.get("postings_seen", "?"), scan_meta.get("boards_swept", "?"),
                    scan_meta.get("student_relevant", "?"), scan_meta.get("not_yet_on_board", "?")))
    unreachable = None if scan_failed else re.search(r"UNREACHABLE.*?\n((?:  .*\n)+)", scan_out)
    if unreachable:
        s += ["", "**Boards unreachable this run** (reported, not dropped):", "", "```", unreachable.group(1).rstrip(), "```"]
    sections.append("\n".join(s))

    # 2. verify
    if a.no_net:
        ver_out, bad = "(skipped: --no-net)", ""
    else:
        rc, ver_out = run([os.path.join(HERE, "boards.py"), "verify"])
        m = re.search(r"^(\d+) of (\d+) need attention", ver_out, re.M)
        bad = m.group(1) if m else "?"
    summary["verify_bad"] = bad
    flagged = [ln for ln in ver_out.splitlines() if ln.startswith("[") and not ln.lower().startswith("[ok")]
    s = ["## 2. Apply-URL drift (%s need attention)" % bad, ""]
    if flagged:
        s += ["```"] + flagged[:40] + ["```", "",
              "A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date "
              "for 'does this exist' is short, the one for a deadline is not (les-00003)."]
    else:
        s.append("Every live apply URL answered. " + ("(offline run)" if a.no_net else ""))
    sections.append("\n".join(s))

    # 3. cv route (fix blanks, then report)
    run([os.path.join(HERE, "cv_route.py"), "fix"])
    rc, cv_out = run([os.path.join(HERE, "cv_route.py"), "check"])
    m = re.search(r"CV-ROUTE ok=(\d+) missing=(\d+) review=(\d+) pdf_missing=(\S+)", cv_out)
    summary.update(cv_ok=m.group(1) if m else "?", cv_missing=m.group(2) if m else "?",
                   cv_review=m.group(3) if m else "?", pdf_missing=m.group(4) if m else "?")
    s = ["## 3. Resume routing (ok %s / missing %s / review %s / PDFs missing: %s)" % (
        summary["cv_ok"], summary["cv_missing"], summary["cv_review"], summary["pdf_missing"]), ""]
    lines = [ln for ln in cv_out.splitlines() if ln.startswith("[")]
    s += (["```"] + lines + ["```"]) if lines else ["Every live role names the resume variant the table expects."]
    sections.append("\n".join(s))

    # 4. drafts
    rc, dr_out = run([os.path.join(HERE, "drafts.py")])
    m = re.search(r"live_with_packet=(\d+) written=(\d+) unchanged=(\d+) no_packet=(\d+)", dr_out)
    m2 = re.search(r"pending=(\d+) approved=(\d+) changes=(\d+) \| submitted=(\d+)", dr_out)
    summary.update(drafts=m.group(1) if m else "?", drafts_changed=m.group(2) if m else "?",
                   no_packet=m.group(4) if m else "?", pending=m2.group(1) if m2 else "?",
                   approved=m2.group(2) if m2 else "?", submitted=m2.group(4) if m2 else "?")
    s = ["## 4. Review drafts (`areas/career/drafts/README.md`)", "",
         "- %s live roles have a packet -> %s draft files (%s changed this run)" % (summary["drafts"], summary["drafts"], summary["drafts_changed"]),
         "- review: %s pending / %s approved; submitted: %s" % (summary["pending"], summary["approved"], summary["submitted"]),
         "- %s live roles have NO packet yet - listed at the bottom of the index; hunter owes them" % summary["no_packet"]]
    sections.append("\n".join(s))

    # 5. write
    head = ["---", "generated: %s" % now, "tool: bin/career/sweep.py", "class: C", "---", "",
            "# Career sweep - %s" % today, "",
            "Deterministic, $0. **Hunter: read this before searching anything.** The web search "
            "is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, "
            "SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).", "",
            "| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |",
            "|---|---|---|---|---|---|---|---|---|",
            "| %s | %s | %s | %s | **%s** | %s | %s | %s | %s |" % (
                summary.get("boards", ""), summary.get("postings", ""), summary.get("relevant", ""),
                summary.get("not_on_board", ""), summary.get("net_new", ""), summary.get("verify_bad", ""),
                summary.get("cv_missing", ""), summary.get("pending", ""), summary.get("submitted", "")), ""]
    with io.open(LATEST, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(head) + "\n\n" + "\n\n".join(sections) + "\n")

    cols = ["date", "boards", "postings", "relevant", "not_on_board", "net_new", "verify_bad",
            "cv_missing", "cv_review", "drafts", "no_packet", "pending", "approved", "submitted"]
    new_log = not os.path.exists(LOG)
    with io.open(LOG, "a", encoding="utf-8", newline="\n") as fh:
        if new_log:
            fh.write(",".join(cols) + "\n")
        fh.write(",".join(str(summary.get(c, "")) for c in cols) + "\n")

    print("CAREER SWEEP %s  net_new=%s  url_drift=%s  cv_missing=%s  drafts=%s (pending %s, submitted %s)  no_packet=%s"
          % (today, summary.get("net_new"), summary.get("verify_bad"), summary.get("cv_missing"),
             summary.get("drafts"), summary.get("pending"), summary.get("submitted"), summary.get("no_packet")))
    print("wrote %s" % os.path.relpath(LATEST, REPO))
    if scan_failed:
        print("SCAN FAILED - net-new is UNKNOWN, not 0. Re-run boards.py scan before trusting this brief.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
