"""Build the 2026-10-12 S&T new-targets batch from work/network/st-final.json.

st-final.json: list of accepted targets (fields from the sourcing agents) PLUS
my hand-written fields: slug, subject, body, followup, why (one paragraph),
priority. Writes:
  - areas/network/contacts/<slug>.md  (NO "## Draft" heading and NO headline:
    so bin/network/st_line.py queue cannot sweep these into st-emails.json,
    which feeds the SHU Outlook auto-send path. Review-only by design.)
  - areas/network/outbox/2026-10-12-st-new-targets.json  (status for-kenneth-review)
  - areas/network/outbox/2026-10-12-st-new-targets.md
  - work/network/hv-input.json  (human_voice.py shape)
  - work/network/gate-input.json (os/career/outreach/gate.py shape)
Refuses to overwrite an existing contact file.
"""
import json, re, glob, datetime as dt, sys, os

J = "C:/Users/lionelke/Downloads/JARVIS"
W = J + "/runtime/overnight/2026-10-12/work/network"
NL = chr(10)
Q = chr(34)

items = json.load(open(W + "/st-final.json", encoding="utf-8"))

# ---- date sweep: existing s-and-t next_touch load per day
load = {}
for f in glob.glob(J + "/areas/network/contacts/*.md"):
    t = open(f, encoding="utf-8", errors="ignore").read(3000)
    if re.search(r"^network:\s*s-and-t", t, re.M):
        m = re.search(r"^next_touch:\s*\"?(\d{4}-\d{2}-\d{2})", t, re.M)
        if m:
            load[m.group(1)] = load.get(m.group(1), 0) + 1

BLOCK = {"2026-11-04", "2026-11-13", "2026-11-25", "2026-11-26", "2026-11-27"}  # Journey, Baruch conf, Thanksgiving
d = dt.date(2026, 11, 9)
dates = []
sweep = []
while len(dates) < len(items):
    iso = d.isoformat()
    if d.weekday() < 5 and iso not in BLOCK and load.get(iso, 0) <= 2:
        dates.append(iso)
        sweep.append(iso + " existing=" + str(load.get(iso, 0)))
    d += dt.timedelta(days=1)

def yq(s):
    return Q + str(s).replace(Q, "'") + Q

out_items, md = [], []
for it, date in zip(items, dates):
    slug = it["slug"]
    path = J + "/areas/network/contacts/" + slug + ".md"
    if os.path.exists(path):
        print("SKIP exists", slug)
        continue
    it["planned"] = date
    # two concrete weekdays one week after the planned send (re-date both if the send slips)
    pd = dt.date.fromisoformat(date) + dt.timedelta(days=7)
    while pd.weekday() > 3:
        pd += dt.timedelta(days=1)
    pd2 = pd + dt.timedelta(days=1)
    days = pd.strftime("%A") + " " + str(pd.month) + "/" + str(pd.day) + " or " + pd2.strftime("%A") + " " + str(pd2.month) + "/" + str(pd2.day)
    for k in ("body", "followup"):
        it[k] = it[k].replace("{DAYS}", days)
    it["days_offered"] = days if "{DAYS}" not in it["body"] else ""
    wc = len(it["body"].split())
    it["words"] = wc
    fm = [
        "---",
        "name: " + it["name"],
        "network: s-and-t",
        "entry: sourced",
        "tier: " + it["tier"],
        "role: " + yq(it["title_verbatim"] + " @ " + it["firm"]),
        "firm: " + yq(it["firm"]),
        "how_met: cold",
        'how_kenneth_knows: ""',
        "status: cold",
        "sourced: 2026-10-13",
        'first_touch: ""',
        "planned_first_touch: " + date,
        'last_touch: ""',
        "next_touch: " + date + "   # proposed; batch 2026-10-12-st-new-targets, for-kenneth-review",
        "priority: " + it.get("priority", "medium"),
        "pirate_overlap: false",
        "review_status: for-kenneth-review",
        "email: " + it["email"],
        "email_status: verified",
        "email_source: " + yq(it["email_source_url"]),
        "channel: email",
        "source_urls:",
        "  - " + it["title_source_url"],
    ]
    if it["email_source_url"] != it["title_source_url"]:
        fm.append("  - " + it["email_source_url"])
    fm.append("---")
    body = [
        "",
        "# " + it["name"],
        "",
        "## Why this person matters",
        it["why"],
        "",
        "## Gate (sourced 2026-10-13, overnight worker)",
        "",
        "| Field | Value | Source |",
        "|---|---|---|",
        "| Name | " + it["name"] + " | " + it["title_source_url"] + " |",
        "| Firm | " + it["firm"] + " | same |",
        "| Seat (verbatim) | " + it["title_verbatim"] + " | same |",
        "| Desk | " + it.get("seat", "") + " | same |",
        "| Location | " + (it.get("location") or "not printed") + " | same |",
        "| Email | " + it["email"] + (" (Cloudflare-obfuscated, decoded from raw HTML)" if it.get("email_obfuscated") else "") + " | " + it["email_source_url"] + " |",
        "| Why-them quote | \"" + it["hook_quote"].replace("|", "/") + "\" | " + it["title_source_url"] + " |",
        "| Education | " + (it.get("education") or "not printed") + " | |",
        "| Title mismatch | " + (it.get("third_party_title_mismatch") or "none found") + " | |",
        "",
        "Address published on the page above. Not guessed, not constructed. If the page no longer shows it on send day, do not send by any other channel.",
        "",
        "## Proposed draft (for Kenneth's review: NOT queued)",
        "",
        "Deliberately not under a `## Draft` heading and no `headline:` in frontmatter: `st_line.py queue` would otherwise",
        "sweep this into st-emails.json (the SHU auto-send path). To approve: rename this heading to `## Draft`, add",
        "`headline: " + it["subject"] + "` to the frontmatter, then run the normal queue.",
        "",
        "**Subject:** " + it["subject"],
        "**Words:** " + str(wc) + " (cap 100)",
        "",
        "```",
        it["body"],
        "```",
        "",
        "**Follow-up (send 10 days after the first note if no reply, same thread, once):**",
        "",
        "```",
        it["followup"],
        "```",
        "",
        "If the send slips past " + date + ", re-date any weekday named in the note to one week after the real send.",
        "",
        "## Touchpoints",
        "- 2026-10-13 — Sourced by overnight network worker (first-party page, email printed). Draft proposed, status for-kenneth-review. Nothing sent.",
        "",
        "## Notes",
        it.get("notes_for_file", ""),
        "",
    ]
    open(path, "w", encoding="utf-8", newline=NL).write(NL.join(fm + body))
    out_items.append({
        "id": slug, "name": it["name"], "to": it["email"], "subject": it["subject"],
        "body": it["body"], "followup": it["followup"], "tier": it["tier"],
        "firm": it["firm"], "title": it["title_verbatim"],
        "email_status": "verified", "email_source_url": it["email_source_url"],
        "planned": date, "words": wc, "status": "for-kenneth-review",
        "hook": it["hook_quote"], "priority": it.get("priority", "medium"),
    })

