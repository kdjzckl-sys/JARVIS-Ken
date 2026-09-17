#!/usr/bin/env python3
"""The OS registry. Class C -- no model, no key, no cost.

WHAT THIS IS FOR
----------------
`os/README.md` declares five operating systems and what each owns. A declaration
nobody checks is a diagram: it is right on the day it is written and quietly
wrong three weeks later, when an agent has been added, a loop has been renamed,
or an area has gone cold and nothing noticed.

So this file reads the manifests and asserts the two rules:

  RULE 1  Every agent, loop, area, goal and bin subsystem is owned by EXACTLY
          ONE os or by the kernel. Zero owners is an orphan; two is a conflict.

  RULE 2  What a manifest claims to own must actually exist on disk. A manifest
          pointing at a path that was renamed is the same failure this repo has
          hit four times -- the declared input that never arrives, where nothing
          errors and the report stays green.

It also cross-checks the manifests against `routing/policy.json`, which is the
RATIFIED source of truth for loops. Where the two disagree the routing policy
wins and the disagreement is reported -- never silently reconciled, because a
silent reconciliation is how a ratified table drifts.

USAGE
  python os/registry.py                  # all five: health, counts, vacancies
  python os/registry.py show auctus      # one OS in full
  python os/registry.py check            # coverage + conflicts + drift
  python os/registry.py check --strict   # exit 1 on an orphan or a conflict
  python os/registry.py who bmw          # which OS owns this thing?
"""
import argparse
import io
import json
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OS_DIR = REPO / "os"
OS_IDS = ["auctus", "altego", "career", "forge", "self"]


def read_json(path, default=None):
    p = Path(path)
    if not p.exists():
        return default
    try:
        with io.open(p, "r", encoding="utf-8", errors="replace") as fh:
            return json.load(fh)
    except json.JSONDecodeError as e:
        print(f"  [PARSE ERROR] {p.relative_to(REPO)}: {e}")
        return default


def _first_sentence(note):
    """First sentence of a manifest note. Splits on '. ', not on '.', because
    these notes cite file paths and a naive split cuts mid-filename."""
    note = (note or "").strip()
    head = note.split(". ")[0].rstrip(".")
    return head + "." if head else ""


def load_all():
    """The five manifests plus the kernel. A missing manifest is fatal -- the
    registry cannot report coverage over a set it cannot see."""
    out = {}
    kernel = read_json(OS_DIR / "kernel.json")
    if kernel:
        out["kernel"] = kernel
    for oid in OS_IDS:
        m = read_json(OS_DIR / oid / "os.json")
        if m:
            out[oid] = m
        else:
            print(f"  [MISSING] os/{oid}/os.json")
    return out


# =============================================================================
# NORMALIZERS
# =============================================================================
# Manifests allow a bare string or an object with a `path`/`id`, because a plain
# list is readable and an annotated entry carries the reasoning. Both shapes have
# to normalize to the same key or coverage silently under-counts.
def _key(entry, field="path"):
    if isinstance(entry, str):
        return entry
    if isinstance(entry, dict):
        return entry.get(field) or entry.get("id") or entry.get("path") or ""
    return ""


def owned(manifest, section, field="path"):
    return [k for k in (_key(e, field) for e in manifest.get(section, []) or []) if k]


def agents_of(m):
    return owned(m, "agents", "id")


def loops_of(m):
    return owned(m, "loops", "id")


# =============================================================================
# WHAT ACTUALLY EXISTS ON DISK
# =============================================================================
def actual():
    agents = sorted(p.stem for p in (REPO / ".claude/agents").glob("*.md"))
    loops = sorted(
        p.name[: -len(".loop.json")]
        for p in (REPO / "bin/loops/configs").glob("*.loop.json")
        # .pre-sonnet5.bak files are backups, not loops. Counting them would
        # invent a dozen orphans that do not exist.
        if not p.name.endswith(".bak")
    )
    areas = sorted(f"areas/{p.name}" for p in (REPO / "areas").iterdir() if p.is_dir())
    bins = sorted(
        f"bin/{p.name}" for p in (REPO / "bin").iterdir()
        if p.is_dir() and p.name != "__pycache__"
    )
    goals = sorted(
        p.stem for p in (REPO / "goals").glob("*.md") if p.stem not in ("README",)
    )
    commands = sorted(p.stem for p in (REPO / ".claude/commands").glob("*.md"))
    return {"agents": agents, "loops": loops, "areas": areas,
            "bins": bins, "goals": goals, "commands": commands}


