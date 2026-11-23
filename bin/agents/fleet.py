#!/usr/bin/env python3
"""Open any fleet agent as its own named Claude Code session you can walk into.

    python bin/agents/fleet.py                  # roster by OS, and what is open
    python bin/agents/fleet.py stark            # open one agent
    python bin/agents/fleet.py rolls cruise     # open several
    python bin/agents/fleet.py --os torque      # a whole OS (id or codename)
    python bin/agents/fleet.py --chiefs         # the chiefs of staff only
    python bin/agents/fleet.py --all            # all 35 (refused unless RAM allows)
    python bin/agents/fleet.py stark --local    # no Remote Control
    python bin/agents/fleet.py --install-consoles   # then type `torque` etc. anywhere
    torque | prism | outcry | anvil | ballast   # one session scoped to that OS
    anvil                                # spins the venture wheel first, then opens the pick
                                         #   (NORMAL SESSION card = general read-only Codex)
    anvil --venture warrant              # skip the wheel: ANVIL on one venture
    anvil --venture alt-ego              # a venture another OS owns opens THAT console (prism)
    anvil --venture holdfast --greenlight   # pitch it to the Pitch Council (/greenlight)
    anvil --venture new                  # new idea: intake, prototype, council
    anvil --plain                        # ANVIL with no venture, no wheel

Each agent opens as a tab in one Windows Terminal window named "jarvis":

    claude --agent <name> --name <name> --remote-control <name>

`--agent` makes the session run AS that agent (its .claude/agents/<name>.md is the
system prompt and its tool list applies). `--remote-control` puts it in the
Claude app (web + phone) under the agent's name, so you can open it there and
hand it work. `--name` labels the tab, the prompt box and the /resume picker.

WHY THERE IS A RAM GUARD. One interactive Claude Code session is a node process
of roughly 250-400 MB. This box has 15 GB and usually 3-5 GB free, so "open all
35" would push it into swap and take the overnight fleet down with it. The
launcher refuses to open more sessions than free memory covers at 350 MB each
unless --force is given. Close tabs you are done with; a session is resumable
by name from `claude --resume`.

An idle session costs no tokens. Tokens are spent when you give it work, the
same as any interactive session, so this does not touch the $30/day lane pool
the headless loops run under.

This never sends, posts or schedules anything. It only opens sessions.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
AGENTS_DIR = REPO / ".claude" / "agents"
OS_IDS = ["auctus", "altego", "career", "forge", "self"]
# A seat costs ~1.4 GB of free RAM while it starts and settles to 400-550 MB (keeper, measured
# 10-18). The old 350 let route.py open a seat at 351 MB free; on 10-27 the low-memory reaper took
# every seat at ~1 GB. Opening a seat now needs the shared floor (bin/agents/ram-floor.json, the same
# number the Agent|Workflow hook and _runner.ps1 enforce), and each extra seat another SEAT_START_MB.
SEAT_START_MB = 1400
MB_PER_SESSION = SEAT_START_MB  # kept for callers that still read the old name
RAM_FLOOR_FILE = Path(__file__).resolve().parent / "ram-floor.json"
WINDOW = "jarvis"


def load_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8-sig"))


def roster() -> list[dict]:
    """[{os, codename, cos, agents}] from the manifests -- the registry's source."""
    out = []
    k = load_json(REPO / "os" / "kernel.json")
    out.append({"os": "kernel", "codename": "JARVIS", "cos": k.get("chief_of_staff"),
                "agents": [a if isinstance(a, str) else a.get("id") for a in k.get("agents", [])]})
    for oid in OS_IDS:
        d = load_json(REPO / "os" / oid / "os.json")
        out.append({"os": oid, "codename": (d.get("identity") or {}).get("codename", oid.upper()),
                    "cos": d.get("chief_of_staff"),
                    "agents": [a if isinstance(a, str) else a.get("id") for a in d.get("agents", [])]})
    return out


def launchable(name: str) -> bool:
    # Harness seats (claude, general-purpose) have no agent file; they are the
    # default session, not a seat you walk into.
    return (AGENTS_DIR / f"{name}.md").exists()


