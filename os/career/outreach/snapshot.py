#!/usr/bin/env python3
"""Freeze the score of a message at the moment it is queued or sent.

    py -3 snapshot.py --queue        # snapshot every message in the S&T outbox
    py -3 snapshot.py --list

WHY THE SCORE HAS TO BE FROZEN

  A score recomputed later is a score of a DIFFERENT message: drafts get edited,
  the batch changes, and boilerplate share is defined against whichever cohort
  happened to be in the queue at the time. Recomputing after the fact would
  quietly rewrite history so that whatever got replies looks like it scored well.
  So the features are written once, with a hash of the exact body they describe.

  The join key is the contact slug, which is what
  areas/network/learning/outcomes.jsonl already uses.

AUTOMATIC, NEVER A SECOND HABIT

  bin/network/mark_sent.py calls ensure() while recording a send, so a send can
  never land in the outcome ledger without its features. The last ground-truth
  store in this repo sat at 0 bytes for months because registration was POSSIBLE
  rather than automatic (memory/project_ground_truth_seam_never_fired).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import score as sc  # noqa: E402

SCORES = HERE / "scores.jsonl"


def _rows():
    out = []
    if SCORES.exists():
        for line in SCORES.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return out


def _flatten(r, body, stage):
    m, s = r["mass"], r["signal"]
    return {
        "id": r["id"],
        "level": r["level"],
        "stage": stage,
        "body_sha": hashlib.sha256(body.encode("utf-8")).hexdigest()[:16],
        "words": m["words"],
        "mass": m["score"],
        "boilerplate_share": m["boilerplate_share"],
        "cliches": [h["id"] for h in m["cliche_hits"]],
        "signal": s["score"],
        "level_fit": s["level_fit"],
        "ask_kind": sorted({a["kind"] for a in s["asks"]}) or None,
        "ask_cost_min": s["ask_cost_min"],
        "anchor": s["anchor"],
        "fatal": [f["id"] for f in s.get("fatal", [])],
        "verdict": r["verdict"],
        "batch_n": r.get("batch_n"),
        "logged_at": dt.datetime.now().isoformat(timespec="seconds"),
    }


def snapshot_queue(dry=False):
    items = sc.from_queue()
    if not items:
        return []
    lex = sc.Lexicon(HERE / "mass.json")
    levels = sc.load_json(HERE / "levels.json", {}) or {}
    th = levels.get("thresholds", {"max_mass": 40, "min_signal": 60})
    rows = sc.score_batch(items, lex, levels, th)
    have = {(r.get("id"), r.get("body_sha")) for r in _rows()}
    new = []
    for r, it in zip(rows, items):
        r["batch_n"] = len(items)
        flat = _flatten(r, it["body"], "queued")
        if (flat["id"], flat["body_sha"]) in have:
            continue
        new.append(flat)
    if new and not dry:
        with SCORES.open("a", encoding="utf-8") as f:
            for r in new:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return new


DRAFT = re.compile(r"(?ms)^##\s+Draft\b[^\n]*\n(.*?)(?=^##\s|\Z)")
FENCE = re.compile(r"```[a-z]*\n(.*?)```", re.S)


def ensure_body(cid, level, body, stage="at-send"):
    """Freeze ONE body's features. The testable core of ensure().

    Split out from ensure() because ensure() has to go and find the body -- in
    the queue, or in the contact file's fenced Draft block -- and that discovery
    is what made the freeze seam untestable. The dedupe rule below was wrong
    once and no test could have caught it.

    Returns the frozen row, or None if this exact body is already on record or
    scoring failed. Never raises: mark_sent.py calls this while recording a
    send, and a scoring failure must cost one row of learning, never the
    denominator.
    """
    try:
        if not body:
            return None
        # Dedupe on (id, body hash), NOT on id. Keying on id alone meant a
        # message REWRITTEN after its first snapshot kept the OLD features, so a
        # reply to the new copy would have been credited to the score of the
        # draft it replaced -- corrupting the ledger in the exact way this layer
        # exists to prevent. A new body is a new row.
        sha = hashlib.sha256(body.encode("utf-8")).hexdigest()[:16]
        if any(r.get("id") == cid and r.get("body_sha") == sha for r in _rows()):
            return None
        lex = sc.Lexicon(HERE / "mass.json")
        levels = sc.load_json(HERE / "levels.json", {}) or {}
        th = levels.get("thresholds", {"max_mass": 40, "min_signal": 60})
        rows = sc.score_batch([{"id": cid, "subject": "", "body": body,
                                "level": level or "unknown",
                                "anchors": sc.anchors_for(cid)}],
                              lex, levels, th)
        flat = _flatten(rows[0], body, stage)
        # A solo snapshot has no cohort, so a 0% boilerplate share would be an
        # artefact of the batch size rather than a measurement. Recorded as
        # unknown instead of as a flattering zero.
        flat["boilerplate_share"] = None
        flat["batch_n"] = 1
        SCORES.parent.mkdir(parents=True, exist_ok=True)
        with SCORES.open("a", encoding="utf-8") as f:
            f.write(json.dumps(flat, ensure_ascii=False) + "\n")
        return flat
    except Exception as exc:  # noqa: BLE001 - see docstring
        print("  [snapshot] could not score %s: %s" % (cid, exc), file=sys.stderr)
        return None


def _find_body(cid):
    """The body to freeze: the queue entry if it is still queued, else the fenced
    block under `## Draft` in the contact file."""
    for it in sc.from_queue():
        if it["id"] == cid:
            return it["body"], it["level"]
    fm = sc.contact_fm(cid)
    m = DRAFT.search(fm.get("_body", ""))
    if not m:
        return "", None
    f = FENCE.search(m.group(1))
    return (f.group(1) if f else m.group(1)).strip(), fm.get("tier") or "unknown"


def ensure(cid):
    """Guarantee a frozen score exists for this contact. Called by mark_sent.py."""
    try:
        body, level = _find_body(cid)
    except Exception as exc:  # noqa: BLE001
        print("  [snapshot] could not read a draft for %s: %s" % (cid, exc),
              file=sys.stderr)
        return None
    return ensure_body(cid, level, body)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--queue", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    if a.list:
        rows = _rows()
        print("FROZEN SCORES - %d row(s)  %s" % (len(rows), SCORES))
        for r in rows:
            print("  %-24s%-10s%-9s mass=%-5s signal=%-5s %s"
                  % (r.get("id"), r.get("level"), r.get("stage"),
                     r.get("mass"), r.get("signal"), r.get("verdict")))
        return 0

    new = snapshot_queue(a.dry_run)
    verb = "would freeze" if a.dry_run else "froze"
    print("%s %d new snapshot(s) -> %s" % (verb, len(new), SCORES))
    for r in new:
        print("  + %-24s mass=%-5s signal=%-5s %s" % (r["id"], r["mass"],
                                                      r["signal"], r["verdict"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
