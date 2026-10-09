"""Write labels/<handle>.json from positional label rows (same order sheets.py printed).
usage (in a script): from mklabel import write; write(handle, platform, account_type, category, [[face,hook_type,hook_text,format,ost,ui,cta,notes], ...])"""
import json, os
S = os.path.dirname(os.path.abspath(__file__))
def write(handle, platform, account_type, category, rows):
    a = json.load(open(os.path.join(S, "raw", f"{platform}_{handle}.json"), encoding="utf-8"))
    vs = [v for v in a["videos"] if os.path.exists(os.path.join(S, "thumbs", f"{handle}_{v['id']}.img"))]
    assert len(vs) == len(rows), (handle, len(vs), len(rows))
    json.dump({"account_type": account_type, "category": category, "rows": {v["id"]: r for v, r in zip(vs, rows)}},
              open(os.path.join(S, "labels", f"{platform}_{handle}.json"), "w", encoding="utf-8"), ensure_ascii=False)