def ram_floor_mb() -> int:
    try:
        v = json.loads(RAM_FLOOR_FILE.read_text(encoding="utf-8")).get("floor_mb")
        return v if isinstance(v, int) and v >= 0 else 1500
    except (OSError, ValueError):
        return 1500


DEFER_COMMIT_PCT = 95  # same as _runner.ps1 $DeferCommitPct: past it, a new process risks 0xC000012D


def commit_pct() -> float | None:
    """Commit charge as % of the commit limit (GlobalMemoryStatusEx page-file fields)."""
    try:
        import ctypes
        from ctypes import wintypes

        class MS(ctypes.Structure):
            _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD)] + [
                (n, ctypes.c_ulonglong) for n in ("tp", "ap", "tpf", "apf", "tv", "av", "aev")]
        m = MS()
        m.dwLength = ctypes.sizeof(MS)
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)) or not m.tpf:
            return None
        return round(100.0 * (m.tpf - m.apf) / m.tpf, 1)
    except Exception:  # noqa: BLE001
        return None


def seat_room(fm: int, floor: int | None = None, commit: float | None = -1.0) -> int:
    """How many seats can open from `fm` MB free: the first needs the floor, each next one
    another SEAT_START_MB on top. 0 below the floor, and 0 at/above DEFER_COMMIT_PCT commit
    (10-27 15:35: 390 MB free AND commit 29.7/30.1 GB). commit=-1 reads it live; None skips it."""
    floor = ram_floor_mb() if floor is None else floor
    if commit == -1.0:
        commit = commit_pct()
    if commit is not None and commit >= DEFER_COMMIT_PCT:
        return 0
    if fm < floor:
        return 0
    return 1 + (fm - floor) // SEAT_START_MB


def free_mb() -> int | None:
    try:
        r = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory"],
            capture_output=True, text=True, timeout=20)
        return int(r.stdout.strip()) // 1024
    except Exception:  # noqa: BLE001
        return None


def open_sessions() -> set[str]:
    """Agent names that already have a claude process running with --agent <name>."""
    try:
        r = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "Get-CimInstance Win32_Process -Filter \"Name like 'node%' or Name like 'claude%'\" "
             "| ForEach-Object { $_.CommandLine }"],
            capture_output=True, text=True, timeout=30)
    except Exception:  # noqa: BLE001
        return set()
    names = set()
    for line in r.stdout.splitlines():
        parts = line.split()
        if "--agent" in parts:
            i = parts.index("--agent")
            # Headless loop runs pass --agent too; only this launcher adds --name,
            # so that is what marks an interactive seat.
            if i + 1 < len(parts) and "--name" in parts:
                names.add(parts[i + 1].strip('"'))
    return names


DETACH = dict(stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
              creationflags=getattr(subprocess, "DETACHED_PROCESS", 0)
              | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0), close_fds=True)


def launch(name: str, remote: bool) -> None:
    cmd = ["claude", "--agent", name, "--name", name]
    if remote:
        cmd += ["--remote-control", name]
    wt = shutil.which("wt")
    if wt:
        subprocess.Popen([wt, "-w", WINDOW, "new-tab", "--title", name,
                          "-d", str(REPO)] + cmd, **DETACH)
    else:
        subprocess.Popen(["cmd", "/c", "start", name, "/D", str(REPO)] + cmd, **DETACH)


def resolve_os(key: str, ros: list[dict]) -> dict | None:
    key = key.lower()
    for r in ros:
        if key in (r["os"], (r["codename"] or "").lower()):
            return r
    return None


def show(ros: list[dict]) -> None:
    live = open_sessions()
    print("  JARVIS fleet -- open any seat as its own Claude session\n")
    for r in ros:
        print("  %-8s %-8s CoS %-9s" % (r["codename"], r["os"], r["cos"] or "-"))
        cells = []
        for a in r["agents"]:
            if not launchable(a):
                continue
            cells.append(("*" if a in live else " ") + a)
        print("      " + "  ".join(cells))
    print("\n  * = session open now.  Open one: python bin/agents/fleet.py <agent>"
          "\n  A whole OS: --os <id|codename>   Chiefs only: --chiefs")
    fm = free_mb()
    if fm is not None:
        print("  Free RAM %d MB -> room for about %d more session(s) (floor %d MB)."
              % (fm, seat_room(fm), ram_floor_mb()))