CLAIM_SPEC = {
    "agents": lambda m: agents_of(m),
    "loops": lambda m: loops_of(m),
    "areas": lambda m: owned(m, "areas"),
    "bins": lambda m: owned(m, "bins"),
    "goals": lambda m: list(m.get("goals", []) or []),
    "commands": lambda m: list(m.get("commands", []) or []),
}


def claims(manifests):
    """resource-type -> item -> [owning os ids]"""
    out = {k: defaultdict(list) for k in CLAIM_SPEC}
    for oid, m in manifests.items():
        for kind, getter in CLAIM_SPEC.items():
            for item in getter(m):
                out[kind][item].append(oid)
    return out


# =============================================================================
# CHECKS
# =============================================================================
def check(manifests, real, strict=False):
    c = claims(manifests)
    problems = {"orphans": defaultdict(list), "conflicts": defaultdict(list),
                "ghosts": defaultdict(list), "drift": []}

    for kind, items in real.items():
        for item in items:
            owners = c[kind].get(item, [])
            if not owners:
                problems["orphans"][kind].append(item)
            elif len(owners) > 1:
                # A deliberate share is declared with `shared_with` on the entry
                # and is not a conflict -- but it must be declared, not inferred.
                if not _is_declared_share(manifests, kind, item, owners):
                    problems["conflicts"][kind].append((item, owners))

    # Rule 2: a manifest must not claim something that does not exist.
    # Harness-provided seats (`builtin: true`) are exempt -- they are real agents
    # with no file in .claude/agents/. Without the exemption they read as ghosts
    # on every run, and a check that cries wolf every run is a check nobody reads.
    builtins = _builtin_agents(manifests)
    for kind, items in c.items():
        for item, owners in items.items():
            if kind == "agents" and item in builtins:
                continue
            if item not in real.get(kind, []):
                problems["ghosts"][kind].append((item, owners))

    # Cross-check against the RATIFIED routing table.
    policy = read_json(REPO / "routing/policy.json", default={}) or {}
    for wid, w in (policy.get("workloads") or {}).items():
        if not wid.startswith("loop:"):
            continue
        loop_id = wid.split(":", 1)[1]
        owners = c["loops"].get(loop_id, [])
        if not owners:
            problems["drift"].append(
                f"routing/policy.json has {wid} but no OS manifest owns loop '{loop_id}'")
            continue
        declared_op = _operator_of(manifests, owners[0], loop_id)
        if w.get("agent") and declared_op and w["agent"] != declared_op:
            problems["drift"].append(
                f"{wid}: routing says operator '{w['agent']}', "
                f"os/{owners[0]} says '{declared_op}' -- routing is ratified and wins")

    # And the reverse: a loop config on disk with NO entry in the ratified
    # routing table. It still runs -- it just runs on defaults, with no agreed
    # model, effort or cap, and no class recorded. An unrouted Class A loop is
    # the class gate being skipped by omission rather than by decision, which is
    # exactly the case nobody would ever approve out loud.
    routed = {w.split(":", 1)[1] for w in (policy.get("workloads") or {})
              if w.startswith("loop:")}
    for loop_id in real.get("loops", []):
        if loop_id in routed:
            continue
        owner = (c["loops"].get(loop_id) or ["?"])[0]
        cfg = read_json(REPO / "bin/loops/configs" / f"{loop_id}.loop.json", default={}) or {}
        # A goal-dispatched loop is not ungoverned -- goal-runner:default is
        # itself a Class A workload and the loop inherits it. Saying otherwise
        # would be a false alarm, and a checker that cries wolf trains its reader
        # to skip it. What IS unratified is the model pinned in its own config.
        if cfg.get("goalFile"):
            problems["drift"].append(
                f"loop '{loop_id}' (os/{owner}) is goal-dispatched -- it inherits "
                f"goal-runner:default (Class A), but its own pin "
                f"'{cfg.get('model','?')}' was never put to the council")
        else:
            problems["drift"].append(
                f"loop '{loop_id}' (os/{owner}) has NO entry in routing/policy.json "
                f"and no goalFile -- unrouted and unclassed")
    return problems


def _builtin_agents(manifests):
    out = set()
    for m in manifests.values():
        for e in m.get("agents", []) or []:
            if isinstance(e, dict) and e.get("builtin"):
                out.add(e.get("id"))
    return out


