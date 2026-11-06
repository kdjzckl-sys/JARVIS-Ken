p = "C:/Users/lionelke/Downloads/JARVIS/goals/auctus-content-quality.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
note = open(
    "C:/Users/lionelke/Downloads/JARVIS/runtime/tmp-note.txt", encoding="utf-8"
).read().rstrip(chr(10))

# locate the checklist line, insert note + blank line after the blank line following it
idx = next(i for i, l in enumerate(lines) if l.startswith("- [x] A post at"))
assert lines[idx + 1].strip() == "", repr(lines[idx + 1])
assert "2026-11-04" in lines[idx + 2], lines[idx + 2][:80]
lines[idx + 2 : idx + 2] = [note, ""]
open(p, "w", encoding="utf-8").write(chr(10).join(lines))
print("inserted at line", idx + 3, "| total lines now", len(lines))