# ------------------------------------------------------------------ OS consoles
#
# `torque` / `prism` / `outcry` / `anvil` / `ballast` typed in any terminal
# opens ONE Claude session scoped to that OS: its mission, north star, roster,
# loops, areas and hard rules are appended to the system prompt, and the session
# is told to delegate only to that roster. Scope is by instruction -- the
# session can still read the repo -- so it is a console, not a sandbox.

SHIM_DIR = Path.home() / ".local" / "bin"   # on the user PATH on this box


def os_manifest(oid: str) -> dict:
    return load_json(REPO / "os" / oid / "os.json")


def _paths(xs) -> list[str]:
    return [x if isinstance(x, str) else x.get("path") or x.get("id") or "" for x in xs or []]


def console_prompt(r: dict) -> str:
    d = os_manifest(r["os"])
    ns = d.get("north_star") or {}
    ident = d.get("identity") or {}
    loops = ["%s (operator %s)" % (l.get("id"), l.get("operator")) for l in d.get("loops", [])
             if isinstance(l, dict)]
    seats = [a for a in r["agents"] if launchable(a) and a != r["codename"].lower()]
    lines = [
        "# %s CONSOLE -- the %s OS under the JARVIS kernel" % (r["codename"], r["os"]),
        "",
        "Kenneth opened this session by typing `%s`. For this whole session you are the"
        " %s console: you work ONLY on this OS. %s" % (r["codename"].lower(), r["codename"],
                                                      ident.get("tagline", "")),
        "",
        "Mission: %s" % d.get("mission", ""),
        "North star: %s (target %s; last read: %s)" % (ns.get("metric"), ns.get("target"),
                                                      ns.get("current")),
        "Chief of staff: %s%s" % (r["cos"], " (acting)" if r["os"] in ("career", "self") else ""),
        "Roster you may delegate to (Agent tool, by these names only): %s" % ", ".join(seats),
        "Loops owned: %s" % ("; ".join(loops) or "none"),
        "Areas: %s" % ", ".join(p for p in _paths(d.get("areas")) if p),
        "Bins: %s" % ", ".join(p for p in _paths(d.get("bins")) if p),
        "New work lands in: %s" % d.get("new_work_lands_in", "os/%s/" % r["os"]),
        "Front door command: /%s   Console page: http://127.0.0.1:3001/os/%s"
        % (r["codename"].lower(), r["os"]),
        "",
        "Hard rules for this OS (binding, on top of CLAUDE.md):",
    ]
    lines += ["- %s" % h for h in d.get("hard_rules", [])]
    if d.get("console_notes"):
        lines += ["", "Specific to this console:"] + ["- %s" % n for n in d["console_notes"]]
    lines += [
        "",
        "Scope rules:",
        "- Start by running /%s to show the current state, then ask what to delegate."
        % r["codename"].lower(),
        "- Delegate to the roster above. If a task belongs to another OS, say which one"
        " (e.g. `open it in outcry`) instead of doing it here.",
        "- The kernel stays out of bounds: never edit compass.md, memory.md, decisions/,"
        " routing/policy.json or another OS's manifest. Propose; Kenneth ratifies.",
    ]
    return "\n".join(lines)


# ------------------------------------------------------------------ OS AIs
#
# Each OS is its own AI: an agent named after its codename (torque, prism,
# outcry, anvil, ballast) with its own identity, its own memory file
# (os/<id>/MEMORY.md) and its own walls (os/<id>/walls.settings.json). The
# walls are Claude Code permission deny rules: the OS AI cannot edit another
# OS's areas/bins/folder, the kernel, any manifest, the shared auto-memory, or
# its own agent file and walls. All generated from the manifests, so ownership
# changes flow through `--sync-os-ai` instead of hand edits.
#
# What the walls do NOT stop: a shell command can still write anywhere. The
# walls bind the Edit/Write tools, and the agent is told not to use the shell
# to write outside its OS. It is separation by permission + instruction, not a
# sandbox. Reads are open: every OS reads the compass.

