"""Print the next chunk of not-yet-loaded drafts as compact JSON for the browser queue, plus an integrity line.

    py -3 areas/network/outbox/2026-11-09-shu-redraft/chunk.py <start> <n>
    py -3 areas/network/outbox/2026-11-09-shu-redraft/chunk.py --mark id1,id2,...   # append saved ids to loaded.jsonl
"""
import json
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
plan = json.loads((HERE / "load-plan.json").read_text(encoding="utf-8"))["drafts"]
loaded_path = HERE / "loaded.jsonl"
loaded = set()
if loaded_path.exists():
    for line in loaded_path.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
            if r.get("saved"):
                loaded.add(r["id"])
        except Exception:
            pass

if sys.argv[1] == "--mark":
    with loaded_path.open("a", encoding="utf-8") as f:
        for pid in [x for x in sys.argv[2].split(",") if x]:
            f.write(json.dumps({"id": pid, "saved": True, "at": datetime.now().isoformat(timespec="seconds"),
                                "via": "outlook deeplink compose + Draft saved"}) + "\n")
    print("marked", len([x for x in sys.argv[2].split(",") if x]))
    sys.exit(0)

start, n = int(sys.argv[1]), int(sys.argv[2])
kind = sys.argv[3] if len(sys.argv) > 3 else None
queued_path = HERE / "queued.txt"  # ids already handed to the browser queue (one per line)
queued = set(queued_path.read_text(encoding="utf-8").split()) if queued_path.exists() else set()
todo = [d for d in plan if d["id"] not in loaded and d["id"] not in queued and (kind is None or d["kind"] == kind)]
if "--record" in sys.argv:
    with queued_path.open("a", encoding="utf-8") as f:
        for d in todo[start:start + n]:
            f.write(d["id"] + "\n")
part = todo[start:start + n]
out = [{"id": d["id"], "to": d["to"], "subject": d["subject"], "body": d["body"]} for d in part]
print(json.dumps(out, ensure_ascii=True, separators=(",", ":")))
print("CHECK count=%d bodychars=%d remaining_after=%d" % (len(out), sum(len(d["body"]) for d in part), max(0, len(todo) - start - n)))