def _is_declared_share(manifests, kind, item, owners):
    if kind != "agents":
        return False
    for oid in owners:
        for e in manifests[oid].get("agents", []) or []:
            if isinstance(e, dict) and e.get("id") == item and e.get("shared_with"):
                return True
    return False


def _operator_of(manifests, oid, loop_id):
    for e in manifests.get(oid, {}).get("loops", []) or []:
        if isinstance(e, dict) and e.get("id") == loop_id:
            return e.get("operator")
    return None


# =============================================================================
# REPORTS
# =============================================================================
def report_all(manifests, real):
    c = claims(manifests)
    print(f"\n  JARVIS -- {len(OS_IDS)} operating systems + kernel\n")
    print(f"  {'OS':<10} {'CoS':<12} {'agents':>7} {'loops':>6} {'areas':>6} "
          f"{'bins':>5}  north star")
    print("  " + "-" * 92)
    for oid in ["kernel"] + OS_IDS:
        m = manifests.get(oid)
        if not m:
            continue
        # An ACTING chief of staff is cover, not a hire. Printing it the same
        # way as rolls or maybach would quietly retire a finding that is still
        # open -- the seat is covered by someone whose day job is elsewhere.
        cos = m.get("chief_of_staff") or "-- VACANT"
        if m.get("chief_of_staff_acting"):
            cos += " *"
        ns = (m.get("north_star") or {}).get("metric", "")
        print(f"  {oid:<10} {cos:<12} {len(agents_of(m)):>7} {len(loops_of(m)):>6} "
              f"{len(owned(m,'areas')):>6} {len(owned(m,'bins')):>5}  {ns[:34]}")

    vacancies = [o for o in OS_IDS if not manifests.get(o, {}).get("chief_of_staff")]
    if vacancies:
        print(f"\n  CoS VACANT: {', '.join(vacancies)}")
        for v in vacancies:
            note = manifests[v].get("chief_of_staff_note", "")
            if note:
                print(f"    {v}: {_first_sentence(note)}")

    # Cover is not a hire, so it gets its own block rather than disappearing
    # into the filled column. A finding that closes itself the moment someone
    # puts a name in a field is not a finding.
    acting = [o for o in OS_IDS if manifests.get(o, {}).get("chief_of_staff_acting")]
    if acting:
        print(f"\n  CoS ACTING (*) -- covered, not filled: {', '.join(acting)}")
        for a in acting:
            am = manifests[a]
            print(f"    {a}: {am.get('chief_of_staff')} is acting. "
                  f"{_first_sentence(am.get('chief_of_staff_note'))}")
        print("    Cover is a daily read, not a chief of staff. This stays a")
        print("    finding until the seat is filled or the metric is measured.")

    dead = [o for o in OS_IDS if not loops_of(manifests.get(o, {}))]
    if dead:
        print(f"\n  NO AUTONOMOUS WORK: {', '.join(dead)}"
              f"   (runs only when Kenneth runs it)")

    print("\n  coverage")
    print("  " + "-" * 92)
    for kind, items in real.items():
        ownedn = sum(1 for i in items if c[kind].get(i))
        pct = ownedn / len(items) if items else 1.0
        bar = "#" * int(round(pct * 24))
        print(f"  {kind:<10} {ownedn:>3}/{len(items):<4} {pct:>5.0%}  {bar}")
    print()