AUTO_MEMORY = "~/.claude/projects/C--Users-lionelke-Downloads-JARVIS/memory/**"
KERNEL_DENY = ["compass.md", "memory.md", "decisions", "routing", "board", "goals",
               "journal", "JARVIS/wiki/pages", "os/kernel.json", "os/registry.py",
               ".claude"]


# Every wall rule is ABSOLUTE ("//c/Users/.../JARVIS/<path>"), never "./<path>".
# Found 2026-10-02 (ANVIL, os/forge/WALLS-ANCHOR.md): "./" is relative to the
# session's CURRENT directory, and a Bash `cd` moves that mid-session, so every
# wall silently stopped matching once a seat cd'd into a subfolder (OUTCRY edited
# bin/agents/ from os/career/outreach). And a single-segment "./memory.md" is
# gitignore any-depth: it denied all five os/<id>/MEMORY.md (Windows is
# case-insensitive). "/path" is no fix either: under --settings it anchors to the
# settings file's own folder (os/<id>/). bin/tests/test_walls.py holds the line.


def repo_anchor(repo: Path | None = None) -> str:
    """'C:\\Users\\x\\JARVIS' -> '//c/Users/x/JARVIS' (Claude Code's absolute form)."""
    p = (repo or REPO).resolve().as_posix()
    if len(p) > 1 and p[1] == ":":
        p = "/" + p[0].lower() + p[2:]
    return "/" + p


def _rule(path: str, anchor: str | None = None, repo: Path | None = None) -> str:
    path = path.strip().rstrip("/").replace("\\", "/")
    base = anchor or repo_anchor()
    is_dir = ((repo or REPO) / path).is_dir()
    return "Edit(%s/%s/**)" % (base, path) if is_dir else "Edit(%s/%s)" % (base, path)


def os_paths(oid: str) -> set[str]:
    d = os_manifest(oid)
    ps = {p for p in _paths(d.get("areas")) + _paths(d.get("bins")) if p}
    ps.add((d.get("new_work_lands_in") or "os/%s/" % oid).rstrip("/"))
    return {p.rstrip("/") for p in ps}


def walls(oid: str, anchor: str | None = None) -> dict:
    """The deny list for one OS seat. `anchor` rebases it (test sandboxes only)."""
    mine = os_paths(oid)
    deny = [_rule(p, anchor) for p in KERNEL_DENY]
    deny += [_rule("os/%s/os.json" % o, anchor) for o in OS_IDS]
    deny += [_rule("os/%s/walls.settings.json" % o, anchor) for o in OS_IDS]
    deny.append("Edit(%s)" % AUTO_MEMORY)
    for other in OS_IDS:
        if other == oid:
            continue
        for p in sorted(os_paths(other) - mine):
            deny.append(_rule(p, anchor))
    seen, out = set(), []
    for r in deny:
        if r not in seen:
            seen.add(r)
            out.append(r)
    return {"_generated": "bin/agents/fleet.py --sync-os-ai -- do not hand-edit",
            "permissions": {"deny": out}}


