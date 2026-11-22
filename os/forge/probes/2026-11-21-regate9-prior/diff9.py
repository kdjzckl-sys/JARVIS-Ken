"""Unified diffs, rg8 base -> live, for the four moved pinned files. Read-only on the repo.
Usage: py -3 -I -B diff9.py <repo> <base9dir>"""
import difflib, sys
from pathlib import Path

repo, b = Path(sys.argv[1]), Path(sys.argv[2])
pairs = [("bin/loops/guard.ps1", b / "bin__loops__guard.ps1.rg8"),
         ("os/forge/st-autosend/run.py", b / "os__forge__st-autosend__run.py.rg8"),
         ("os/forge/st-autosend/transport.py", b / "os__forge__st-autosend__transport.py.rg8"),
         ("bin/loops/agent-loop.ps1", b / "al.cat")]
for rel, base in pairs:
    old = base.read_bytes().decode("utf-8", "replace").splitlines()
    new = (repo / rel).read_bytes().decode("utf-8", "replace").splitlines()
    d = list(difflib.unified_diff(old, new, "rg8/" + rel, "live/" + rel, lineterm="", n=2))
    adds = sum(1 for x in d if x.startswith("+") and not x.startswith("+++"))
    dels = sum(1 for x in d if x.startswith("-") and not x.startswith("---"))
    out = b / (rel.replace("/", "__") + ".diff")
    out.write_text("\n".join(d) + "\n", encoding="utf-8")
    print(f"{rel}: +{adds} -{dels} -> {out.name}")
