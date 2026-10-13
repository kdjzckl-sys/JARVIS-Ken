import json
W = "C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network"
items = json.load(open(W + "/st-final.json", encoding="utf-8"))
msgs, emails = [], []
for x in items:
    b = x["body"].replace("{DAYS}", "Tuesday 11/17 or Wednesday 11/18")
    msgs.append({"id": x["slug"], "subject": x["subject"], "body": b})
    emails.append({"id": x["slug"], "name": x["name"], "to": x["email"], "subject": x["subject"], "body": b,
                   "tier": x["tier"], "email_status": "verified", "planned": "2026-11-10"})
json.dump({"messages": msgs}, open(W + "/hv-test.json", "w", encoding="utf-8"), indent=1)
json.dump({"emails": emails}, open(W + "/gate-test.json", "w", encoding="utf-8"), indent=1)
print(len(msgs))