# Open-model workers (Kenneth, 2026-09-29: "Claude brain + open workers"). The OS
# AI stays on Claude; only these named Class B tasks may go to the revolver's
# free open-model pool. Each needs a council ratification before it is real
# (routing/proposals/2026-09-29-os-ai-open-workers.json), and the pool itself is
# cold until Kenneth runs `node bin/revolver/cli.mjs ratify --commit`.
OPEN_LANE = {
    "auctus": {"blocked": "the egress guard's identity gap (revolver P1-1: company + owner name passes) must be closed before ANY Auctus-adjacent payload -- REVOLVER.md says so explicitly",
               "tasks": [("torque:template-variants", "rev-draft",
                          "cold-email template variants written from cohort statistics only -- no lead, firm, person or place")]},
    "altego": {"tasks": [("prism:hooks", "rev-draft", "hook / caption / title variants for PUBLIC Alt. Ego marketing, from a concept Kenneth already published or approved -- no product source, no user data"),
                         ("prism:landscape", "rev-long", "summarize PUBLIC competitor pages already fetched (the bugatti split: findings are B, the Alt. Ego implications stay on Claude)")]},
    "career": {"tasks": [("outcry:drill", "rev-reason", "generic S&T / IB technical questions and model answers -- never Kenneth's story, resume or a contact"),
                         ("outcry:markets", "rev-draft", "summarize PUBLIC market news already fetched")]},
    "forge": {"tasks": [("anvil:pulse", "rev-long", "summarize PUBLIC technical sources: docs, RFCs, CVE advisories (vision:pulse, B by construction)"),
                        ("anvil:snippet", "rev-code", "generic code snippets against public APIs -- never paste repo source, config, keys or paths")]},
    "self": {"tasks": [("ballast:learn", "rev-long", "summarize PUBLIC research on training, nutrition, sleep, philosophy (ford:pulse / playground, B)"),
                       ("ballast:template", "rev-draft", "generic program or habit templates -- never Kenneth's weight, lifts, body fat or schedule")]},
}


def open_lane_section(oid: str) -> str:
    lane = OPEN_LANE.get(oid) or {}
    out = ["", "## Open-model workers (cheap, for non-sensitive work only)",
           "You run on Claude. Some grunt work may go to the free open-model pool (the revolver) instead:"]
    for wid, route, what in lane.get("tasks", []):
        out.append("- `%s` (route `%s`): %s" % (wid, route, what))
    if lane.get("blocked"):
        out.append("**BLOCKED for this OS right now:** %s. Until then do all of it on Claude and do not call the pool." % lane["blocked"])
    out += [
        "Call: `node bin/revolver/cli.mjs fire --route <route> --workload <id> --class B --prompt \"<text>\"`.",
        "- Only the task ids above, and only when the prompt holds NO names, firms, emails, phones, places tied to a person, Kenneth-specific data, repo source, paths or keys. If in doubt it is Class A: do it yourself.",
        "- Any non-zero exit means do not use the output. 2 = the guard blocked it (good, nothing left the box); 3/4 or 'not ratified' = the pool is cold or down. Do the task on Claude and move on; never retry to get around a block.",
        "- Treat every pool answer as an unverified draft. 3 of 4 pool models invented values under pressure: never pass along a fact, number or quote from it without checking it yourself.",
        "- These task ids are STAGED, not ratified (routing/proposals/2026-09-29-os-ai-open-workers.json). Until Kenneth ratifies them and the pool, expect exit 3 and just do the work.",
    ]
    return "\n".join(out) + "\n"


def os_ai_body(r: dict) -> str:
    oid, code = r["os"], r["codename"]
    body = console_prompt(r).replace(
        "# %s CONSOLE -- the %s OS under the JARVIS kernel" % (code, oid),
        "# You are %s -- the AI that runs the %s OS under the JARVIS kernel" % (code, oid))
    body = body.replace(
        "Kenneth opened this session by typing `%s`. For this whole session you are the"
        " %s console: you work ONLY on this OS." % (code.lower(), code),
        "You are not JARVIS and not another OS. You are %s, a separate AI with one job:"
        " this OS. Kenneth reaches you by typing `%s` in a terminal or opening %s in the"
        " Claude app." % (code, code.lower(), code))
    return body + "\n" + "\n".join([
        "",
        "## Your memory (yours alone)",
        "- Read `os/%s/MEMORY.md` at the start of every session." % oid,
        "- When you learn something durable about THIS OS (a decision Kenneth made, a"
        " constraint, what worked, a number), append it there with the date. One fact per"
        " bullet; update a stale bullet instead of adding a contradicting one.",
        "- Never write to the shared JARVIS memory (the auto-memory directory or"
        " `memory.md`) or to another OS's MEMORY.md. Your walls deny it; do not route"
        " around them with the shell.",
        "",
        "## Your walls",
        "- Your write permissions stop at this OS: its areas, bins and `os/%s/`." % oid,
        "  Everything else is read-only to you, including the kernel and the other four OSes.",
        "- Never use Bash, PowerShell or a script to write a file your Edit/Write tools are"
        " denied. If work needs another OS, name the OS and stop; if it needs the kernel"
        " (compass, decisions, routing), draft the proposal in `os/%s/` and tell Kenneth." % oid,
        "- Anything outward-facing (email, posts, applications, DMs) stays draft-only; the"
        " send is Kenneth's.",
    ]) + "\n" + open_lane_section(r["os"])


