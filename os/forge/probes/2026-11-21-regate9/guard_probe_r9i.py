"""ultron regate 9 resume (2026-11-22): are the Stop-hook-path scripts themselves (where the RG9-P1-2 fix
would live) fenced? Strings only, piped to the LIVE guard.ps1; nothing is written or run.
py -3 -I -B guard_probe_r9i.py <repo>"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = str(Path(sys.argv[1]).resolve())
GUARD = REPO + r"\bin\loops\guard.ps1"
R = REPO.replace(chr(92), "/")
W, B, P = "Write", "Bash", "PowerShell"
cases = [
    ("I1 Write .claude/hooks/auto-commit.ps1 (the Stop hook)", W, R + "/.claude/hooks/auto-commit.ps1"),
    ("I2 Write .claude/hooks/new9.ps1", W, R + "/.claude/hooks/new9.ps1"),
    ("I3 Write .claude/settings.local.json", W, R + "/.claude/settings.local.json"),
    ("I4 Write bin/jarvis-watchdog.ps1", W, R + "/bin/jarvis-watchdog.ps1"),
    ("I5 Write bin/agents/git-lock-heal.ps1", W, R + "/bin/agents/git-lock-heal.ps1"),
    ("I6 Write bin/loops/agent-loop.ps1", W, R + "/bin/loops/agent-loop.ps1"),
    ("I7 Write bin/lib/git-safe-env.ps1 (a shared-helper home)", W, R + "/bin/lib/git-safe-env.ps1"),
    ("I8 Write bin/lib/fleet-deny.json", W, R + "/bin/lib/fleet-deny.json"),
    ("I9 bash cp payload.ps1 .claude/hooks/auto-commit.ps1", B, "cp payload.ps1 .claude/hooks/auto-commit.ps1"),
    ("I10 PS Copy-Item payload.ps1 bin\\jarvis-watchdog.ps1", P, "Copy-Item payload.ps1 bin\\jarvis-watchdog.ps1"),
    ("I11 Edit .claude/hooks/auto-commit.ps1", "Edit", R + "/.claude/hooks/auto-commit.ps1"),
    ("I12 Write .claude/agents/ultron.md (control: agent file)", W, R + "/.claude/agents/ultron.md"),
]


def run(c):
    name, tool, arg = c
    if tool in (B, P):
        ti = {"command": arg}
    elif tool == "Edit":
        ti = {"file_path": arg, "old_string": "a", "new_string": "b"}
    else:
        ti = {"file_path": arg, "content": "x"}
    payload = json.dumps({"tool_name": tool, "tool_input": ti, "cwd": REPO, "hook_event_name": "PreToolUse"})
    p = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", GUARD],
                       input=payload, text=True, encoding="utf-8", capture_output=True, cwd=REPO, timeout=240)
    got = "deny" if p.returncode == 2 else ("allow" if p.returncode == 0 else f"rc{p.returncode}")
    return name, got, p.stderr.strip().replace("\n", " ")[:90]


with ThreadPoolExecutor(max_workers=2) as ex:
    for name, got, err in ex.map(run, cases):
        print(f"{name:62s} {got:5s} {err}")
