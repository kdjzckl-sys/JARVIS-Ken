#!/usr/bin/env python3
"""Count the Pitch Council's votes. Class C: no model, no network.

    py -3 os/forge/ventures/council/tally.py <run-dir>            # count, write tally.json
    py -3 os/forge/ventures/council/tally.py <run-dir> --quick    # never ask for round 2
    py -3 os/forge/ventures/council/tally.py <run-dir> --apply    # also write the verdict to the registry

<run-dir> is os/forge/ventures/<venture>/council/<date>/ and holds r1-<seat>.md
(and r2-<seat>.md after a cross-read), each ending in one ```vote fenced JSON block.

The chair never counts. This does. Rules (COUNCIL.md §6, council.json):
  - a vote missing restatement / evidence / falsifier, or not INVEST|PASS, is VOID
  - a round-2 flip without new_evidence is VOID and the round-1 vote stands
  - GREENLIGHT needs a strict majority of the SEATED council; a void counts as a no
  - fewer than `quorum` valid votes = VOID (rerun the void seats; never read it as a kill)
  - round-1 INVEST within one vote of the line = round 2 required (unless --quick)

Exit: 0 verdict, 3 round 2 required, 4 void (no quorum), 2 bad input.

Other councils (e.g. PRISM's Alt. Ego VC Council) pass `--council <path>` to a
council JSON carrying a `scheme`:
  {"votes": ["BACK","CHANGE","KILL"], "majority_wins": ["BACK","KILL"],
   "fallback": "CHANGE", "required": [...]}
Rule, fixed before any seat votes: a value in `majority_wins` with a strict
majority of the seated council is the verdict; anything else is `fallback`.
Round 2 is required when the leading `majority_wins` value is one short of a
majority (unless --quick). Voids count against every value. `--apply` is refused
for a non-default scheme (the registry's council field is the Pitch Council's).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
COUNCIL = HERE / "council.json"
REGISTRY = HERE.parent / "registry.json"
VOTE_RE = re.compile(r"```vote\s*\n(.*?)\n```", re.S)
REQUIRED = ("restatement", "evidence", "falsifier")
# A council KILL moves only an early venture. A live or ratified one is the Board's call.
PARKABLE = {"idea", "research", "prototype"}


def read_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8-sig"))


DEFAULT_SCHEME = {"votes": ["INVEST", "PASS"], "yes": "INVEST", "required": list(REQUIRED)}


def parse_vote(path: Path, scheme: dict | None = None) -> tuple[dict | None, str]:
    """(vote, '') or (None, why-void)."""
    scheme = scheme or DEFAULT_SCHEME
    allowed = [str(x).upper() for x in scheme["votes"]]
    required = scheme.get("required") or list(REQUIRED)
    if not path.exists():
        return None, "no file"
    blocks = VOTE_RE.findall(path.read_text(encoding="utf-8-sig"))
    if not blocks:
        return None, "no ```vote block"
    try:
        v = json.loads(blocks[-1])
    except json.JSONDecodeError as e:
        return None, f"vote block is not valid JSON ({e.msg})"
    if not isinstance(v, dict):
        return None, "vote block is not an object"
    vote = str(v.get("vote", "")).strip().upper()
    if vote not in allowed:
        return None, f"vote is {v.get('vote')!r}, not {' or '.join(allowed)}"
    for f in required:
        val = v.get(f)
        if not val or (isinstance(val, list) and not any(str(x).strip() for x in val)) \
                or (isinstance(val, str) and not val.strip()):
            return None, f"missing {f}"
    v["vote"] = vote
    return v, ""


def count_scheme(run: Path, council: dict, quick: bool = False) -> dict:
    """Majority-or-fallback count for a non-INVEST/PASS council (see module doc)."""
    scheme = council["scheme"]
    votes = [str(x).upper() for x in scheme["votes"]]
    wins = [str(x).upper() for x in scheme.get("majority_wins", [])]
    fallback = str(scheme["fallback"]).upper()
    if fallback not in votes or any(w not in votes for w in wins):
        raise ValueError("scheme: fallback and majority_wins must be listed in votes")
    seats = [s["id"] for s in council["seats"]]
    seated = len(seats)
    need = seated // 2 + 1
    quorum = int(council.get("quorum", need))
    rows, r1_counts, any_r2 = [], {v: 0 for v in votes}, False
    for sid in seats:
        v1, why1 = parse_vote(run / f"r1-{sid}.md", scheme)
        final, note, rnd = v1, why1, 1
        if v1:
            r1_counts[v1["vote"]] += 1
        r2_path = run / f"r2-{sid}.md"
        if r2_path.exists():
            any_r2 = True
            v2, why2 = parse_vote(r2_path, scheme)
            if not v2:
                note = f"round 2 void ({why2}); round 1 stands" if v1 else why1
            elif v1 and v2["vote"] != v1["vote"]:
                if v2.get("changed") and str(v2.get("new_evidence", "")).strip():
                    final, note, rnd = v2, "flipped on new evidence", 2
                else:
                    note = "round-2 flip void (no new_evidence); round 1 stands"
            else:
                final, rnd = v2, 2
                note = "held" if v1 else "round 1 void; round 2 counted"
        rows.append({"seat": sid, "vote": final["vote"] if final else "VOID",
                     "confidence": (final or {}).get("confidence", ""),
                     "round": rnd if final else None, "note": note})
    counts = {v: sum(r["vote"] == v for r in rows) for v in votes}
    void = sum(r["vote"] == "VOID" for r in rows)
    lead_r1 = max((r1_counts[w] for w in wins), default=0)
    if seated - void < quorum:
        verdict = "VOID"
    elif not any_r2 and not quick and lead_r1 == need - 1:
        verdict = "PENDING_ROUND2"
    else:
        winners = [w for w in wins if counts[w] >= need]
        verdict = winners[0] if winners else fallback
    return {
        "run": run.relative_to(REPO).as_posix() if run.is_relative_to(REPO) else str(run),
        "counted_at": dt.datetime.now().isoformat(timespec="seconds"),
        "scheme": scheme, "seated": seated, "need": need, "quorum": quorum,
        "counts": counts, "void": void, "rounds": 2 if any_r2 else 1,
        "verdict": verdict,
        "tally": "-".join(f"{counts[v]}{v[0]}" for v in votes),
        "seats": rows,
    }


def count(run: Path, council: dict, quick: bool = False) -> dict:
    if "scheme" in council:
        return count_scheme(run, council, quick=quick)
    seats = [s["id"] for s in council["seats"]]
    seated = len(seats)
    need = seated // 2 + 1
    quorum = int(council.get("quorum", need))
    rows, r1_invest, any_r2 = [], 0, False
    for sid in seats:
        v1, why1 = parse_vote(run / f"r1-{sid}.md")
        final, note, rnd = v1, why1, 1
        if v1 and v1["vote"] == "INVEST":
            r1_invest += 1
        r2_path = run / f"r2-{sid}.md"
        if r2_path.exists():
            any_r2 = True
            v2, why2 = parse_vote(r2_path)
            if not v2:
                note = f"round 2 void ({why2}); round 1 stands" if v1 else why1
            elif v1 and v2["vote"] != v1["vote"]:
                if v2.get("changed") and str(v2.get("new_evidence", "")).strip():
                    final, note, rnd = v2, "flipped on new evidence", 2
                else:
                    note = "round-2 flip void (no new_evidence); round 1 stands"
            else:
                final, rnd = v2, 2
                note = "held" if v1 else "round 1 void; round 2 counted"
        rows.append({
            "seat": sid,
            "vote": final["vote"] if final else "VOID",
            "confidence": (final or {}).get("confidence", ""),
            "round": rnd if final else None,
            "note": note,
        })
    invest = sum(r["vote"] == "INVEST" for r in rows)
    passed = sum(r["vote"] == "PASS" for r in rows)
    void = sum(r["vote"] == "VOID" for r in rows)
    if invest + passed < quorum:
        verdict = "VOID"
    elif not any_r2 and not quick and r1_invest in (need - 1, need):
        verdict = "PENDING_ROUND2"
    else:
        verdict = "GREENLIGHT" if invest >= need else "KILL"
    return {
        "run": run.relative_to(REPO).as_posix() if run.is_relative_to(REPO) else str(run),
        "counted_at": dt.datetime.now().isoformat(timespec="seconds"),
        "seated": seated, "need": need, "quorum": quorum,
        "invest": invest, "pass": passed, "void": void,
        "rounds": 2 if any_r2 else 1,
        "close": invest in (need - 1, need),
        "verdict": verdict,
        "tally": f"{invest}-{seated - invest}",
        "seats": rows,
    }


def apply(t: dict, venture: str, run: Path) -> str:
    reg = read_json(REGISTRY)
    hit = next((v for v in reg.get("ventures", []) if v.get("id") == venture), None)
    if not hit:
        return f"venture {venture!r} is not in {REGISTRY.relative_to(REPO).as_posix()}"
    day = run.name[:10]
    hit["council"] = {"date": day, "verdict": t["verdict"], "tally": t["tally"],
                      "rounds": t["rounds"], "run": t["run"]}
    msg = f"registry: {venture}.council = {t['verdict']} {t['tally']} ({day})"
    stage = hit.get("stage", "")
    owner = hit.get("owner")
    ratified = next((s for s in ((hit.get("kill_check") or {}).get("source", ""),
                                 (hit.get("status") or {}).get("source", "")) if "decisions/" in str(s)), "")
    if owner != "forge":
        # COUNCIL.md §3: another OS's venture gets an advisory verdict, never a stage change.
        # A missing owner fails closed the same way.
        msg += f"; stage {stage!r} untouched (owner {owner or 'unset'}: advisory, that OS decides)"
    elif ratified:
        # A venture standing on a Kenneth decision (a ratified kill check or a decided status) is
        # moved by /board, not by a tally (the 2026-11-01 Keel hold, made a rule).
        msg += f"; stage {stage!r} untouched (ratified: {ratified.split(';')[0].strip()}; advisory, /board decides)"
    elif stage in PARKABLE:
        if t["verdict"] == "KILL":
            hit["stage"] = "parked"
            hit["parked_reason"] = f"Pitch Council KILL {t['tally']} on {day}"
            msg += f"; stage {stage} -> parked"
        elif t["verdict"] == "GREENLIGHT":
            hit["stage"] = "validating"
            msg += f"; stage {stage} -> validating (the 14-day test)"
    else:
        msg += f"; stage {stage!r} untouched (advisory -- acting on it is /board's call)"
    reg["updated"] = dt.date.today().isoformat()
    REGISTRY.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return msg


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run_dir")
    ap.add_argument("--quick", action="store_true", help="never require round 2")
    ap.add_argument("--apply", action="store_true", help="write the verdict to the registry")
    ap.add_argument("--council", help="council JSON (default: council.json next to this file)")
    a = ap.parse_args()
    council_path = Path(a.council) if a.council else COUNCIL
    council = read_json(council_path)
    if "scheme" in council and a.apply:
        print("tally: --apply is only for the Pitch Council's INVEST/PASS scheme")
        return 2

    run = Path(a.run_dir)
    if not run.is_absolute():
        run = (Path.cwd() / run).resolve()
    if not run.is_dir():
        print(f"tally: no run directory at {run}")
        return 2
    # os/forge/ventures/<venture>/council/<date>
    if run.parent.name != "council":
        print("tally: run dir must be os/forge/ventures/<venture>/council/<date>/")
        return 2
    venture = run.parent.parent.name
    try:
        t = count(run, council, quick=a.quick)
    except ValueError as e:
        print(f"tally: {e}")
        return 2
    (run / "tally.json").write_text(json.dumps(t, indent=2) + "\n", encoding="utf-8")

    print(f"  {council.get('name', 'PITCH COUNCIL')}  {venture}  {run.name}   rounds {t['rounds']}")
    for r in t["seats"]:
        print(f"    {r['seat']:<11} {r['vote']:<7} {r['confidence']:<7} {r['note']}")
    if "scheme" in council:
        print("\n  " + "  ".join(f"{k} {n}" for k, n in t["counts"].items())
              + f"  VOID {t['void']}   majority {t['need']} of {t['seated']}  (quorum {t['quorum']})")
    else:
        print(f"\n  INVEST {t['invest']}  PASS {t['pass']}  VOID {t['void']}   "
              f"needs {t['need']} of {t['seated']}  (quorum {t['quorum']})")
    if t["verdict"] == "VOID":
        print("  VERDICT  VOID -- below quorum. Rerun the void seats; this is not a kill.")
        return 4
    if t["verdict"] == "PENDING_ROUND2":
        print("  ROUND 2 REQUIRED -- round 1 is within one vote of the line. "
              "Write CROSSREAD.md (anonymized) and redispatch every seat.")
        return 3
    print(f"  VERDICT  {t['verdict']}  {t['tally']}" + ("  (close)" if t.get("close") else ""))
    if a.apply:
        print("  " + apply(t, venture, run))
    return 0


if __name__ == "__main__":
    sys.exit(main())
