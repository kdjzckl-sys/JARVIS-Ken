"""Small, logged edits to drafts/<id>.json. Every change is appended to the draft's `jarvis_edits`.

    py -3 fix.py show <id>                       # print subject + body
    py -3 fix.py subject <id> "<new subject>"
    py -3 fix.py replace <id> "<old text>" "<new text>"
"""
import json
import sys
from pathlib import Path

D = Path(__file__).resolve().parent / "drafts"
cmd, pid = sys.argv[1], sys.argv[2]
p = D / (pid + ".json")
d = json.loads(p.read_text(encoding="utf-8-sig"))
if cmd == "show":
    print(d.get("subject"))
    print(d.get("body"))
    sys.exit(0)
if cmd == "subject":
    d.setdefault("jarvis_edits", []).append("subject %r -> %r" % (d.get("subject"), sys.argv[3]))
    d["subject"] = sys.argv[3]
elif cmd == "replace":
    old, new = sys.argv[3], sys.argv[4]
    if old not in d["body"]:
        sys.exit("phrase not found in %s" % pid)
    d["body"] = d["body"].replace(old, new)
    d.setdefault("jarvis_edits", []).append("body %r -> %r" % (old, new))
else:
    sys.exit("unknown command")
p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
print("ok", pid)
