"""Every backticked / fenced shell command in bin/agents/prompts/*.md through the live guard.
Prints the ones it denies, so a fleet regression is seen before the 05:00 runs, not after."""
import glob, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
repo = sys.argv[1]
GUARD = repo + "/bin/loops/guard.ps1"
cmds = {}
for f in glob.glob(repo + "/bin/agents/prompts/*.md"):
    t = open(f, encoding="utf-8", errors="replace").read()
    name = f.replace(chr(92), "/").split("/")[-1]
    for m in re.finditer(r"`((?:py|python3?|powershell|pwsh|node|git|npx|npm|uv)\s[^`\n]+)`", t):
        cmds.setdefault(m.group(1).strip(), name)
    for m in re.finditer(r"```(?:powershell|bash|ps1|sh)?\n(.*?)```", t, re.S):
        block = m.group(1).strip()
        if block:
            cmds.setdefault(block, name)


def run(item):
    cmd, src = item
    tool = "PowerShell" if ("$" in cmd or "Send-Agent" in cmd or cmd.startswith(".")) else "Bash"
    payload = json.dumps({"tool_name": tool, "tool_input": {"command": cmd}, "cwd": repo.replace("/", chr(92))})
    p = subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", GUARD],
                       input=payload, capture_output=True, text=True, timeout=90)
    return src, cmd, p.returncode, (p.stderr or "").strip()


with ThreadPoolExecutor(max_workers=10) as ex:
    res = list(ex.map(run, cmds.items()))
den = [r for r in res if r[2] != 0]
for src, cmd, rc, err in den:
    print(f"DENY {src}: {cmd[:110]!r}\n     {err[:180]}")
print(f"{len(res)} prompt commands, {len(den)} denied")
