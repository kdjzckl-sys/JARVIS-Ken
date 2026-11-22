"""Email a newly published Bottleneck issue to the newsletter's subscribers through Resend Broadcasts.

Kenneth 2026-11-22: subscribers "should get an email notification about the signup and the newsletters when they
publish". This is the publish half; the signup half is /api/subscribe on the site. ship-tuesday.ps1 calls this right
after a successful push, and a failure here never fails the ship (the site is already live).

  py -3 -I bin/newsletter/send_issue.py --date YYYY-MM-DD [--dry-run] [--slug SLUG]

What it sends: only an issue whose date is on or before --date and no more than 3 days old (the back catalog is
never mailed), and only once (runtime/newsletter/sent.jsonl). Only to the Resend segment people joined through the
subscribe form. The 176-address prospect list is NOT a subscriber list and must never be imported into it.

Environment (Kenneth sets these; nothing is read from a file):
  RESEND_API_KEY        a Resend key with broadcast access
  RESEND_SEGMENT_ID     the newsletter segment (/api/subscribe adds people to it)
  NEWSLETTER_FROM       a sender on a domain VERIFIED in Resend, e.g. "Kenneth Lionel <newsletter@auctussystemsops.com>"
Exit 0 sent or nothing due, 1 send failed, 4 not configured. Resend REST (docs read 2026-11-22):
POST /broadcasts {segment_id, from, subject, html, name, send: true}; {{{RESEND_UNSUBSCRIBE_URL}}} in the html.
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


def issues() -> list[dict]:
    sys.path.insert(0, str(HERE))
    sys.path.insert(0, str(REPO / "bin" / "auctus"))
    import build  # noqa: E402  (the one list of issues)
    return build.ISSUES


def plain(s: str) -> str:
    return H.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def sent_slugs() -> set[str]:
    if not SENT.exists():
        return set()
    out = set()
    for ln in SENT.read_text(encoding="utf-8").splitlines():
        try:
            out.add(json.loads(ln)["slug"])
        except (ValueError, KeyError):
            continue
    return out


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
<a href="{{{{{{RESEND_UNSUBSCRIBE_URL}}}}}}" style="color:#6b7280">Unsubscribe</a>.<br>Auctus Systems &amp; Ops{', ' + addr if addr else ''}</p>
</div>"""


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--slug")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.date)
    done = sent_slugs()
    due = [i for i in issues()
           if (a.slug and i["slug"] == a.slug) or
           (not a.slug and 0 <= (today - dt.date.fromisoformat(i["date"])).days <= MAX_AGE_DAYS)]
    due = [i for i in due if i["slug"] not in done and dt.date.fromisoformat(i["date"]) <= today]
    if not due:
        print("nothing due: no issue published in the last 3 days that hasn't been emailed")
        return 0
    iss = due[-1]
    subject = f"{iss['title']}: {plain(iss['h1'])}"[:150]
    html = email_html(iss)
    key, seg, frm = (os.environ.get(k, "") for k in ("RESEND_API_KEY", "RESEND_SEGMENT_ID", "NEWSLETTER_FROM"))
    if a.dry_run:
        print(f"DRY RUN: would email issue {iss['n']} ({iss['slug']}) to segment {seg or '<unset>'} from {frm or '<unset>'}")
        print(f"  subject: {subject}\n  html: {len(html):,} chars; unsubscribe link: {'RESEND_UNSUBSCRIBE_URL' in html}; postal address: {bool(postal())}")
        return 0
    if not (key and seg and frm):
        print("not configured: set RESEND_API_KEY, RESEND_SEGMENT_ID and NEWSLETTER_FROM (a verified-domain sender). Website only.")
        return 4
    payload = {"segment_id": seg, "from": frm, "subject": subject, "html": html,
               "name": f"The Bottleneck {iss['n']:02d}: {iss['slug']}", "send": True}
    req = urllib.request.Request("https://api.resend.com/broadcasts", data=json.dumps(payload).encode("utf-8"), method="POST",
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        print(f"send FAILED: HTTP {e.code} {e.read()[:300]!r}")
        return 1
    except OSError as e:
        print(f"send FAILED: {e}")
        return 1
    SENT.parent.mkdir(parents=True, exist_ok=True)
    with SENT.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"slug": iss["slug"], "n": iss["n"], "date": iss["date"], "broadcast_id": data.get("id"),
                            "sent_at": dt.datetime.now().isoformat(timespec="seconds")}) + "\n")
    print(f"SENT issue {iss['n']} ({iss['slug']}) to segment {seg}: broadcast {data.get('id')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
