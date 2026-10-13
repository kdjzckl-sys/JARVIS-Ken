"""Compact labelling for accounts with a uniform look: one TSV line per post, in sheets.py order.
Line = hook_type <TAB> hook_text [<TAB> key=value ...]. Keys override the account defaults:
  face, fmt, ost, ui, cta, scr, proof, niche, note, founder   (booleans: true/false/null)
usage: py -I tsv2label.py labels_in/<platform>_<handle>.tsv '<defaults json>'
defaults json: {"account_type":..,"audience":..,"category":..,"face":true,"fmt":"talking_head","ost":true,"ui":false,
                "cta":"none","scr":false,"proof":false,"niche":false,"founder":null}
Writes labels_in/<platform>_<handle>.json in the row format mklabel.py expects."""
import json, os, sys
B = {"true": True, "false": False, "null": None}
tsv, d = sys.argv[1], json.loads(sys.argv[2])
rows = []
for line in open(tsv, encoding="utf-8"):
    line = line.rstrip("\n")
    if not line.strip(): continue
    parts = line.split("\t")
    o = dict(d); o["note"] = ""
    for kv in parts[2:]:
        k, v = kv.split("=", 1)
        o[k] = B.get(v, v) if k != "note" else v
    r = [o["face"], parts[0], parts[1], o["fmt"], o["ost"], o["ui"], o["cta"], o["scr"], o["proof"], o["niche"], o["note"]]
    if o.get("founder") is not None: r.append(o["founder"])
    rows.append(r)
out = tsv[:-4] + ".json"
json.dump({"account_type": d["account_type"], "audience": d["audience"], "category": d["category"], "rows": rows},
          open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(out, len(rows), "rows")
