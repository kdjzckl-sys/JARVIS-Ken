"""route -- hand a brief to an OS seat, opening the seat if it isn't running.

Install at bin/agents/route.py (forge-owned, next to fleet.py, whose helpers it reuses).

    python bin/agents/route.py anvil os/career/proposals/2026-10-01-walls-anchor-bug.md
    python bin/agents/route.py auctus os/career/proposals/x.md --note "Kenneth wants this today"
    python bin/agents/route.py torque <brief> --dry-run

Exit codes:
    0  seat opened with the brief as its first instruction
    3  seat ALREADY OPEN: a running session can't be injected from outside Claude, so the caller
       (JARVIS, inside Claude) must deliver it with SendMessage to the printed name
    2  bad input (unknown OS, brief missing or outside the repo)
    4  RAM guard: not enough free memory for another seat (never auto --force)

Why it exists (2026-10-01): JARVIS could only relay to seats that were already running. With no
ANVIL or TORQUE session open, two briefs sat on disk until Kenneth opened the seats by hand.

What it does NOT do: change any permission, send anything external, or act on the brief. The seat
opens under its own walls (--settings os/<id>/walls.settings.json) and does the work there, with
Kenneth watching the tab. Terminal only by default (Kenneth, 2026-10-02); --app adds Remote Control.

Known gap (2026-10-02): a seat opened from INSIDE a Claude session inherits that session's
CLAUDE_CODE_CHILD_SESSION / messaging env, so it never registers as a peer and SendMessage can't
reach it later. It still opens and works the brief. Opened from a plain terminal, it registers.
"""
import argparse
import datetime as dt
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Installed: fleet.py sits next to this file. Staged (os/career/proposals/route): walk up to bin/agents.
for _d in [HERE] + list(HERE.parents):
    if (_d / "fleet.py").exists():
        sys.path.insert(0, str(_d))
        break
    if (_d / "bin" / "agents" / "fleet.py").exists():
        sys.path.insert(0, str(_d / "bin" / "agents"))
        break
import fleet  # noqa: E402

REPO = fleet.REPO
LOG = REPO / "bin" / "agents" / "route.log.jsonl"


def first_prompt(brief: str, note: str, sender: str) -> str:
    p = ("Routed to you by %s on Kenneth's instruction, %s. Read %s first, then work it inside your "
         "own walls. Your hard rules still hold (draft-only, nothing sends). If any part belongs to "
         "another OS or the kernel, say which and stop. Report what you did and what needs Kenneth."
         % (sender, dt.date.today().isoformat(), brief))
    if note:
        p += " Note from the sender: " + note
    # Windows Terminal treats ';' as a new-tab separator, so it must not reach wt.
    return p.replace(";", ",").replace('"', "'")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("os", help="OS id or codename: auctus/torque, forge/anvil, ...")
    ap.add_argument("brief", help="repo-relative path to the brief (.md)")
    ap.add_argument("--note", default="", help="one line of extra context")
    ap.add_argument("--from", dest="sender", default="JARVIS")
    ap.add_argument("--app", action="store_true", help="also expose the seat in the Claude app (Remote Control)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    r = fleet.resolve_os(a.os, fleet.roster())
    if not r or r["os"] == "kernel":
        print("Unknown OS %r." % a.os)
        return 2
    brief = (REPO / a.brief).resolve()
    if REPO not in brief.parents or not brief.is_file():
        print("Brief %s is missing or outside the repo." % a.brief)
        return 2
    rel = brief.relative_to(REPO).as_posix()
    name = r["codename"]
    if a.sender.upper() in (name.upper(), r["os"].upper()):
        print("%s can't route to itself. Do the work in this seat." % name)
        return 2
    agent = name.lower()
    wall = REPO / "os" / r["os"] / "walls.settings.json"
    if not (fleet.AGENTS_DIR / f"{agent}.md").exists() or not wall.exists():
        print("%s has no agent/walls yet -- run: python bin/agents/fleet.py --sync-os-ai" % name)
        return 2

    entry = {"ts": dt.datetime.now().isoformat(timespec="seconds"), "os": r["os"], "seat": name,
             "brief": rel, "note": a.note, "from": a.sender}

    if agent in fleet.open_sessions():
        peer = peer_name(agent)
        print("%s is ALREADY OPEN. Deliver from inside Claude: SendMessage to %s with the brief path %s."
              % (name, repr(peer) if peer else "it (not registered as a peer -- check ListAgents, else"
                 " Kenneth pastes the brief into its tab)", rel))
        entry["result"] = "open-use-sendmessage"
        _log(entry, a.dry_run)
        return 3

    fm = fleet.free_mb()
    if fm is not None and fleet.seat_room(fm) < 1:
        cp = fleet.commit_pct()
        print("RAM guard: %d MB free (needs %d, bin/agents/ram-floor.json), commit %s%% (refuses at %d%%). "
              "Close a tab or an app, then rerun." % (fm, fleet.ram_floor_mb(),
                                                      "?" if cp is None else cp, fleet.DEFER_COMMIT_PCT))
        entry["result"] = "ram-guard"
        _log(entry, a.dry_run)
        return 4

    cmd = ["claude", "--agent", agent, "--settings", str(wall), "--name", name]
    if a.app:
        cmd += ["--remote-control", name]
    cmd.append(first_prompt(rel, a.note, a.sender))
    if a.dry_run:
        print("would open %s with:\n  %s" % (name, " ".join(c if " " not in c else '"%s"' % c for c in cmd)))
        return 0
    wt = shutil.which("wt")
    if wt:
        subprocess.Popen([wt, "-w", fleet.WINDOW, "new-tab", "--title", name, "-d", str(REPO)] + cmd, **fleet.DETACH)
    else:
        subprocess.Popen(["cmd", "/c", "start", name, "/D", str(REPO)] + cmd, **fleet.DETACH)
    entry["result"] = "opened"
    _log(entry, False)
    print("Opened %s with %s as its first instruction. It is in the '%s' terminal window%s."
          % (name, rel, fleet.WINDOW, " and in the Claude app as " + name if a.app else ""))
    return 0


def peer_name(agent: str) -> str | None:
    """The SendMessage address of a running seat. `--name` does NOT set it; peers are
    addressed by the derived name in ~/.claude/sessions/<pid>.json."""
    for f in (Path.home() / ".claude" / "sessions").glob("*.json"):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if (d.get("agent") or "").lower() == agent and d.get("kind") == "interactive":
            return d.get("name")
    return None


def _log(entry: dict, dry: bool) -> None:
    if dry:
        return
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")


if __name__ == "__main__":
    sys.exit(main())
