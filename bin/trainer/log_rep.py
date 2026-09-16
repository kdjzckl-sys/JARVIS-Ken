#!/usr/bin/env python3
"""Write one rep (or one real call) into the store. Class C -- no LLM, no key.

This is the ONLY writer into areas/sales-trainer/reps/. Everything that learns
downstream reads what this file writes, so it does three things before it lets a
row in:

  1. SCORES IT with bin/trainer/score.py. A rep is stored WITH its deterministic
     score attached, computed at write time against the rubric version in force
     at write time. Scoring on read instead would silently re-score history every
     time the rubric moves, and a trend line computed over re-scored history
     measures the rubric, not the rep.

  2. SCRUBS THE PERSONA. Nothing identifying enters the store. The scrub already
     ran when the persona deck was built; this is the second gate, because the
     agent can be handed a persona by hand.

  3. APPENDS. One JSONL per month, append-only -- never a rewritten object. The
     deals.json rename-drop incident was exactly this: a poller read while an
     atomic write renamed underneath it, and a note vanished.

REAL CALLS GO SOMEWHERE ELSE, ON PURPOSE.
`--real` writes to ground-truth/calls.jsonl, not to reps/. A simulated rep and a
real call are different evidence and are never pooled: one measures practice, the
other measures the business. The whole point of the join in learn.py is to ask
whether the first predicts the second, and that question is unaskable the moment
they share a table.

USAGE
  python bin/trainer/log_rep.py --file rep.json --note "gatekeeper, send-me-email"
  python bin/trainer/log_rep.py --stdin --note "..."
  python bin/trainer/log_rep.py --real --disposition gatekeeper --gk deflect-email \
      --note "asked for the DM, got the email brush-off, folded"
"""
import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import (DISPOSITIONS, GT_CALLS, REPS_DIR, TODAY, append_jsonl,  # noqa: E402
                  read_json, scrub, scrub_is_clean)
from score import score_rep  # noqa: E402

GK_OUTCOMES = ["passed", "deflect-email", "message-taken", "callback-promised", "blocked", "unknown"]


def rep_id(rep) -> str:
    """Stable id from content + timestamp, so a double-write is detectable."""
    blob = json.dumps(rep.get("turns", []), sort_keys=True, ensure_ascii=False)
    return hashlib.sha1((blob + dt.datetime.now().isoformat()).encode()).hexdigest()[:12]


def log_rep(rep: dict, note: str, mode: str) -> dict:
    persona = rep.get("persona") or {}
    # Second scrub gate -- the deck is clean, a hand-built persona may not be.
    persona = {k: (scrub(v) if isinstance(v, str) else v) for k, v in persona.items()}
    blob = " ".join(str(v) for v in persona.values())
    if not scrub_is_clean(blob):
        raise SystemExit("REFUSED: persona carries identifying data (email/phone/url). "
                         "Personas are cohort statistics, never a deal row.")
    rep["persona"] = persona

    score = score_rep(rep)
    row = {
        "id": rep_id(rep),
        "ts": dt.datetime.now().isoformat(timespec="seconds"),
        "date": TODAY,
        "mode": mode,
        "persona": persona,
        "turns": rep.get("turns", []),
        "score": score,
        "note": note[:400],
        # Stored so a later trend can be read with the right label on it: a score
        # from rubric v1 and one from rubric v3 are not the same measurement.
        "rubric_version": score.get("rubric_version"),
        "method": "simulated",
    }
    append_jsonl(Path(REPS_DIR) / f"{TODAY[:7]}.jsonl", row)
    return row


def log_real(disposition: str, gk: str, note: str, segment: str) -> dict:
    if disposition not in DISPOSITIONS:
        raise SystemExit(f"unknown disposition '{disposition}'. one of: {', '.join(DISPOSITIONS)}")
    if gk not in GK_OUTCOMES:
        raise SystemExit(f"unknown gk outcome '{gk}'. one of: {', '.join(GK_OUTCOMES)}")
    row = {
        "date": TODAY,
        # No company: a teardown logged by hand does not need the firm, and not
        # storing it means this row can never become the thing that leaks.
        "company": "",
        "disposition": disposition,
        "gk_outcome": gk if disposition == "gatekeeper" else "n/a",
        "objections": [],
        "segment": segment,
        "method": "logged-teardown",
        "confidence": "high",
        "evidence": scrub(note)[:400],
    }
    append_jsonl(GT_CALLS, row)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--note", default="")
    ap.add_argument("--mode", default="rep", choices=["rep", "gauntlet", "drill"])
    ap.add_argument("--real", action="store_true", help="log a REAL call, not a rep")
    ap.add_argument("--disposition", default="")
    ap.add_argument("--gk", default="unknown", help="gatekeeper outcome, when applicable")
    ap.add_argument("--segment", default="other")
    a = ap.parse_args()

    if a.real:
        row = log_real(a.disposition, a.gk, a.note, a.segment)
        print(f"  logged REAL call -> ground-truth/calls.jsonl  "
              f"[{row['disposition']}] {row['gk_outcome']}")
        print("  (this is ground truth -- it feeds the join, not the rep trend)")
        return

    if a.stdin:
        rep = json.load(sys.stdin)
    elif a.file:
        rep = read_json(a.file)
        if not rep:
            raise SystemExit(f"could not read {a.file}")
    else:
        raise SystemExit("pass --file <rep.json>, --stdin, or --real")

    row = log_rep(rep, a.note, a.mode)
    s = row["score"]
    print(f"\n  logged rep {row['id']}  ->  reps/{TODAY[:7]}.jsonl")
    print(f"  overall {s['overall']:.2f}   ({s['turn_count']} turns, "
          f"{s['weight_applied']:.0%} of rubric applicable)")
    for did, d in s["dimensions"].items():
        val = "  n/a" if d["score"] is None else f"{d['score']:.2f}"
        print(f"    {d['label']:<34} {val}")
    print("\n  next: python bin/trainer/learn.py\n")


if __name__ == "__main__":
    main()
