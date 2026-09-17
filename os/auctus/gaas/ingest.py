#!/usr/bin/env python3
"""Tempo ingest. Class C.

Turns a client's CRM export (or Auctus's own pipeline log) into two canonical
stores under clients/<client>/:

  events.jsonl   one row per STAGE ENTRY   {deal_id, at, stage}
  deals.jsonl    one row per deal          {deal_id, arms{}, cohort{}, last_seen}
  arrival.json   what actually landed, counted

arrival.json exists because of docs/learning-layers-audit.md: both prior
learning layers in this stack failed upstream of the maths, in whether the data
arrived at all, and both failures were invisible because a starved learner
returns a clean green result. So the ingest counts what it wrote, every run,
and seam_check.py raises on it. Instrument arrival, not just math.

Adapters
  --adapter lambo    Auctus's own pipeline: areas/auctus/lambo/{deals.json,log.csv}
  --adapter csv      a client CRM export: one row per deal, one date column per
                     stage, described by the client's mapping.json

Usage
  python ingest.py --client auctus-re --adapter lambo
  python ingest.py --client acme-realty --adapter csv --file export.csv
"""
import argparse
import csv
import io
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (CLIENTS, REPO, parse_day, parse_day_loose, read_json,
                  today_et, write_json, write_jsonl)


# ============================================================ lambo adapter
def adapter_lambo(_args):
    """Auctus's own RE pipeline. deals.json holds the current stage and the
    created date; log.csv is an append-only stage-change journal.

    The two disagree sometimes -- `project_deals_stage_reconciler_lost_absorbing`
    is this exact repo learning that a correction LOGGED is not a correction
    APPLIED. So we take stage ENTRIES from the log where the log has them, fall
    back to deals.json `created` for the sourced entry, and count the
    disagreements rather than silently picking a winner.
    """
    store = read_json(REPO / "areas/auctus/lambo/deals.json", default={}) or {}
    deals = store if isinstance(store, list) else store.get("deals", [])
    by_title = {}
    for d in deals:
        t = (d.get("title") or "").strip()
        if t:
            by_title[t] = d

    log_path = REPO / "areas/auctus/lambo/log.csv"
    rows = []
    with io.open(log_path, "r", encoding="utf-8-sig", errors="replace", newline="") as fh:
        rows = list(csv.DictReader(fh))

    VALID = {"sourced", "contacted", "replied", "meeting", "proposal", "won", "lost"}

    events = []
    unmatched = 0
    for r in rows:
        if (r.get("event") or "").strip() != "stage-change":
            continue
        to = (r.get("to_stage") or "").strip().lower()
        if to not in VALID:
            continue
        day = parse_day(r.get("date"))
        company = (r.get("company") or "").strip()
        if not day or not company:
            continue
        d = by_title.get(company)
        if not d:
            unmatched += 1
            deal_id = "unmatched:" + company.lower().replace(" ", "-")
        else:
            deal_id = d.get("id") or company.lower().replace(" ", "-")
        events.append({"deal_id": deal_id, "at": day.isoformat(), "stage": to})

    # The sourced entry. The log only records it for 67 deals; deals.json has a
    # `created` date for all of them and that is the true clock start.
    seen_sourced = {e["deal_id"] for e in events if e["stage"] == "sourced"}
    for d in deals:
        did = d.get("id")
        created = parse_day(d.get("created"))
        if did and created and did not in seen_sourced:
            events.append({"deal_id": did, "at": created.isoformat(), "stage": "sourced"})

    # Arms. These are OBSERVATIONAL -- nobody randomised them, so the learner
    # will report association and must never be read as causation. Recorded
    # honestly rather than dressed up.
    routed = defaultdict(set)
    for r in rows:
        if (r.get("event") or "").strip() == "routed":
            company = (r.get("company") or "").strip()
            ch = (r.get("to_stage") or r.get("source") or "").strip().lower()
            if company and ch:
                routed[company].add(ch)

    deal_rows = []
    for d in deals:
        did = d.get("id")
        if not did:
            continue
        title = (d.get("title") or "").strip()
        ch = d.get("channels") or {}
        qual = d.get("qual") or {}
        band = (qual.get("band") or "").lower()
        deal_rows.append({
            "deal_id": did,
            "title": title,
            "arms": {
                "phone_verified": bool((ch.get("phone") or "").strip()),
                "channel_cruise": "cruise" in routed.get(title, set()),
                "intent_hot": band in ("hot", "warm"),
            },
            "cohort": {
                "source": (d.get("source") or "").split(":")[0] or "unknown",
                "band": band or "unbanded",
            },
        })

    return events, deal_rows, {"log_rows": len(rows), "deals_in_store": len(deals),
                               "log_companies_not_in_store": unmatched}