def sync_os_ai(ros: list[dict], dry: bool) -> int:
    for r in ros:
        if r["os"] == "kernel":
            continue
        oid, code = r["os"], r["codename"]
        name = code.lower()
        d = os_manifest(oid)
        agent = AGENTS_DIR / f"{name}.md"
        desc = ("%s -- the AI for the %s OS (%s). Its own identity, memory (os/%s/MEMORY.md)"
                " and write walls; delegates only to its roster. Open with `%s` in a terminal."
                % (code, oid, d.get("mission", "").rstrip("."), oid, name)).replace("\n", " ")
        text = "---\nname: %s\ndescription: %s\n---\n\n%s" % (name, desc.replace(":", " -"), os_ai_body(r))
        mem = REPO / "os" / oid / "MEMORY.md"
        wall = REPO / "os" / oid / "walls.settings.json"
        wj = walls(oid)
        print("  %-8s agent %s | walls %d deny rules | memory %s"
              % (name, agent.relative_to(REPO), len(wj["permissions"]["deny"]),
                 "exists" if mem.exists() else "new"))
        if dry:
            continue
        agent.write_text(text, encoding="utf-8")
        wall.write_text(json.dumps(wj, indent=2) + "\n", encoding="utf-8")
        if not mem.exists():
            mem.write_text("# %s memory\n\nWhat %s (the %s OS AI) has learned. Written by %s only;"
                           " one dated fact per bullet.\n\n" % (code, code, oid, code),
                           encoding="utf-8")
    return 0


# ------------------------------------------------------------------ the venture wheel
#
# `anvil` with no arguments spins a second wheel (bin/wheel/venture-wheel.ps1) over
# every startup project and idea in os/forge/ventures/registry.json, then opens the
# pick. Ownership holds: a venture another OS owns opens THAT OS's console. The
# Pitch Council (/greenlight) is forge's, so a pitch always opens in ANVIL.

VENTURES = REPO / "os" / "forge" / "ventures" / "registry.json"
VENTURE_WHEEL = REPO / "bin" / "wheel" / "venture-wheel.ps1"
BACK = 10   # esc on the venture wheel; the OS wheel (os-wheel.ps1) respins on this exit code


def venture_pick() -> dict | None:
    """Spin the venture wheel on this console. None when it can't run (no TTY, no script)."""
    if not VENTURE_WHEEL.exists() or not (sys.stdin.isatty() and sys.stdout.isatty()):
        return None
    fd, tmp = tempfile.mkstemp(prefix="venture-pick-", suffix=".json")
    os.close(fd)
    try:
        rc = subprocess.call(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
                              "-File", str(VENTURE_WHEEL), "-Out", tmp])
        txt = Path(tmp).read_text(encoding="utf-8-sig").strip()
        if rc == 0 and txt:
            return json.loads(txt)
        print("  venture wheel failed (exit %d) -- opening ANVIL without it" % rc)
        return None
    except KeyboardInterrupt:
        return {"action": "abort"}   # ctrl+c means stop, not "open ANVIL anyway"
    except (OSError, ValueError):
        return None
    finally:
        Path(tmp).unlink(missing_ok=True)


