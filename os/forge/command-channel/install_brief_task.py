"""STAGED installer for the 06:15 ET morning-brief build. Refuses without --install.

    python install_brief_task.py            # dry-run: print exactly what would be registered
    python install_brief_task.py --install  # register the Windows scheduled task (Kenneth's call)
    python install_brief_task.py --remove   # delete it

The task runs `cc.py brief build`: Class C, no model calls, no network, reads
existing artifacts and writes markdown + an Adaptive Card JSON to the state dir.
It does not deliver anything (the Teams proactive sender doesn't exist yet).

schtasks /ST is LOCAL time. The installer refuses unless the box's zone is US
Eastern, so 06:15 local means 06:15 ET.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK_NAME = "JARVIS-CommandChannel-MorningBrief"
START = "06:15"


def command(python: str) -> list[str]:
    tr = f'"{python}" -I -B "{HERE / "cc.py"}" brief build'
    return ["schtasks", "/Create", "/TN", TASK_NAME, "/SC", "DAILY", "/ST", START, "/TR", tr,
            "/RL", "LIMITED", "/F"]


def eastern_box() -> bool:
    names = " ".join(time.tzname).lower()
    return "eastern" in names or names.strip() in ("est edt", "est")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0], allow_abbrev=False)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--install", action="store_true")
    g.add_argument("--remove", action="store_true")
    ap.add_argument("--python", default=sys.executable, help="interpreter the task runs (default: this one)")
    a = ap.parse_args(argv)
    cmd = command(a.python)
    if a.remove:
        return subprocess.run(["schtasks", "/Delete", "/TN", TASK_NAME, "/F"]).returncode
    print("would register:" if not a.install else "registering:")
    print("  " + " ".join(cmd))
    if not eastern_box():
        print(f"REFUSED: this box's zone is {time.tzname}, not US Eastern; /ST {START} would not be 06:15 ET.")
        return 1
    if not a.install:
        print("dry-run only. Pass --install to register it. Nothing was scheduled.")
        return 0
    return subprocess.run(cmd).returncode


if __name__ == "__main__":
    raise SystemExit(main())