# ============================================================== csv adapter
def adapter_csv(args):
    """A client CRM export: one row per deal, one date column per stage.

    Every CRM on the market can produce this and none of them agree on column
    names, so the client's mapping.json does the translation:

      {"id_column": "Opportunity ID",
       "stage_columns": {"Created Date": "lead", "First Contact": "contacted"},
       "arm_columns":   {"Auto Responder": "speed_to_lead"},
       "cohort_columns":{"Lead Source": "source"}}
    """
    cdir = CLIENTS / args.client
    mapping = read_json(cdir / "mapping.json")
    if not mapping:
        sys.exit("no mapping.json at %s -- the csv adapter cannot guess column names" % cdir)

    path = Path(args.file) if args.file else (cdir / "export.csv")
    if not path.exists():
        sys.exit("no export at %s" % path)

    id_col = mapping["id_column"]
    stage_cols = mapping["stage_columns"]
    arm_cols = mapping.get("arm_columns", {})
    cohort_cols = mapping.get("cohort_columns", {})
    dayfirst = mapping.get("_dayfirst", {})
    truthy = {"1", "true", "yes", "y", "t", "on"}

    # Client exports are parsed LOOSELY and our own stores strictly. `parse_day`
    # takes ISO and nothing else, which is right for a file we wrote and wrong
    # for one a CRM wrote -- `03/14/2025 9:41 AM` would return None on every row
    # and the ingest would refuse on a perfectly good export, reading as "your
    # data is unusable" when the truth is "our parser is narrow". So: loose here,
    # and COUNT the cells that still did not parse, because a format this missed
    # must show up in arrival.json rather than as a quietly shorter curve.
    unparsed = Counter()

    events, deal_rows = [], []
    with io.open(path, "r", encoding="utf-8-sig", errors="replace", newline="") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in [id_col] + list(stage_cols) if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit("mapping.json names columns the export does not have: %s" % missing)
        for r in reader:
            did = (r.get(id_col) or "").strip()
            if not did:
                continue
            for col, stage in stage_cols.items():
                raw = (r.get(col) or "").strip()
                day = parse_day_loose(raw, dayfirst=bool(dayfirst.get(col)))
                if day:
                    events.append({"deal_id": did, "at": day.isoformat(), "stage": stage})
                elif raw:
                    unparsed[col] += 1
            deal_rows.append({
                "deal_id": did,
                "title": did,
                "arms": {arm: (r.get(col) or "").strip().lower() in truthy
                         for col, arm in arm_cols.items()},
                "cohort": {name: (r.get(col) or "").strip() or "unknown"
                           for col, name in cohort_cols.items()},
            })
    return events, deal_rows, {"export": str(path), "rows": len(deal_rows),
                               "unparsed_date_cells": dict(unparsed)}


ADAPTERS = {"lambo": adapter_lambo, "csv": adapter_csv}


# ==================================================================== main
def main():
    ap = argparse.ArgumentParser(description="Tempo ingest -- CRM export to canonical stores")
    ap.add_argument("--client", required=True)
    ap.add_argument("--adapter", required=True, choices=sorted(ADAPTERS))
    ap.add_argument("--file", help="csv adapter: path to the export")
    args = ap.parse_args()

    cdir = CLIENTS / args.client
    cdir.mkdir(parents=True, exist_ok=True)

    events, deal_rows, extra = ADAPTERS[args.adapter](args)

    # Dedupe stage entries: FIRST entry into a stage is the one that counts. A
    # deal bounced back and forth by a board bug (this has happened here -- won
    # -> lost -> won in eight days) must not create a second clock start.
    first = {}
    for e in events:
        k = (e["deal_id"], e["stage"])
        if k not in first or e["at"] < first[k]["at"]:
            first[k] = e
    events = sorted(first.values(), key=lambda e: (e["deal_id"], e["at"], e["stage"]))

    write_jsonl(cdir / "events.jsonl", events)
    write_jsonl(cdir / "deals.jsonl", deal_rows)

    per_stage = Counter(e["stage"] for e in events)
    per_deal = Counter(e["deal_id"] for e in events)
    arm_counts = {}
    for d in deal_rows:
        for arm, on in (d.get("arms") or {}).items():
            c = arm_counts.setdefault(arm, {"on": 0, "off": 0})
            c["on" if on else "off"] += 1

    arrival = {
        "client": args.client,
        "adapter": args.adapter,
        "ingested_at": today_et().isoformat(),
        "events_written": len(events),
        "deals_written": len(deal_rows),
        "deals_with_2plus_stages": sum(1 for v in per_deal.values() if v >= 2),
        "events_per_stage": dict(per_stage),
        "arm_balance": arm_counts,
        "adapter_notes": extra,
    }
    write_json(cdir / "arrival.json", arrival)

    if not events:
        sys.exit("INGEST PRODUCED ZERO EVENTS -- refusing to report green on an empty store")

    print("ingest %s [%s]" % (args.client, args.adapter))
    print("  events %d over %d deals | %d deals have 2+ stages"
          % (len(events), len(per_deal), arrival["deals_with_2plus_stages"]))
    for s, n in per_stage.most_common():
        print("    %-22s %5d" % (s, n))
    print("  arm balance (on/off):")
    for arm, c in sorted(arm_counts.items()):
        print("    %-22s %5d / %-5d %s" % (arm, c["on"], c["off"],
              "<- DEGENERATE, cannot learn" if min(c["on"], c["off"]) == 0 else ""))
    bad = (extra or {}).get("unparsed_date_cells") or {}
    if bad:
        print("  UNPARSED DATE CELLS -- a format this parser does not read, not missing data:")
        for col, n in sorted(bad.items(), key=lambda kv: -kv[1]):
            print("    %-30s %5d cells" % (col[:30], n))
        print("    Fix the parser or the export. Do NOT report a curve fitted around them.")
    print("  -> %s" % (cdir / "arrival.json"))


if __name__ == "__main__":
    main()
