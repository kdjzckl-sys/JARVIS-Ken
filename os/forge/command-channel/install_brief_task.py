"""STAGED installer for the 06:15 ET morning-brief build. Refuses without --install.

    python install_brief_task.py            # dry-run: print exactly what would be registered
    python install_brief_task.py --install  # register the Windows scheduled task (Kenneth's call)
    python install_brief_task.py --remove   # delete it

The task runs `cc.py brief build`: Class C, no model calls, no network, reads
existing artifacts and writes markdown + an Adaptive Card JSON to the state dir,
plus the day's ledger anchor. It does not deliver anything (the Teams proactive
sender doesn't exist yet).

Catch-up (ultron P1-3): the task is registered from an XML definition with
<StartWhenAvailable>true</StartWhenAvailable> ("run as soon as possible after a
scheduled start is missed"), because a box asleep at 06:15 otherwise skips the
day's brief, and SENT AS YOU is Gate 1's only detector. There is deliberately
NO <RandomDelay>: on this box RandomDelay has been seen to defeat the catch-up
start. The next brief's SENT AS YOU window starts at the previous brief, so a
late or skipped run still shows every action.

The XML's StartBoundary is LOCAL time. The installer refuses unless the box's
zone is US Eastern, so 06:15 local means 06:15 ET.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
TASK_NAME = "JARVIS-CommandChannel-MorningBrief"
START = "06:15"


def task_xml(python: str) -> str:
    cmd = escape(python)
    args = escape(f'-I -B "{HERE / "cc.py"}" brief build')
    return f"""<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>JARVIS command channel: Class C morning brief build (no model, no network).</Description>
  </RegistrationInfo>
  <Triggers>
    <CalendarTrigger>
      <StartBoundary>{time.strftime("%Y-%m-%d")}T{START}:00</StartBoundary>
      <Enabled>true</Enabled>
      <ScheduleByDay>
        <DaysInterval>1</DaysInterval>
      </ScheduleByDay>
    </CalendarTrigger>
  </Triggers>
  <Principals>
    <Principal id="Author">
      <LogonType>InteractiveToken</LogonType>
      <RunLevel>LeastPrivilege</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <StartWhenAvailable>true</StartWhenAvailable>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <ExecutionTimeLimit>PT15M</ExecutionTimeLimit>
    <Enabled>true</Enabled>
  </Settings>
  <Actions Context="Author">
    <Exec>
      <Command>{cmd}</Command>
      <Arguments>{args}</Arguments>
    </Exec>
  </Actions>
</Task>
"""


def command(xml_path: str) -> list[str]:
    return ["schtasks", "/Create", "/TN", TASK_NAME, "/XML", xml_path, "/F"]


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
    if a.remove:
        return subprocess.run(["schtasks", "/Delete", "/TN", TASK_NAME, "/F"]).returncode
    xml = task_xml(a.python)
    print("would register:" if not a.install else "registering:")
    print("  " + " ".join(command("<task.xml>")))
    print(xml)
    if not eastern_box():
        print(f"REFUSED: this box's zone is {time.tzname}, not US Eastern; {START} would not be 06:15 ET.")
        return 1
    if not a.install:
        print("dry-run only. Pass --install to register it. Nothing was scheduled.")
        return 0
    fd, path = tempfile.mkstemp(prefix="cc-brief-task-", suffix=".xml")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(xml.encode("utf-16"))          # schtasks /XML expects UTF-16 with a BOM
        return subprocess.run(command(path)).returncode
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass


if __name__ == "__main__":
    raise SystemExit(main())
