"""Append one record (JSON on stdin) to st-w7a.json and rewrite it."""
import json, os, sys
p = r"C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/st-w7a.json"
arr = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
rec = json.loads(sys.stdin.read())
arr = [a for a in arr if a["email"] != rec["email"]] + [rec]
json.dump(arr, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print(len(arr), "records")
