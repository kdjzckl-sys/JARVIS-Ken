#!/usr/bin/env python3
"""Outreach lab - the front door. Deterministic, offline, Class C, no spend.

    py -3 cli.py status        # what the lane looks like against the level model
    py -3 cli.py queue         # score the live S&T outbox
    py -3 cli.py templates     # score every template against its own gate
    py -3 cli.py levels        # what each seat can actually do, in work order
    py -3 cli.py freeze        # snapshot the queue's scores before sending
    py -3 cli.py learn         # what the outcome ledger knows (honest about zero)
    py -3 cli.py followups     # what is due at +5 / +10 business days, and what must stop
    py -3 cli.py check         # validate the lexicon against its corpus

Every number here is a measurement of TEXT against a CORPUS. None of it is a
reply-rate prediction, and `learn` is the only file allowed to talk about
replies at all.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE))

import score as sc  # noqa: E402

TEMPLATES = HERE / "templates"
SLOT = re.compile(r"\[(?:ANCHOR:[^\]]*|[A-Z][A-Z ]+)\]")
FENCE = re.compile(r"```\n(.*?)```", re.S)
FM = re.compile(r"\A---\n(.*?)\n---", re.S)


def _lex_levels():
    lex = sc.Lexicon(HERE / "mass.json")
    levels = sc.load_json(HERE / "levels.json", {}) or {}
    th = levels.get("thresholds", {"max_mass": 40, "min_signal": 60})
    return lex, levels, th


def cmd_templates(_a):
    """Score every template against the same gate the live queue faces.

    A template is a SHAPE, not a message: its slots are unfilled, so the anchor
    test is satisfied by construction here and only by a real retrieved fact in
    a real send. Everything else -- cliche density, length, ask fit, the fatal
    rules -- is checked for real.
    """
    lex, levels, th = _lex_levels()
    files = sorted(TEMPLATES.glob("*.md"))
    if not files:
        print("No templates in %s" % TEMPLATES)
        return 1
    print("TEMPLATE GATE - %d templates, scored against their own thresholds\n" % len(files))
    print("  %-22s%-16s%6s%7s%7s%7s  %s"
          % ("template", "level", "words", "MASS", "SIGNAL", "slots", "verdict"))
    print("  " + "-" * 78)
    bad = []
    for f in files:
        raw = f.read_text(encoding="utf-8")
        fm = {}
        m = FM.match(raw)
        if m:
            for line in m.group(1).splitlines():
                if ":" in line:
                    k, _, v = line.partition(":")
                    fm[k.strip()] = v.strip().strip('"')
        body_m = FENCE.search(raw)
        if not body_m:
            bad.append((f.stem, ["no fenced body block"]))
            continue
        body = body_m.group(1).strip()
        slots = len(SLOT.findall(body))
        level = fm.get("level", "unknown")
        # Slots stand in for retrieved facts, so the anchor test is satisfied by
        # construction. Nothing else is relaxed.
        rows = sc.score_batch(
            [{"id": f.stem, "subject": fm.get("subject", ""), "body": body,
              "level": level, "anchors": SLOT.findall(body) or ["[ANCHOR]"]}],
            lex, levels, th)
        r = rows[0]
        print("  %-22s%-16s%6d%7.0f%7.0f%7d  %s"
              % (f.stem, level, r["mass"]["words"], r["mass"]["score"],
                 r["signal"]["score"], slots, r["verdict"]))
        if r["verdict"] != "SEND":
            bad.append((f.stem, r["fixes"]))
    if bad:
        print("\n  %d template(s) do not clear their own gate:\n" % len(bad))
        for name, fixes in bad:
            print("  --- %s" % name)
            for x in fixes:
                print("      * %s" % x)
            print()
        print("  A template that fails its own gate is a template that teaches the")
        print("  thing the gate exists to stop. Fix the template, never the gate.")
        return 1
    print("\n  All templates clear the gate they enforce.")
    return 0


def cmd_levels(_a):
    _, levels, _ = _lex_levels()
    order = levels.get("work_order", [])
    print("LEVEL MODEL - in work order (what the seat can change, not how senior it sounds)\n")
    for i, lid in enumerate(order, 1):
        lv = levels["levels"][lid]
        print("  %d. %-16s %s" % (i, lid, lv["label"]))
        print("     CAN    : %s" % lv["what_they_can_do"])
        if lv.get("what_they_cannot_do"):
            print("     CANNOT : %s" % lv["what_they_cannot_do"])
        print("     ASK    : %s   |  never: %s"
              % ("/".join(lv.get("allowed_asks", [])),
                 "/".join(lv.get("forbidden_asks", []))))
        print("     WORDS  : %d-%d" % tuple(lv.get("word_band", [0, 0])))
        if lv.get("priority_note"):
            print("     NOTE   : %s" % lv["priority_note"])
        if lv.get("route"):
            print("     ROUTE  : %s" % lv["route"])
        print()
    print("  %s" % levels.get("work_order_why", ""))
    return 0


def cmd_status(_a):
    _, levels, _ = _lex_levels()
    items = sc.from_queue()
    counts = {}
    for it in items:
        counts[it["level"]] = counts.get(it["level"], 0) + 1
    print("OUTREACH LAB - STATUS\n")
    print("  queued messages : %d" % len(items))
    if items:
        print("  by level        : %s"
              % ", ".join("%s=%d" % (k, v) for k, v in sorted(counts.items())))
    order = levels.get("work_order", [])
    print("\n  WORK ORDER vs THE QUEUE")
    for lid in order:
        n = counts.get(lid, 0)
        mark = "  <-- nothing queued" if n == 0 else ""
        print("    %-16s %2d%s" % (lid, n, mark))
    missing = [l for l in order[:4] if counts.get(l, 0) == 0]
    if missing:
        print("\n  The top of the work order is empty: %s." % ", ".join(missing))
        print("  Those are the seats that can change the channel. The queue is")
        print("  currently the inversion of the ranking.")
    print("\n  NEXT")
    print("    py -3 cli.py queue        # score what is queued")
    print("    py -3 cli.py templates    # the level templates and their gate")
    return 0


def _run(mod, args):
    return subprocess.call([sys.executable, str(HERE / mod)] + args)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["status", "queue", "templates", "levels",
                                    "freeze", "learn", "followups", "check",
                                    "score"])
    ap.add_argument("rest", nargs=argparse.REMAINDER)
    a = ap.parse_args()

    if a.cmd == "status":
        return cmd_status(a)
    if a.cmd == "templates":
        return cmd_templates(a)
    if a.cmd == "levels":
        return cmd_levels(a)
    if a.cmd == "queue":
        return _run("score.py", ["--queue"] + a.rest)
    if a.cmd == "score":
        return _run("score.py", a.rest)
    if a.cmd == "freeze":
        return _run("snapshot.py", ["--queue"] + a.rest)
    if a.cmd == "learn":
        return _run("learn.py", a.rest)
    if a.cmd == "followups":
        return _run("followups.py", a.rest)
    if a.cmd == "check":
        rc = _run("build_mass.py", ["--check"])
        rc |= cmd_templates(a)
        return rc
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
