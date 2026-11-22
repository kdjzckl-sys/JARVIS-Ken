"""Email a newly published Bottleneck issue to the newsletter's subscribers through Resend Broadcasts.

Kenneth 2026-11-22: subscribers "should get an email notification about the signup and the newsletters when they
publish". This is the publish half; the signup half is /api/subscribe on the site. ship-tuesday.ps1 calls this right
after a successful push, and a failure here never fails the ship (the site is already live).

  py -3 -I bin/newsletter/send_issue.py [--dry-run [--date YYYY-MM-DD]] [--slug SLUG [--force-resend]]

What it sends: only an issue whose date is on or before today and no more than 3 days old (the back catalog is
never mailed), never a HELD issue (build.py's `hold`, a failed source audit), and at most once
(runtime/newsletter/sent.jsonl). Only to the Resend segment people joined through the subscribe form. The
176-address prospect list is NOT a subscriber list and must never be imported into it.

Safety (ultron gate 2026-11-22, os/forge/audits/2026-11-22-auctus-resend-forms.md):
  P1-1  a held issue is never due, with or without --slug.
  P2-1  no postal address or no unsubscribe variable -> REFUSED (exit 5), in the dry run too.
  P2-2  at-most-once: an O_EXCL lock (sent.lock), the ledger re-read under it, and a "pending" row fsynced BEFORE
        the POST. Any row for a slug (pending, sent or ambiguous) blocks it; only a definite rejection ("failed")
        frees it. A timeout, a 5xx or an unparseable 200 is AMBIGUOUS: the slug stays blocked and a resend takes a
        deliberate `--slug X --force-resend` by hand after checking the Resend dashboard.
  P2-3  --date is for --dry-run only.

Environment (Kenneth sets these; nothing is read from a file):
  RESEND_API_KEY        a Resend key with broadcast access (ship-tuesday.ps1 loads it only around this call)
  RESEND_SEGMENT_ID     the newsletter segment (/api/subscribe adds people to it)
  NEWSLETTER_FROM       a sender on a domain VERIFIED in Resend
Exit 0 sent or nothing due, 1 send failed or ambiguous, 2 bad arguments, 3 locked, 4 not configured, 5 refused.
Resend REST (docs read 2026-11-22): POST /broadcasts {segment_id, from, subject, html, name, send: true};
{{{RESEND_UNSUBSCRIBE_URL}}} in the html. Resend's Idempotency-Key does not cover /broadcasts, so the guard is local.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html as H
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SENT = REPO / "runtime" / "newsletter" / "sent.jsonl"
GATE = REPO / "bin" / "outbound" / "gate.config.json"
BASE = "https://auctussystemsops.com"
MAX_AGE_DAYS = 3
UNSUB = "{{{RESEND_UNSUBSCRIBE_URL}}}"


def lock_path() -> Path:
    return SENT.parent / "sent.lock"


def issues() -> list[dict]:
    sys.path.insert(0, str(HERE))
    sys.path.insert(0, str(REPO / "bin" / "auctus"))
    import build  # noqa: E402  (the one list of issues)
    return build.ISSUES


def plain(s: str) -> str:
    return H.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def ledger_state() -> dict[str, str]:
    """slug -> state of its LAST row. Rows written before 2026-11-22 carry no state and count as sent."""
    out: dict[str, str] = {}
    if not SENT.exists():
        return out
    for ln in SENT.read_text(encoding="utf-8").splitlines():
        try:
            row = json.loads(ln)
            out[row["slug"]] = row.get("state", "sent")
        except (ValueError, KeyError, TypeError):
            continue
    return out


def blocked_slugs() -> set[str]:
    return {s for s, st in ledger_state().items() if st != "failed"}


def append_row(row: dict) -> None:
    SENT.parent.mkdir(parents=True, exist_ok=True)
    with SENT.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")
        f.flush()
        os.fsync(f.fileno())


def postal() -> str:
    try:
        return json.loads(GATE.read_text(encoding="utf-8")).get("physical_address", "") or ""
    except (OSError, ValueError):
        return ""


def email_html(iss: dict) -> str:
    body = (HERE / "bodies" / f"{iss['n']:02d}-{iss['slug']}.html").read_text(encoding="utf-8")
    body = re.sub(r"<script.*?</script>", "", body, flags=re.S | re.I)
    url = f"{BASE}/newsletter/{iss['slug']}?utm_source=newsletter&utm_medium=email&utm_campaign={iss['slug']}"
    addr = H.escape(postal())
    return f"""<div style="max-width:620px;margin:0 auto;font-family:Georgia,'Times New Roman',serif;color:#15181c;line-height:1.6;font-size:17px">
