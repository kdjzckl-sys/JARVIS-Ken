#!/usr/bin/env python3
"""Tests for the calls.jsonl merge. Class C, no network, no fixtures on disk.

WHAT THIS PROTECTS
------------------
`refresh_ground_truth()` rewrites the whole ground-truth store on every call.
That is safe only as long as every row it cannot rebuild from source is carried
forward, and there are now TWO such kinds:

  logged-teardown   typed by Kenneth into log_rep.py after a real call.
  logged            written the instant the disposition key was pressed, by
                    jarvis-ui lib/afferentStore.ts. It holds the exact hour, the
                    gatekeeper key he chose, and his note before the CSV's
                    shorthand -- strictly more than any re-mine can recover.

Losing one of those is a SILENT loss: the write succeeds, the file still looks
healthy, and the only symptom is a number that stopped climbing. That is the
same shape as the phone_verified wipe (a BOM made the reader throw, the store
rebuilt, the flags were gone and nothing errored) and as the ground-truth store
that sat at 0 bytes for three months.

So the merge's two invariants are pinned here:
  1. a live `logged` row SURVIVES a refresh, even when mine() re-derives the
     same call from the CSV;
  2. the CARRIED row wins that collision, not the re-derivation -- otherwise a
     live capture is silently downgraded to a reconstruction of itself.

  python bin/trainer/test_refresh.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mine  # noqa: E402

FAILS = []


def check(name, got, want):
    if got != want:
        FAILS.append(f"{name}\n      got:  {got!r}\n      want: {want!r}")


def run_refresh(existing, mined):
    """Drive refresh_ground_truth() with no filesystem and no lambo log."""
    written = {}
    saved = (mine.read_jsonl, mine.write_jsonl_atomic, mine.write_json_atomic,
             mine.mine, mine.segment_index, mine.load_deals,
             mine.build_objection_library)
    mine.read_jsonl = lambda _p: [dict(r) for r in existing]
    mine.write_jsonl_atomic = lambda _p, rows: written.update(rows=rows)
    mine.write_json_atomic = lambda _p, obj: None
    mine.mine = lambda: [dict(r) for r in mined]
    mine.segment_index = lambda _d: {}
    mine.load_deals = lambda: []
    mine.build_objection_library = lambda rows: {}
    try:
        total, added = mine.refresh_ground_truth()
    finally:
        (mine.read_jsonl, mine.write_jsonl_atomic, mine.write_json_atomic,
         mine.mine, mine.segment_index, mine.load_deals,
         mine.build_objection_library) = saved
    return written.get("rows", []), total, added


LIVE = {
    "date": "2026-09-17", "company": "Acme Realty", "disposition": "gatekeeper",
    "gk_outcome": "deflect-email", "objections": [], "segment": "",
    "hour": 14, "cohort": "bmw-re-nj", "method": "logged", "confidence": "high",
    "evidence": "front desk said to send an email instead",
    "outcome_source": "call-disposition",
}
# What mine() reconstructs for the SAME call out of the CSV note. Lossier: the
# note has been through the 8-column log and the gk key came back as a guess.
REMINED = dict(LIVE, gk_outcome="unknown", evidence="send an email", hour=None)

TEARDOWN = {
    "date": "2026-09-15", "company": "Harbor Title", "disposition": "conversation",
    "gk_outcome": "n/a", "objections": [], "segment": "title", "hour": 10,
    "cohort": "", "method": "logged-teardown", "confidence": "high",
    "evidence": "walked the whole pitch, asked for pricing",
}
MINED_ONLY = {
    "date": "2026-09-10", "company": "Borough Brokers", "disposition": "voicemail",
    "gk_outcome": "n/a", "objections": [], "segment": "re-brokerage", "hour": None,
    "cohort": "", "method": "mined-prose", "confidence": "high",
    "evidence": "left vm",
    # mine() stamps this on every row it emits. The archaeology is described by
    # `method`; `outcome_source` describes the EVENT, and a voicemail is external
    # reality whether a regex or a keystroke recorded it.
    "outcome_source": "call-disposition",
}


def main():
    # 1. A live row survives a refresh that also re-derives the same call.
    rows, total, _ = run_refresh([LIVE, TEARDOWN], [REMINED, MINED_ONLY])
    check("no row is lost", total, 3)
    check("the live call is still there",
          sum(1 for r in rows if r["company"] == "Acme Realty"), 1)
    check("a teardown carried without a source gets one",
          next(r for r in rows if r["method"] == "logged-teardown")
          .get("outcome_source"), "call-disposition")
    check("the teardown is still there",
          sum(1 for r in rows if r["method"] == "logged-teardown"), 1)
    check("the mined-only row is still there",
          sum(1 for r in rows if r["company"] == "Borough Brokers"), 1)

    # 2. The CARRIED row wins the collision — the keystroke outranks the regex.
    acme = next(r for r in rows if r["company"] == "Acme Realty")
    check("the gatekeeper key Kenneth pressed survives", acme["gk_outcome"], "deflect-email")
    check("the unshortened note survives", acme["hour"], 14)

    # 3. Mined rows are still recomputed from source, not frozen.
    rows2, _, _ = run_refresh(
        [dict(MINED_ONLY, evidence="STALE")],
        [dict(MINED_ONLY, evidence="left vm, better regex")])
    check("a mined row is re-derived, not carried",
          next(r for r in rows2 if r["company"] == "Borough Brokers")["evidence"],
          "left vm, better regex")

    # 4. The blanks a live capture leaves are backfilled by the ONE Python
    #    implementation, never guessed in TypeScript.
    rows3, _, _ = run_refresh([dict(LIVE, evidence="told me to send an email")], [])
    filled = rows3[0]
    check("objections are backfilled here", filled["objections"], ["send-me-an-email"])
    check("segment is backfilled here", bool(filled["segment"]), True)

    # 5. A row already carrying annotations is never overwritten by the regex.
    rows4, _, _ = run_refresh(
        [dict(LIVE, objections=["hand-labelled"], segment="title")], [])
    check("an existing annotation is left alone", rows4[0]["objections"], ["hand-labelled"])
    check("an existing segment is left alone", rows4[0]["segment"], "title")

    # 6. Deterministic order, so one live capture does not reshuffle the file.
    rows5, _, _ = run_refresh([LIVE, TEARDOWN], [MINED_ONLY])
    check("rows come out date-sorted",
          [r["date"] for r in rows5],
          sorted(r["date"] for r in rows5))

    # 7. Provenance is stated on every row, in os/afferent.py's vocabulary.
    check("every row names its source",
          sorted({r.get("outcome_source") for r in rows5}), ["call-disposition"])

    if FAILS:
        print("\n  FAIL\n")
        for f in FAILS:
            print("    " + f)
        print()
        return 1
    print("\n  refresh merge: all checks pass\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