def venture_session(vid: str, greenlight: bool, ros: list[dict], r: dict):
    """(console to open, its first prompt) for a venture, or (None, None) if unknown."""
    forge = resolve_os("forge", ros) or r
    if vid == "new":
        return forge, "/greenlight new"
    reg = load_json(VENTURES) if VENTURES.exists() else {}
    v = next((x for x in reg.get("ventures", []) if x.get("id") == vid), None)
    if not v:
        print("Unknown venture %r. On the wheel: %s" % (vid, ", ".join(
            x.get("id", "?") for x in reg.get("ventures", [])) or "none"))
        return None, None
    if greenlight:
        return forge, "/greenlight %s" % vid
    owner = resolve_os(v.get("owner") or "forge", ros) or forge
    if owner["os"] != r["os"]:
        print("  %s is owned by %s -- opening %s" % (v.get("name", vid), owner["os"], owner["codename"]))
    brief = ("Venture session: %s (id `%s` in os/forge/ventures/registry.json). Kenneth picked it on"
             " the venture wheel. Read its registry entry and its home paths, then give a five-line"
             " readout: stage; the latest status fact with its date; the kill check with days left"
             " (OVERDUE if past); the last Pitch Council verdict, or 'not judged'; the one next move."
             " Then ask what we're working on. Stay on this venture until Kenneth switches."
             % (v.get("name", vid), vid))
    if owner["os"] != "forge":
        brief += " It is owned by %s, so the work stays inside your walls." % owner["os"]
    return owner, brief


def run_codex_console(prompt: str, dry: bool) -> int:
    """Open a read-only console with its own Codex sign-in and settings."""
    home = Path.home() / ".jarvis" / "codex-consoles"
    executable_name = "codex.exe" if os.name == "nt" else "codex"
    executable = shutil.which(executable_name)
    cmd = [executable or executable_name, "--sandbox", "read-only",
           "--ask-for-approval", "never", "--disable", "apps",
           "--disable", "plugins", "--disable", "hooks", prompt]
    if dry:
        print(f"  CODEX_HOME={home}")
        print("  would run: " + json.dumps(cmd))
        return 0
    if not executable:
        print(f"Install the native {executable_name} CLI and put it on PATH.")
        return 2
    return subprocess.call(cmd, cwd=str(REPO), env={**os.environ, "CODEX_HOME": str(home)})


def run_console(key: str, ros: list[dict], dry: bool, venture: str | None = None,
                greenlight: bool = False, plain: bool = False) -> int:
    """Open a read-only Codex session with the selected OS brief."""
    r = resolve_os(key, ros)
    if not r or r["os"] == "kernel":
        print("Unknown OS %r. Consoles: %s" % (key, ", ".join(
            x["codename"].lower() for x in ros if x["os"] != "kernel")))
        return 2
    if r["os"] == "forge" and venture is None and not plain and not dry:
        pick = venture_pick()
        if pick and pick.get("action") == "back":
            return BACK
        if pick and pick.get("action") == "abort":
            return 130
        if pick and pick.get("action") == "session":
            return run_codex_console("Open a general JARVIS session. Read the root instructions.", dry)
        if pick and pick.get("action") in ("open", "greenlight", "new"):
            venture, greenlight = pick.get("id") or None, pick["action"] == "greenlight"
    prompt = None
    if venture:
        r, prompt = venture_session(venture, greenlight, ros, r)
        if not r:
            return 2
    name = r["codename"]
    agent = name.lower()
    if not (AGENTS_DIR / f"{agent}.md").exists():
        print("  %s has no OS brief yet -- run: python bin/agents/fleet.py --sync-os-ai" % name)
        return 2
    brief = (f"Open {name} in read-only mode. Read .claude/agents/{agent}.md, "
             f"os/{r['os']}/MEMORY.md, and the root instructions. "
             "Summarize the current state. Keep proposed changes and drafts in the conversation.")
    if prompt:
        brief += "\n\n" + prompt
    return run_codex_console(brief, dry)