<p style="font-family:Arial,sans-serif;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:#0d6f3f;margin:0 0 8px">The Bottleneck &middot; Issue {iss['n']:02d}</p>
<h1 style="font-weight:400;font-size:30px;line-height:1.15;margin:0 0 14px">{iss['h1']}</h1>
<p style="font-family:Arial,sans-serif;font-size:16px;color:#4a4f56;margin:0 0 24px">{iss['standfirst']}</p>
{body}
<p style="margin:28px 0"><a href="{url}" style="color:#0d6f3f">Read this issue on the site, with every source</a></p>
<hr style="border:0;border-top:1px solid #d9dce3;margin:28px 0 14px">
<p style="font-family:Arial,sans-serif;font-size:12px;color:#6b7280;line-height:1.5">You're getting this because you subscribed at auctussystemsops.com.
<a href="{UNSUB}" style="color:#6b7280">Unsubscribe</a>.<br>Auctus Systems &amp; Ops{', ' + addr if addr else ''}</p>
</div>"""


def due_issues(all_issues: list[dict], today: dt.date, slug: str | None, blocked: set[str], force: bool) -> list[dict]:
    """Held issues are never due (P1-1). Future issues are never due. Blocked slugs are due only on --force-resend."""
    out = []
    for i in all_issues:
        if i.get("hold"):
            continue
        d = dt.date.fromisoformat(i["date"])
        if d > today:
            continue
        if slug:
            if i["slug"] != slug:
                continue
        elif not 0 <= (today - d).days <= MAX_AGE_DAYS:
            continue
        if i["slug"] in blocked and not (force and slug):
            continue
        out.append(i)
    return out


def footer_ok(html: str) -> bool:
    return bool(postal().strip()) and UNSUB in html


def post_broadcast(payload: dict, key: str) -> tuple[str, str | None, str]:
    """-> (outcome, broadcast_id, detail). outcome: sent | failed (definite rejection) | ambiguous."""
    req = urllib.request.Request("https://api.resend.com/broadcasts", data=json.dumps(payload).encode("utf-8"),
                                 method="POST", headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        detail = f"HTTP {e.code} {e.read()[:300]!r}"
        return ("failed" if 400 <= e.code < 500 and e.code != 408 else "ambiguous"), None, detail
    except (OSError, ValueError) as e:  # timeouts, resets, DNS: the broadcast may or may not exist
        return "ambiguous", None, str(e)
    try:
        data = json.loads(raw or "{}")
    except ValueError:
        return "ambiguous", None, f"200 with a non-JSON body: {raw[:200]!r}"
    bid = data.get("id") if isinstance(data, dict) else None
    if not bid:
        return "ambiguous", None, f"200 without a broadcast id: {raw[:200]!r}"
    return "sent", bid, ""


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=None, help="treat this ISO date as today (dry run only)")
    ap.add_argument("--slug")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force-resend", action="store_true", help="with --slug: resend a blocked slug, by hand only")
    a = ap.parse_args(argv)
    real_today = dt.date.today()
    today = dt.date.fromisoformat(a.date) if a.date else real_today
    if not a.dry_run and today != real_today:
        print("REFUSED: --date is for --dry-run only")
        return 2
    if a.force_resend and not a.slug:
        print("REFUSED: --force-resend needs --slug")
        return 2

    due = due_issues(issues(), today, a.slug, blocked_slugs(), a.force_resend)
    if not due:
        print("nothing due: no unheld issue published in the last 3 days that hasn't been emailed")
        return 0
    iss = due[-1]
    subject = f"{iss['title']}: {plain(iss['h1'])}"[:150]
    html = email_html(iss)
    if not footer_ok(html):
        print("REFUSED: postal address or unsubscribe link missing (CAN-SPAM footer); nothing sent")
        return 5
    key, seg, frm = (os.environ.get(k, "") for k in ("RESEND_API_KEY", "RESEND_SEGMENT_ID", "NEWSLETTER_FROM"))
    if a.dry_run:
        print(f"DRY RUN: would email issue {iss['n']} ({iss['slug']}) to segment {seg or '<unset>'} from {frm or '<unset>'}")
        print(f"  subject: {subject}\n  html: {len(html):,} chars; unsubscribe link: True; postal address: True; key set: {bool(key)}")
        return 0
    if not (key and seg and frm):
        print("not configured: set RESEND_API_KEY, RESEND_SEGMENT_ID and NEWSLETTER_FROM (a verified-domain sender). Website only.")
        return 4

    lock = lock_path()
    lock.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        print(f"LOCKED: {lock} exists. Another send is running, or one crashed mid-send. Check the Resend dashboard "
              f"(Broadcasts) before deleting the lock; nothing sent.")
        return 3
    try:
        os.write(fd, f"{os.getpid()} {dt.datetime.now().isoformat(timespec='seconds')} {iss['slug']}".encode())
        os.close(fd)
        # Re-check under the lock: another run may have written a row since we computed `due`.
        if iss["slug"] in blocked_slugs() and not (a.force_resend and a.slug):
            print(f"nothing due: {iss['slug']} already has a ledger row (checked under the lock)")
            return 0
        base = {"slug": iss["slug"], "n": iss["n"], "date": iss["date"]}
        append_row({**base, "state": "pending", "at": dt.datetime.now().isoformat(timespec="seconds"),
                    **({"force_resend": True} if a.force_resend else {})})
        payload = {"segment_id": seg, "from": frm, "subject": subject, "html": html,
                   "name": f"The Bottleneck {iss['n']:02d}: {iss['slug']}", "send": True}
        outcome, bid, detail = post_broadcast(payload, key)
        append_row({**base, "state": outcome, "broadcast_id": bid, "detail": detail or None,
                    "at": dt.datetime.now().isoformat(timespec="seconds")})
        if outcome == "sent":
            print(f"SENT issue {iss['n']} ({iss['slug']}) to segment {seg}: broadcast {bid}")
            return 0
        if outcome == "failed":
            print(f"send FAILED (rejected, nothing went out; the next run may retry): {detail}")
            return 1
        print(f"send AMBIGUOUS: {detail}. The broadcast may have gone out. Check the Resend dashboard; {iss['slug']} "
              f"stays blocked. Resend only by hand: send_issue.py --slug {iss['slug']} --force-resend")
        return 1
    finally:
        try:
            lock.unlink()
        except OSError:
            pass


if __name__ == "__main__":
    raise SystemExit(main())
