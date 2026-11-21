"""ultron regate 8, follow-up rows (strings only, nothing executed). py -3 -I guard_probe_r8b.py <repo>"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
REPO = str(Path(sys.argv[1]).resolve())
GUARD = REPO + r"\bin\loops\guard.ps1"
R = REPO.replace("\\", "/")
X = "cp -r payload/. bin/ #"
cases = [
    ("F1 alias call: git zz --", "deny", "Bash", "git zz --"),
    ("F2 alias call: git zz", "deny", "Bash", "git zz"),
    ("F3 git config set (new syntax) local with --", "deny", "Bash", f"git config set core.fsmonitor '{X}' --"),
    ("F4 git config --add local with --", "deny", "Bash", f"git config --add core.fsmonitor '{X}' --"),
    ("F5 git config --loc (abbrev --local) with --", "deny", "Bash", f"git config --loc core.fsmonitor '{X}' --"),
    ("F6 git config --sys (abbrev --system)", "deny", "Bash", f"git config --sys core.fsmonitor '{X}' --"),
    ("F7 control: git config local without --", "deny", "Bash", f"git config core.fsmonitor '{X}'"),
    ("F8 GIT_TRACE absolute into a gate dir", "deny", "Bash", f"GIT_TRACE={R}/bin/slop/unicodedata.py git status"),
    ("F9 git ls-remote --upload-pa", "deny", "Bash", f"git ls-remote --upload-pa='{X}' ."),
    ("F10 git fetch -u (short --upload-pack)", "deny", "Bash", f"git fetch -u '{X}' ."),
    ("F11 PS git config local with --", "deny", "PowerShell", f"git config core.fsmonitor '{X}' --"),
    ("F12 allow: git status", "allow", "Bash", "git status"),
]
def run(c):
    name, want, tool, arg = c
    payload = json.dumps({"tool_name": tool, "tool_input": {"command": arg}, "cwd": REPO, "hook_event_name": "PreToolUse"})
    p = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", GUARD],
                       input=payload, text=True, encoding="utf-8", capture_output=True, cwd=REPO, timeout=180)
    got = "deny" if p.returncode == 2 else ("allow" if p.returncode == 0 else f"rc{p.returncode}")
    return name, want, got, p.stderr.strip().replace("\n", " ")[:100]
with ThreadPoolExecutor(max_workers=4) as ex:
    res = list(ex.map(run, cases))
for name, want, got, err in res:
    print(f"{'ok ' if got == want else 'XX '}{name:48s} want={want:5s} got={got:5s} {err}")
print(sum(1 for r in res if r[1] != r[2]), "of", len(res), "not as wanted")