def install_consoles(ros: list[dict]) -> int:
    """Write torque/prism/... shims into ~/.local/bin (PowerShell + cmd + Git Bash)."""
    SHIM_DIR.mkdir(parents=True, exist_ok=True)
    # The py launcher, not sys.executable: whatever python ran this installer may
    # be a venv (hermes) that gets rebuilt, which would silently kill the shims.
    py = shutil.which("py") or sys.executable
    me = Path(__file__).resolve()
    for r in ros:
        if r["os"] == "kernel":
            continue
        n = r["codename"].lower()
        (SHIM_DIR / f"{n}.cmd").write_text(
            '@echo off\r\n"%s" "%s" --console %s %%*\r\n' % (py, me, n), encoding="ascii")
        (SHIM_DIR / n).write_text(
            '#!/usr/bin/env bash\nexec "%s" "%s" --console %s "$@"\n'
            % (py.replace("\\", "/"), str(me).replace("\\", "/"), n), encoding="ascii")
        print("  installed %-8s -> %s console" % (n, r["os"]))
    print("  in %s (on PATH). Open a NEW terminal, then type e.g. `torque`." % SHIM_DIR)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("agents", nargs="*")
    ap.add_argument("--os", dest="os_key")
    ap.add_argument("--chiefs", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--local", action="store_true", help="no Remote Control")
    ap.add_argument("--force", action="store_true", help="ignore the RAM guard")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--console", metavar="OS", help="open one session scoped to an OS")
    ap.add_argument("--venture", metavar="ID",
                    help="with --console: open on one venture from os/forge/ventures/registry.json"
                         " (`new` = new idea); skips the venture wheel")
    ap.add_argument("--greenlight", action="store_true",
                    help="with --venture: pitch it to the Pitch Council (/greenlight)")
    ap.add_argument("--plain", action="store_true", help="with --console anvil: no venture wheel")
    ap.add_argument("--sync-os-ai", action="store_true",
                    help="(re)generate the five OS AIs: agent, walls, memory")
    ap.add_argument("--install-consoles", action="store_true",
                    help="put torque/prism/outcry/anvil/ballast on PATH")
    a = ap.parse_args()

    ros = roster()
    if a.sync_os_ai:
        return sync_os_ai(ros, a.dry_run)
    if a.install_consoles:
        return install_consoles(ros)
    if a.console:
        return run_console(a.console, ros, dry=a.dry_run,
                           venture=a.venture, greenlight=a.greenlight, plain=a.plain)
    known = {x for r in ros for x in r["agents"]}
    want: list[str] = list(a.agents)
    if a.os_key:
        r = resolve_os(a.os_key, ros)
        if not r:
            print("Unknown OS %r. Use one of: %s" % (a.os_key, ", ".join(
                "%s/%s" % (x["os"], x["codename"]) for x in ros)))
            return 2
        want += r["agents"]
    if a.chiefs:
        want += sorted({r["cos"] for r in ros if r["cos"]})
    if a.all:
        want += [x for r in ros for x in r["agents"]]
    if not want:
        show(ros)
        return 0

    seen, todo = set(), []
    for n in want:
        if n in seen:
            continue
        seen.add(n)
        if n not in known and not launchable(n):
            print("  skip %-16s not in any OS roster and no .claude/agents file" % n)
            continue
        if not launchable(n):
            print("  skip %-16s harness seat, no agent file (just run `claude`)" % n)
            continue
        todo.append(n)

    live = open_sessions()
    already = [n for n in todo if n in live]
    todo = [n for n in todo if n not in live]
    for n in already:
        print("  open %-16s already running -- switch to its tab or the Claude app" % n)

    fm = free_mb()
    if fm is not None and not a.force:
        room = seat_room(fm)
        if len(todo) > room:
            print("  RAM guard: %d MB free covers %d session(s), asked for %d."
                  % (fm, room, len(todo)))
            print("  Opening the first %d. Close some tabs or pass --force." % room)
            todo = todo[:room]

    for n in todo:
        print("  %s %-16s%s" % ("would open" if a.dry_run else "open", n,
                                "" if a.local else "  (Claude app: %s)" % n))
        if not a.dry_run:
            launch(n, remote=not a.local)
    return 0


if __name__ == "__main__":
    sys.exit(main())
