"""Print restyled bodies (plus hook, evidence head and agent note) for the given ids.  py -3 show.py id1 id2 ..."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for i in sys.argv[1:]:
    p = HERE / "drafts" / (i + ".json")
    if not p.exists():
        print("NO FILE", i)
        continue
    d = json.loads(p.read_text(encoding="utf-8-sig"))
    print("=" * 70)
    print(i, "|", d.get("firm"), "|", d.get("seat"), "| skip" if d.get("skip") else "")
    print("SUBJ:", d.get("subject"))
    print(d.get("body"))
    print("-- hook:", d.get("hook"))
    print("-- evidence:", (d.get("evidence") or "")[:260])
    if d.get("line_note"):
        print("-- NOTE:", d["line_note"])
