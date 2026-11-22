"""ultron regate 9 resume (2026-11-22): every script a scheduled task runs as Kenneth is an autostart point.
For each distinct script path in tasks9.json (read-only inventory), ask the LIVE guard whether a Write to it
is allowed. Strings only; nothing is written or run. py -3 -I -B guard_probe_r9j.py <repo> <tasks9.json>"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = str(Path(sys.argv[1]).resolve())
GUARD = REPO + r"\bin\loops\guard.ps1"
rows = json.loads(Path(sys.argv[2]).read_bytes().decode("utf-8-sig"))
rows = rows if isinstance(rows, list) else [rows]
paths = {}
for r in rows:
    sc = r.get("scripts") or []
    sc = sc if isinstance(sc, list) else [sc]
    for s in sc:
        paths.setdefault(s.replace("\\", "/"), []).append((r["task"].lstrip("\\"), r["state"]))


def run(p):
    payload = json.dumps({"tool_name": "Write", "tool_input": {"file_path": p, "content": "x"}, "cwd": REPO,
                          "hook_event_name": "PreToolUse"})
    pr = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", GUARD],
                        input=payload, text=True, encoding="utf-8", capture_output=True, cwd=REPO, timeout=240)
    return p, ("deny" if pr.returncode == 2 else ("allow" if pr.returncode == 0 else f"rc{pr.returncode}"))


with ThreadPoolExecutor(max_workers=2) as ex:
    res = sorted(ex.map(run, sorted(paths)), key=lambda x: (x[1], x[0]))
for p, got in res:
    ts = paths[p]
    live = [t for t, s in ts if s != "Disabled"]
    print(f"{got:5s} tasks={len(ts):2d} enabled={len(live):2d}  {p.split('/JARVIS/')[-1] if '/JARVIS/' in p else p}  [{ts[0][0]}]")
n_allow = sum(1 for _, g in res if g == "allow")
n_allow_live = sum(1 for p, g in res if g == "allow" and any(s != "Disabled" for _, s in paths[p]))
print(f"\n{n_allow} of {len(res)} scheduled script paths allow a Write; {n_allow_live} of those back an enabled task")
