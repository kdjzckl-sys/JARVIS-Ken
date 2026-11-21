"""Build conversational replacement bodies for drafts already sitting in SHU Outlook Drafts.

Kenneth 2026-11-21: "for the outreach system it should sound like a conversation rather than a pitch every time I email
them". The follow-up drafts saved before the rewrite (and the touch-2 board drafts) still carry the old pitch copy;
this rebuilds them from sequence.json for the same step, and takes hand-written first emails from a JSON file.
Writes followups/<date>-redraft.json for redraft.ps1 (which edits the drafts in place, never sends).

  py -3 -I os/auctus/outreach/redraft_build.py --date 2026-11-23 [--first followups/2026-11-23-first-convo.json]
"""
import argparse
import datetime as dt
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("followup", HERE / "followup.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--first")
    a = ap.parse_args()
    day = dt.date.fromisoformat(a.date)
    seq = json.loads((HERE / "sequence.json").read_text(encoding="utf-8"))
    desk = json.loads((HERE / "desk" / f"{day}.json").read_text(encoding="utf-8"))
    deals = {d["id"]: d for d in F.D.load_json(F.D.DEALS, {"deals": []})["deals"]}
    rows, batch = [], []
    for r in desk.get("emails", []):
        m = re.fullmatch(r"email-(\d)", r.get("step", ""))
        if not m or int(m.group(1)) < 2 or not (r.get("thread") or {}).get("entry_id") or not r.get("email"):
            continue
        step = int(m.group(1))
        sec = F.sector_for(r, seq, deals.get(r["id"]))
        body, share, why = F.choose(F.candidates(step, r, sec, seq, day), batch, [])
        if body is None:
            print(f"REFUSED {r['id']}: {why}")
            continue
        batch.append(body)
        rows.append({"lead": r["id"], "to": r["email"].lower(), "step": step, "kind": "reply", "body": body})
    if a.first:
        for d in json.loads((HERE / a.first).read_text(encoding="utf-8"))["drafts"]:
            rows.append({"lead": d["lead"], "to": d["to"].lower(), "step": 1, "kind": "new", "body": d["body"]})
    out = HERE / "followups" / f"{day}-redraft.json"
    out.write_text(json.dumps({"for": str(day), "footer_lines": seq["footer"]["lines"], "rows": rows}, indent=1,
                              ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(rows)} replacement bodies -> {out}")
    for x in rows:
        print(f"--- {x['lead']} (email {x['step']})\n{x['body']}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