# append-safe: keep earlier batch items not rebuilt this run
OUTP = J + "/areas/network/outbox/2026-10-12-st-new-targets.json"
if os.path.exists(OUTP):
    prev = json.load(open(OUTP, encoding="utf-8")).get("emails", [])
    new_ids = {e["id"] for e in out_items}
    out_items = [p for p in prev if p["id"] not in new_ids] + out_items
out_items.sort(key=lambda e: e["planned"])
for n, e in enumerate(out_items, 1):
    md += [
        "### " + str(n) + ". " + e["name"] + " — " + e["title"] + ", " + e["firm"] + " (" + e["tier"] + ", priority " + e.get("priority", "") + ")",
        "",
        "- **To:** " + e["to"] + " (printed on " + e["email_source_url"] + ")",
        "- **Proposed send:** " + e["planned"] + " · **Hook:** \"" + e.get("hook", "")[:220] + "\"",
        "- **Subject:** " + e["subject"] + " · **Words:** " + str(e["words"]),
        "",
        "```",
        e["body"],
        "```",
        "",
        "Follow-up (+10 days, once):",
        "",
        "```",
        e["followup"],
        "```",
        "",
    ]

payload = {
    "generated": dt.datetime.now().isoformat(timespec="seconds"),
    "lane": "s-and-t",
    "batch": "2026-10-12-st-new-targets",
    "status": "for-kenneth-review",
    "note": "NOT a send queue. Nothing here is wired to any sender. Contact files carry no ## Draft heading so st_line queue skips them.",
    "signature": "Kenneth Lionel" + NL + "Seton Hall University | Stillman School of Business" + NL + "B.S. Mathematical Finance, Class of 2029",
    "date_sweep": sweep,
    "emails": out_items,
}
json.dump(payload, open(OUTP, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump({"messages": [{"id": e["id"], "subject": e["subject"], "body": e["body"]} for e in out_items]},
          open(W + "/hv-input.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump({"emails": [{k: e[k] for k in ("id", "name", "to", "subject", "body", "tier", "email_status", "planned")} for e in out_items]},
          open(W + "/gate-input.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
open(W + "/st-md-body.md", "w", encoding="utf-8", newline=NL).write(NL.join(md))
print("wrote", len(out_items), "dates", dates[0] if dates else "", "->", dates[-1] if dates else "")
print(NL.join(sweep))
