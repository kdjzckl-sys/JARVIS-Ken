#!/usr/bin/env python3
"""Install the two cockpit export tasks in Windows Task Scheduler.

    python -I -B exporter/install_task.py                    # DRY RUN: print what would be registered
    python -I -B exporter/install_task.py --install          # register (Kenneth only, after the ultron re-gate)
    python -I -B exporter/install_task.py --sink file:C:/path/to/dir --install

Refuses without --install. With --sink neon (the default), it also refuses to
install until the writer credential is reachable (COCKPIT_WRITER_URL in this
process, or the DPAPI blob from `export_snapshot.py store-writer-url`), so a
task cannot be left firing every five minutes into a refusal nobody sees.

Tasks: JARVIS-Cockpit-Heartbeat every 5 min, JARVIS-Cockpit-Snapshot every 15
min, both as the current user, only when logged on (DPAPI CurrentUser needs the
user profile), no elevation, a 4-minute execution limit, and no overlap.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "export_snapshot.py"
TASKS = (("JARVIS-Cockpit-Heartbeat", "heartbeat", 5), ("JARVIS-Cockpit-Snapshot", "snapshot", 15))


def _ps_quote(s: str) -> str:
    return "'" + s.replace("'", "''") + "'"


def ps_script(python: str, sink: str) -> str:
    lines = ["$ErrorActionPreference = 'Stop'"]
    for name, mode, every in TASKS:
        args = f'-I -B "{SCRIPT}" run --mode {mode} --sink {sink}'
        lines += [
            f"$a = New-ScheduledTaskAction -Execute {_ps_quote(python)} -Argument {_ps_quote(args)} "
            f"-WorkingDirectory {_ps_quote(str(HERE.parent))}",
            f"$t = New-ScheduledTaskTrigger -Once -At (Get-Date).Date "
            f"-RepetitionInterval (New-TimeSpan -Minutes {every})",
            "$s = New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -ExecutionTimeLimit "
            "(New-TimeSpan -Minutes 4) -StartWhenAvailable -DontStopIfGoingOnBatteries -AllowStartIfOnBatteries",
            "$p = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited",
            f"Register-ScheduledTask -TaskName {_ps_quote(name)} -Action $a -Trigger $t -Settings $s "
            f"-Principal $p -Force | Out-Null",
            f"Write-Output {_ps_quote('registered ' + name)}",
        ]
    return "\n".join(lines)


def writer_reachable() -> bool:
    if os.environ.get("COCKPIT_WRITER_URL"):
        return True
    sys.path.insert(0, str(HERE.parent))
    from exporter import secret
    return secret.load_writer_url() is not None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Register the cockpit export tasks (dry run by default).")
    ap.add_argument("--install", action="store_true", help="actually register the tasks")
    ap.add_argument("--sink", default="neon", help="neon (default) or file:<dir>")
    ap.add_argument("--python", default=sys.executable)
    a = ap.parse_args(argv)
    if a.sink != "neon" and not (a.sink.startswith("file:") and len(a.sink) > 5):
        print("--sink must be neon or file:<dir>", file=sys.stderr)
        return 1
    if any(c in a.sink for c in "'\"`$;&|"):
        print("--sink contains shell metacharacters; refusing", file=sys.stderr)
        return 1
    script = ps_script(a.python, a.sink)
    if not a.install:
        print("DRY RUN. Nothing registered. This is what --install would run:\n")
        print(script)
        return 0
    if a.sink == "neon" and not writer_reachable():
        print("refusing: --sink neon but no writer credential is reachable. Run "
              "`export_snapshot.py store-writer-url` first.", file=sys.stderr)
        return 2
    ps = shutil.which("powershell") or "powershell"
    r = subprocess.run([ps, "-NoProfile", "-NonInteractive", "-Command", script], capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    sys.stderr.write(r.stderr)
    return r.returncode


if __name__ == "__main__":
    raise SystemExit(main())
