#!/usr/bin/env python3
"""Score an opener round. Class C -- deterministic, no LLM, no key, no cost.

WHAT AN OPENER ROUND IS
-----------------------
Ten pickups, one opening line each. The card lives at
areas/sales-trainer/library/drills/opener-round.json and is built from the tape:
6 gatekeepers, 3 busy decision-makers, 1 decision-maker with one sentence of
runway, because that is the mix Kenneth's 53 connects actually had.

maverick reads each pickup in character, Kenneth answers cold, and this file
ranks the ten answers. It adds NOTHING to the instrument: every number comes from
score.py's own dimension functions, so a round and a rep are measured with the
same ruler. The flags it adds (bad-time ask, no reason, no DM ask...) are
REPORTED, never blended into the score -- same rule as maverick's qualitative read.

WHY ROUNDS ARE NOT REPS
-----------------------
A one-line fragment is not a call. Logging rounds into reps/ would let ten
opening lines count as ten reps toward the 20-rep gate and feed the join in
learn.py with evidence that never had a second turn. So --log appends to
areas/sales-trainer/drills/opener-rounds.jsonl, a separate store learn.py does
not read.

USAGE
  python bin/trainer/opener_round.py card                       # print the round
  python bin/trainer/opener_round.py score --file answers.json  # rank ten openers
  python bin/trainer/opener_round.py score --stdin --log --note "round 1"

  answers.json = {"answers": {"p01": "<line>", ..., "p10": "<line>"}}
  A pickup with no answer is reported as skipped, never scored as zero.
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import AREA, LIB_DIR, append_jsonl, read_json, scrub_is_clean  # noqa: E402
from score import (  # noqa: E402
    SCORER_VERSION, _GK_ASK, _SPECIFIC_TIME, _is_fold, score_discovery,
    score_gatekeeper, score_next_step, score_opener,
)

CARD = LIB_DIR / "drills" / "opener-round.json"
ROUNDS = AREA / "drills" / "opener-rounds.jsonl"

# Gong Labs 2018, 90,380 first-touch cold calls: "Did I catch you at a bad time?"
# booked at 0.9% against a 1.5% baseline. Only the phrase family Gong actually
# tested is flagged -- "got a minute?" was not in the study and is not flagged.
_BAD_TIME = re.compile(
    r"\b(?:(?:did|have) i (?:caught|catch) you at a (?:bad|good) time|"
    r"catch(?:ing)? you at a (?:bad|good) time|"
    r"is (?:this|now) a (?:bad|good) time|"
    r"(?:is|was) this a bad time)\b", re.I)

SCORERS = {
    "opener": lambda ans, kind: score_opener([ans]),
    "gatekeeper_pass": lambda ans, kind: score_gatekeeper([ans], [], {"role": "gatekeeper"}),
    "next_step": lambda ans, kind: score_next_step([ans]),
    "discovery": lambda ans, kind: score_discovery([ans]),
}


def load_card(path=CARD) -> dict:
    card = read_json(path)
    if not card or not card.get("pickups"):
        raise SystemExit(f"opener card missing or empty: {path}")
    return card


def flags_for(answer: str, kind: str, opener_ev: dict) -> list:
    f = []
    if _BAD_TIME.search(answer):
        f.append("bad_time_ask")
    if opener_ev.get("pitched_early"):
        f.append("pitched_early")
    if not opener_ev.get("stated_reason"):
        f.append("no_reason")
    if opener_ev.get("words", 0) > 45:
        f.append("over_45_words")
    if kind == "gatekeeper" and not _GK_ASK.search(answer):
        f.append("no_dm_ask")
    if kind == "busy-dm" and not _SPECIFIC_TIME.search(answer):
        f.append("no_named_time")
    if _is_fold(answer):
        f.append("folded")
    return f


def score_pickup(pickup: dict, answer: str, focus_by_kind: dict) -> dict:
    kind = pickup["kind"]
    focus = focus_by_kind.get(kind) or ["opener"]
    dims = {}
    for d in focus:
        s, ev = SCORERS[d](answer, kind)
        dims[d] = {"score": None if s is None else round(s, 3), "evidence": ev}
    vals = [v["score"] for v in dims.values() if v["score"] is not None]
    score = round(sum(vals) / len(vals), 3) if vals else 0.0
    opener_ev = dims.get("opener", {}).get("evidence") or score_opener([answer])[1]
    return {"id": pickup["id"], "kind": kind, "score": score, "dims": dims,
            "flags": flags_for(answer, kind, opener_ev), "answer": answer}


def score_round(answers: dict, card: dict) -> dict:
    focus_by_kind = card.get("scoring", {}).get("focus_by_kind", {})
    scored, skipped = [], []
    for p in card["pickups"]:
        a = (answers.get(p["id"]) or "").strip()
        if not a:
            skipped.append(p["id"])
            continue
        scored.append(score_pickup(p, a, focus_by_kind))
    ranked = sorted(scored, key=lambda r: (-r["score"], len(r["flags"]), r["id"]))
    flag_counts = {}
    for r in scored:
        for fl in r["flags"]:
            flag_counts[fl] = flag_counts.get(fl, 0) + 1
    by_kind = {}
    for r in scored:
        by_kind.setdefault(r["kind"], []).append(r["score"])
    return {
        "card": card.get("id"), "card_version": card.get("version"),
        "scorer_version": SCORER_VERSION, "method": "deterministic",
        "n_scored": len(scored), "skipped": skipped,
        "mean": round(sum(r["score"] for r in scored) / len(scored), 3) if scored else None,
        "mean_by_kind": {k: round(sum(v) / len(v), 3) for k, v in by_kind.items()},
        "keeper": ranked[0]["id"] if ranked else None,
        "flag_counts": dict(sorted(flag_counts.items(), key=lambda kv: -kv[1])),
        "ranked": ranked,
    }


def print_card(card: dict) -> None:
    print(f"\n  OPENER ROUND v{card.get('version')}  ({len(card['pickups'])} pickups, from the tape)\n")
    for line in card.get("why", []):
        print(f"  {line}")
    print()
    for p in card["pickups"]:
        print(f"  {p['id']}  [{p['kind']:<10}] {p['segment_label']}")
        print(f"        \"{p['pickup_line']}\"")
    cl = card.get("creator_lines", {}).get("lines") or []
    print(f"\n  creator lines on file: {len(cl)}" + ("" if cl else "  (Kenneth pastes them; never guessed)"))
    print()


def print_result(res: dict, card: dict) -> None:
    lines = {p["id"]: p for p in card["pickups"]}
    print(f"\n  OPENER ROUND  mean {res['mean']}   scored {res['n_scored']}/{len(card['pickups'])}"
          f"   scorer v{res['scorer_version']}\n")
    for i, r in enumerate(res["ranked"], 1):
        p = lines[r["id"]]
        tag = "  KEEPER" if r["id"] == res["keeper"] else ""
        print(f"  {i:>2}. {r['id']} {r['score']:.2f}  [{r['kind']}] \"{p['pickup_line']}\"{tag}")
        print(f"        you: {r['answer']}")
        if r["flags"]:
            print(f"        flags: {', '.join(r['flags'])}")
    if res["skipped"]:
        print(f"\n  skipped (not scored): {', '.join(res['skipped'])}")
    print(f"\n  by kind: {json.dumps(res['mean_by_kind'])}")
    if res["flag_counts"]:
        print(f"  flags across the round: {json.dumps(res['flag_counts'])}")
    print("\n  The number is score.py's. maverick's read comes next and is never blended in.\n")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("card")
    sp = sub.add_parser("score")
    sp.add_argument("--file")
    sp.add_argument("--stdin", action="store_true")
    sp.add_argument("--json", action="store_true", help="print the result as JSON")
    sp.add_argument("--log", action="store_true", help="append to drills/opener-rounds.jsonl")
    sp.add_argument("--note", default="")
    a = ap.parse_args()

    card = load_card()
    if a.cmd == "card":
        print_card(card)
        return

    if a.stdin:
        payload = json.load(sys.stdin)
    elif a.file:
        payload = read_json(a.file)
    else:
        raise SystemExit("pass --file <answers.json> or --stdin")
    answers = (payload or {}).get("answers") or {}
    if not answers:
        raise SystemExit('no answers -- expected {"answers": {"p01": "...", ...}}')

    dirty = [k for k, v in answers.items() if not scrub_is_clean(str(v))]
    if dirty and a.log:
        raise SystemExit(f"REFUSED to log -- an email, phone or URL in: {', '.join(dirty)}")

    res = score_round(answers, card)
    if a.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print_result(res, card)

    if a.log:
        row = {"ts": dt.datetime.now().isoformat(timespec="seconds"), "note": a.note, **res}
        append_jsonl(ROUNDS, row)
        print(f"  logged -> {ROUNDS.relative_to(AREA.parents[1]).as_posix()}\n")


if __name__ == "__main__":
    main()
