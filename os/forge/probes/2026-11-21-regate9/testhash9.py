"""Hash the four suite files and show the last commits that touched them (read-only).
py -3 -I -B testhash9.py <repo>"""
import hashlib, subprocess, sys
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
d = repo / "os" / "forge" / "st-autosend"
names = ["test_regate8.py", "test_regate7.py", "test_regate6_origin.py", "test_st_autosend.py"]
for n in names:
    p = d / n
    print(f"{n:26s} sha256 {hashlib.sha256(p.read_bytes()).hexdigest()[:16]}")
rel = [f"os/forge/st-autosend/{n}" for n in names]
out = subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", str(repo), "log", "-4", "--format=%h %ad %s",
                      "--date=format:%m-%d %H:%M", "--", *rel], capture_output=True, text=True).stdout
print("last commits touching them:\n" + out)
st = subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", str(repo), "diff", "--stat", "HEAD", "--", *rel],
                    capture_output=True, text=True).stdout
print("working tree vs HEAD:", st.strip() or "identical")
