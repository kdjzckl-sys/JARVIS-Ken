"""Check episodes/t01/scenes.json against the schema (jsonschema, Draft 2020-12) and against the FORMAT.md
on-screen rules that the schema cannot express. Read-only.

    py -3 -I episodes/t01/tools/lint_scenes.py
"""
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

EP = Path(__file__).resolve().parents[1]
VENTURE = EP.parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
scenes = json.loads((EP / "scenes.json").read_text(encoding="utf-8"))
schema = json.loads((VENTURE / "contracts" / "scene.schema.json").read_text(encoding="utf-8"))
errs = sorted(Draft202012Validator(schema).iter_errors(scenes), key=lambda e: list(e.path))
print(f"jsonschema: {'valid' if not errs else f'{len(errs)} error(s)'}")
for e in errs[:20]:
    print("  ", list(e.path), e.message[:200])

WPS, TAIL = 2.6, 0.4
problems, warnings = [], []


def length(s):
    n = len(s["vo"].split())
    return max(s["duration_s"], n / WPS + TAIL if n else 0)


def check_section(s, clip=False):
    L = length(s)
    flow = [e for e in s["elements"] if not (e["kind"] == "title_card" or (e["kind"] == "motion_text" and e.get("size") == "huge"))]
    for e in s["elements"]:
        a, u = e.get("at", 0), e.get("until", L)
        if a >= L:
            problems.append(f"{s['id']}: {e['kind']} starts at {a} >= section length {L:.1f}")
        if u > L + 0.01:
            problems.append(f"{s['id']}: {e['kind']} until {u} > section length {L:.1f}")
        if u <= a:
            problems.append(f"{s['id']}: {e['kind']} until {u} <= at {a}")
        if e["kind"] == "title_card" and s["vo"] and (u - a) > 3:
            problems.append(f"{s['id']}: title_card held {u - a:.1f}s while VO teaches")
        if e["kind"] == "motion_text":
            if len(e["text"].split()) > 8:
                problems.append(f"{s['id']}: motion_text over 8 words: {e['text']}")
            if e.get("size") == "huge" and not clip and s["id"] != "open":
                problems.append(f"{s['id']}: huge motion_text outside a clip hook / cold open")
        if e["kind"] == "spreadsheet":
            nc = len(e["columns"])
            if nc > (4 if clip else 6):
                problems.append(f"{s['id']}: spreadsheet has {nc} columns")
            vis = min(14, e.get("visible_rows", len(e["rows"])), len(e["rows"]))
            if clip and vis > 8:
                problems.append(f"{s['id']}: clip spreadsheet shows {vis} rows")
            for r in e["rows"]:
                if len(r) != nc:
                    problems.append(f"{s['id']}: row width {len(r)} != {nc} columns")
                for c in r:
                    if len(str(c)) > 12:
                        warnings.append(f"{s['id']}: cell text over 12 chars: {c!r}")
            for h in e.get("highlights", []):
                for c in h["cells"]:
                    m = re.match(r"([A-Z]+)([0-9]+)", c)
                    ci, ri = ord(m.group(1)) - 65, int(m.group(2))
                    if ci >= nc or ri > vis + 1:
                        problems.append(f"{s['id']}: highlight {c} is outside the drawn grid")
                if h.get("at", 0) < 0:
                    problems.append(f"{s['id']}: negative highlight at")
                if h["color"] == "red":
                    warnings.append(f"{s['id']}: red highlight (only for a real error)")
            if e.get("selected"):
                m = re.match(r"([A-Z]+)([0-9]+)", e["selected"])
                if ord(m.group(1)) - 65 >= nc or int(m.group(2)) > vis + 1:
                    problems.append(f"{s['id']}: selected {e['selected']} outside the grid")
                bar = e.get("formula_bar") or (e.get("formulas") or {}).get(e["selected"], "")
                if clip and len(bar) > 44:
                    warnings.append(f"{s['id']}: formula bar text {len(bar)} chars may clip at phone size")
        if e["kind"] == "checklist":
            if len(e["items"]) > (5 if clip else 7):
                problems.append(f"{s['id']}: checklist has {len(e['items'])} items")
            for it in e["items"]:
                if len(it["text"]) > 42:
                    problems.append(f"{s['id']}: checklist item over 42 chars: {it['text']}")
                if e.get("at", 0) + it.get("at", 0) >= e.get("until", L):
                    problems.append(f"{s['id']}: checklist item '{it['text']}' appears after its list is gone")
        if e["kind"] == "chat":
            if len(e["prompt"]) > 450 or len(e.get("response", "")) > 700:
                problems.append(f"{s['id']}: chat text too long")
            if "[MODEL NAME]" in e["model_label"]:
                problems.append(f"{s['id']}: chat model label is a placeholder")
        if e["kind"] == "source_card":
            if len(e["claim"]) > 90:
                problems.append(f"{s['id']}: source_card claim {len(e['claim'])} chars > 90")
            if e["tag"] == "SEARCH-ONLY":
                problems.append(f"{s['id']}: SEARCH-ONLY claim on screen")
    # at most 2 flow elements on screen at any moment (sampled every 0.1 s)
    t = 0.0
    while t < L:
        on = [e["kind"] for e in flow if e.get("at", 0) <= t < e.get("until", L)]
        if len(on) > 2:
            problems.append(f"{s['id']}: {len(on)} flow elements at {t:.1f}s: {on}")
            break
        t = round(t + 0.1, 1)


for s in scenes["sections"]:
    check_section(s)
n_src = sum(1 for s in scenes["sections"] for e in s["elements"] if e["kind"] == "source_card")
if n_src > 2:
    problems.append(f"{n_src} source cards in the episode (max 2)")
for c in scenes.get("clips", []):
    for s in c["sections"]:
        if isinstance(s, dict):
            check_section(s, clip=True)
            n = len(s["vo"].split())
            if not 75 <= n <= 110:
                problems.append(f"clip {c['n']}: {n} words (75-110)")
            if not any(e["kind"] == "motion_text" and e.get("size") == "huge" and e.get("at", 0) == 0 and e.get("until", 99) <= 3.5 for e in s["elements"]):
                problems.append(f"clip {c['n']}: no huge hook in the first 3 s")
voiced = sum(1 for s in scenes["sections"] if s["vo"].strip())
print(f"voiced sections: {voiced} (target 11-13, cap 14); source cards: {n_src}")
print(f"problems: {len(problems)}")
for p in problems:
    print("  ", p)
print(f"warnings: {len(warnings)}")
for w in sorted(set(warnings)):
    print("  ", w)
sys.exit(1 if errs or problems else 0)