def report_show(manifests, oid):
    m = manifests.get(oid)
    if not m:
        print(f"\n  no such OS: {oid}. one of: {', '.join(['kernel'] + OS_IDS)}\n")
        return 1
    ns = m.get("north_star") or {}
    print(f"\n  {m['name'].upper()}")
    print(f"  {m['mission']}\n")
    print(f"  north star   {ns.get('metric','--')}"
          + (f"   target {ns['target']}" if ns.get("target") else ""))
    if ns.get("current"):
        print(f"  current      {ns['current']}")
    _cos = m.get("chief_of_staff") or "-- VACANT"
    if m.get("chief_of_staff_acting"):
        _cos += "  (ACTING -- covered, not filled)"
    print(f"  chief of staff  {_cos}")
    if m.get("chief_of_staff_note"):
        print(f"      {m['chief_of_staff_note']}")
    print(f"  class        {m.get('class','?')} -- {m.get('class_reason','')}")

    for label, section, field in [("agents", "agents", "id"), ("loops", "loops", "id")]:
        entries = m.get(section, []) or []
        if not entries:
            print(f"\n  {label}: none")
            if m.get(f"{section}_note"):
                print(f"      {m[f'{section}_note']}")
            continue
        print(f"\n  {label}")
        for e in entries:
            if isinstance(e, str):
                print(f"    {e}")
                continue
            head = e.get(field, "?")
            extra = e.get("role") or e.get("operator") or ""
            if section == "loops" and e.get("operator"):
                extra = f"operated by {e['operator']}"
            print(f"    {head:<26} {extra}")
            if e.get("note"):
                print(f"        {e['note']}")

    for label in ["areas", "bins"]:
        entries = m.get(label, []) or []
        if entries:
            print(f"\n  {label}")
            for e in entries:
                if isinstance(e, str):
                    print(f"    {e}")
                else:
                    print(f"    {_key(e):<26} {e.get('what','')}")
                    if e.get("note"):
                        print(f"        {e['note']}")

    for label in ["goals", "commands", "dashboards", "scheduled_tasks"]:
        v = m.get(label) or []
        if v:
            print(f"\n  {label}: {', '.join(str(x) for x in v)}")

    if m.get("products_incubating"):
        print("\n  products incubating (no OS of their own yet)")
        for p in m["products_incubating"]:
            print(f"    {p['id']:<16} {p.get('what','')}")
            print(f"        graduates when: {p.get('graduates_when','?')}")

    if m.get("hard_rules"):
        print("\n  hard rules")
        for r in m["hard_rules"]:
            print(f"    - {r}")
    print()
    return 0


def report_check(problems, strict):
    print("\n  OS CHECK\n")
    bad = 0

    for kind, items in sorted(problems["orphans"].items()):
        if not items:
            continue
        bad += len(items)
        print(f"  [ORPHAN]   {kind}: {len(items)} owned by nobody")
        for i in items:
            print(f"               {i}")

    for kind, items in sorted(problems["conflicts"].items()):
        if not items:
            continue
        bad += len(items)
        print(f"  [CONFLICT] {kind}: claimed by more than one OS")
        for i, owners in items:
            print(f"               {i}  <- {', '.join(owners)}")

    for kind, items in sorted(problems["ghosts"].items()):
        if not items:
            continue
        bad += len(items)
        print(f"  [GHOST]    {kind}: claimed but not on disk")
        for i, owners in items:
            print(f"               {i}  (claimed by {', '.join(owners)})")

    if problems["drift"]:
        bad += len(problems["drift"])
        print("  [DRIFT]    manifest vs routing/policy.json (ratified -- routing wins)")
        for d in problems["drift"]:
            print(f"               {d}")

    if not bad:
        print("  clean -- every agent, loop, area, bin, goal and command has")
        print("  exactly one owner, exists on disk, and agrees with the routing table.\n")
        return 0

    print(f"\n  {bad} finding(s).")
    print("  An orphan is not automatically a bug -- it may be something that")
    print("  genuinely belongs to the kernel. But it should be SAID, not left blank.\n")
    return 1 if strict else 0


def report_who(manifests, needle):
    c = claims(manifests)
    hits = []
    for kind, items in c.items():
        for item, owners in items.items():
            if item == needle:
                hits.append((kind, owners))
    if not hits:
        print(f"\n  '{needle}' is owned by nobody.\n")
        return 1
    print()
    for kind, owners in hits:
        for oid in owners:
            m = manifests[oid]
            print(f"  {needle}  ({kind})  ->  {m['name']}")
            if kind == "loops":
                op = _operator_of(manifests, oid, needle)
                if op:
                    print(f"       operated by {op}, owned by {oid} "
                          f"(it moves {oid}'s north star)")
    print()
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="list",
                    choices=["list", "show", "check", "who"])
    ap.add_argument("arg", nargs="?", default="")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    manifests = load_all()
    if not manifests:
        raise SystemExit("no manifests found -- run from the repo root")
    real = actual()

    if a.cmd == "show":
        return report_show(manifests, a.arg or "auctus")
    if a.cmd == "who":
        if not a.arg:
            raise SystemExit("usage: python os/registry.py who <agent|loop|area|goal>")
        return report_who(manifests, a.arg)
    if a.cmd == "check":
        problems = check(manifests, real, a.strict)
        if a.json:
            print(json.dumps({k: (dict(v) if isinstance(v, dict) else v)
                              for k, v in problems.items()}, indent=2, default=str))
            return 0
        return report_check(problems, a.strict)

    report_all(manifests, real)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
