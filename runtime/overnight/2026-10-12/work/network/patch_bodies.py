"""Re-sync bodies/subjects from drafts.json into already-built contact files and the outbox JSON,
keeping each item's planned date. Then regenerate hv-input.json, gate-input.json and st-md-body.md.
Only touches this batch's files."""
import json, datetime as dt
J = "C:/Users/lionelke/Downloads/JARVIS"
W = J + "/runtime/overnight/2026-10-12/work/network"
NL = chr(10)
OUTP = J + "/areas/network/outbox/2026-10-12-st-new-targets.json"
drafts = {v["slug"]: v for v in json.load(open(W + "/drafts.json", encoding="utf-8")).values()}
payload = json.load(open(OUTP, encoding="utf-8"))

def days_for(date):
    HOL = {"11-26", "11-27", "12-24", "12-25", "12-31", "01-01"}
    pd = dt.date.fromisoformat(date) + dt.timedelta(days=7)
    while pd.weekday() > 3 or pd.strftime("%m-%d") in HOL or (pd + dt.timedelta(days=1)).strftime("%m-%d") in HOL:
        pd += dt.timedelta(days=1)
    pd2 = pd + dt.timedelta(days=1)
    return pd.strftime("%A") + " " + str(pd.month) + "/" + str(pd.day) + " or " + pd2.strftime("%A") + " " + str(pd2.month) + "/" + str(pd2.day)

changed = []
for e in payload["emails"]:
    d = drafts.get(e["id"])
    if not d:
        continue
    days = days_for(e["planned"])
    nb = d["body"].replace("{DAYS}", days)
    nf = d["followup"].replace("{DAYS}", days)
    if nb == e["body"] and nf == e["followup"] and d["subject"] == e["subject"]:
        continue
    path = J + "/areas/network/contacts/" + e["id"] + ".md"
    t = open(path, encoding="utf-8").read()
    t = t.replace(e["body"], nb).replace(e["followup"], nf)
    t = t.replace("**Subject:** " + e["subject"], "**Subject:** " + d["subject"])
    t = t.replace("`headline: " + e["subject"] + "`", "`headline: " + d["subject"] + "`")
    t = t.replace("**Words:** " + str(e["words"]) + " (cap 100)", "**Words:** " + str(len(nb.split())) + " (cap 100)")
    open(path, "w", encoding="utf-8", newline=NL).write(t)
    e["body"], e["followup"], e["subject"], e["words"] = nb, nf, d["subject"], len(nb.split())
    changed.append(e["id"])

json.dump(payload, open(OUTP, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
items = payload["emails"]
json.dump({"messages": [{"id": e["id"], "subject": e["subject"], "body": e["body"]} for e in items]},
          open(W + "/hv-input.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump({"emails": [{k: e[k] for k in ("id", "name", "to", "subject", "body", "tier", "email_status", "planned")} for e in items]},
          open(W + "/gate-input.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
md = []
for n, e in enumerate(sorted(items, key=lambda x: x["planned"]), 1):
    md += ["### " + str(n) + ". " + e["name"] + " — " + e["title"] + ", " + e["firm"] + " (" + e["tier"] + ", priority " + e.get("priority", "") + ")", "",
           "- **To:** " + e["to"] + " (printed on " + e["email_source_url"] + ")",
           "- **Proposed send:** " + e["planned"] + " · **Hook:** \"" + e.get("hook", "")[:220] + "\"",
           "- **Subject:** " + e["subject"] + " · **Words:** " + str(e["words"]), "",
           "```", e["body"], "```", "", "Follow-up (+10 days, once):", "", "```", e["followup"], "```", ""]
open(W + "/st-md-body.md", "w", encoding="utf-8", newline=NL).write(NL.join(md))
print("patched", changed)
