"""Replace one person's restyle line in restyle/lines-*.json (JARVIS edit, logged in the row).
    py -3 setline.py <id> "<new line>" "<why>"
Then re-run: py -3 restyle.py build --closer desk && py -3 assemble.py"""
import glob
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
pid, line, why = sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ""
for p in sorted(glob.glob(str(HERE / "restyle" / "lines-*.json"))):
    rows = json.loads(Path(p).read_text(encoding="utf-8-sig"))
    for r in rows:
        if r["id"] == pid:
            r.setdefault("jarvis_edits", []).append({"from": r["line"], "why": why})
            r["line"] = line
            Path(p).write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
            print("set", pid, "in", Path(p).name)
            sys.exit(0)
print("NOT FOUND", pid)
sys.exit(1)
