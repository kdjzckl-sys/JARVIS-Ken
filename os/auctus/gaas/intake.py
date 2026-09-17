#!/usr/bin/env python3
"""Tempo intake -- a client CRM export to a working mapping.json. Class C.

WHY THIS EXISTS
`ingest.py --adapter csv` refuses to run without `clients/<id>/mapping.json`,
and that file was hand-written. Which means the paid week looked like this: a
broker says yes on Thursday, the export lands Friday, and the first two days of
a five-day engagement go to reading column names. This closes that gap: point
intake at the raw export and it proposes the mapping, with the evidence for
every column it proposes and a refusal when the export cannot support a
diagnostic at all.

THE THREE THINGS IT REFUSES TO DO
1. **Map a column it has not seen parse as dates.** A column called "Closing"
   full of dollar amounts is not the closing stage. Name evidence proposes a
   column; only the VALUES promote it. Nothing is mapped on its name alone.
2. **Pick silently between two candidates.** Two columns claiming one stage is
   the single most consequential judgement in this file -- "Contacted" versus
   "Last Contacted" is the difference between a first-touch clock and a
   recency field, and taking the wrong one produces a beautiful, wrong report.
   Coverage decides, and the loser is printed and written to intake.json as
   contested. It is the first thing to check on the call.
3. **Return a green on a thin export.** No entry stage, fewer than two usable
   stages, too few deals or too short a window -- the verdict is REFUSE and
   the exit code is non-zero. The call sheet already says to end it when the
   export is genuinely unusable; this is what lets that happen on day one
   instead of in week two, which is the difference between an honest refund
   and a bad month.

It also decides d/m versus m/d per column FROM THE DATA (a value with a
component over 12 settles it) rather than assuming, and reports the columns
where no value ever settles it -- because an export where every date is
ambiguous is one where a US/EU misread silently reorders the entire cycle.

WHAT IT IS NOT
It is not a data-cleanup product. If the answer is that the export cannot carry
a diagnostic, that is the finding and the engagement ends there. Selling a
cleanup project as a diagnostic is how a measurable offer turns into an
implementation project with nothing to prove at the end of it.

Usage
  python intake.py --client acme-realty --file export.csv
  python intake.py --client acme-realty --file export.csv --model re-buyer
  python intake.py --client acme-realty --file export.csv --force     # overwrite
  python intake.py --client acme-realty --file export.csv --dry-run   # write nothing
"""
import argparse
import csv
import io
import os
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import CLIENTS, HERE, parse_day_loose, read_json, today_et, write_json

ALIASES = HERE / "crm-aliases.json"
MODELS = HERE / "cycle-models.json"

# --- the gates. Each is a number the diagnostic genuinely needs, not a taste. ---
DATE_PARSE_RATE = 0.80   # of non-empty values in a column, before it is a date column
MIN_DATED_ROWS = 25      # a stage column under this cannot carry a curve
MIN_ENTRY_DEALS = 40     # below this the survival curve has nothing to fit (call sheet Q2)
MIN_STAGES = 2           # one stage is a timestamp, not a cycle
MIN_SPAN_DAYS = 180      # a window under two quarters has no "own best quarter"
BOOL_MIN_RATE = 0.90     # of non-empty values must be boolean-ish before a column is an arm
COHORT_MAX_DISTINCT = 25
ID_UNIQUE_RATE = 0.98

TRUTHY = {"1", "true", "yes", "y", "t", "on", "checked"}
FALSY = {"0", "false", "no", "n", "f", "off", "unchecked"}


def norm(s):
    """Header text to a comparable key. Strips punctuation and collapses space
    so that `Created_Date`, `created date` and `Created Date (UTC)` agree."""
    s = (s or "").strip().lower()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def name_score(header, alias):
    """How much a header name supports an alias. Exact match outranks
    containment outranks token overlap -- and every score here is only ever a
    PROPOSAL. The values decide."""
    h, a = norm(header), norm(alias)
    if not h or not a:
        return 0.0
    if h == a:
        return 1.0
    if h.startswith(a + " ") or h.endswith(" " + a):
        return 0.85
    if a in h:
        return 0.70
    ht, at = set(h.split()), set(a.split())
    if at and at <= ht:
        return 0.60
    if ht and at and len(ht & at) >= max(2, len(at) - 1):
        return 0.45
    return 0.0


# ------------------------------------------------------------------ sniffing
def sniff(values):
    """Everything intake knows about one column, read from its values only."""
    non_empty = [v for v in values if (v or "").strip()]
    n = len(non_empty)
    out = {
        "rows": len(values), "non_empty": n,
        "date_rate": 0.0, "dated_rows": 0, "distinct": 0,
        "bool_rate": 0.0, "unique_rate": 0.0,
        "dayfirst": False, "order_settled": False,
        "min_day": None, "max_day": None,
    }
    if not n:
        return out
    out["distinct"] = len(set(v.strip() for v in non_empty))
    out["unique_rate"] = round(out["distinct"] / float(n), 4)
    out["bool_rate"] = round(sum(1 for v in non_empty
                                 if v.strip().lower() in TRUTHY
                                 or v.strip().lower() in FALSY) / float(n), 4)

    # d/m versus m/d, decided by evidence. A value whose first numeric component
    # is over 12 can only be a day; one whose second is over 12 can only be a day
    # in the other order. If nothing in the column ever settles it, say so -- an
    # unsettled column read the wrong way reorders the whole cycle.
    first_big = second_big = 0
    for v in non_empty[:4000]:
        m = re.match(r"^(\d{1,2})[-/.](\d{1,2})[-/.]\d{2,4}", v.strip())
        if not m:
            continue
        a, b = int(m.group(1)), int(m.group(2))
        if a > 12:
            first_big += 1
        elif b > 12:
            second_big += 1
    if first_big or second_big:
        out["order_settled"] = True
        out["dayfirst"] = first_big > second_big

    days = []
    sample = non_empty[:4000]
    for v in sample:
        d = parse_day_loose(v, dayfirst=out["dayfirst"])
        if d:
            days.append(d)
    out["date_rate"] = round(len(days) / float(len(sample)), 4) if sample else 0.0
    if days:
        out["min_day"], out["max_day"] = min(days).isoformat(), max(days).isoformat()

    # dated_rows over the WHOLE column, not the sample -- this one is a gate.
    if out["date_rate"] >= DATE_PARSE_RATE:
        out["dated_rows"] = sum(1 for v in non_empty
                                if parse_day_loose(v, dayfirst=out["dayfirst"]))
    return out


def is_date_column(s):
    return s["date_rate"] >= DATE_PARSE_RATE and s["dated_rows"] >= 1


# ------------------------------------------------------------------- mapping
def propose_stages(headers, sniffs, stages, syn):
    """One candidate list per stage, ordered. A candidate must BE a date column;
    the name only ranks it."""
    cands = {}
    for stage in stages:
        aliases = syn.get(stage, [])
        scored = []
        for h in headers:
            s = sniffs[h]
            if not is_date_column(s):
                continue
            best = max([name_score(h, a) for a in aliases] or [0.0])
            if best > 0:
                scored.append({"column": h, "name_score": round(best, 2),
                               "dated_rows": s["dated_rows"],
                               "coverage": round(s["dated_rows"] / float(max(1, s["rows"])), 3)})
        # Name first, then coverage. A near-tie on name is broken by how much of
        # the book the column actually covers -- "Last Contacted" tends to win a
        # name tie and lose on nothing, so coverage is the tiebreak that matters,
        # and the loser is reported rather than dropped.
        scored.sort(key=lambda c: (-c["name_score"], -c["dated_rows"]))
        if scored:
            cands[stage] = scored
    return cands


def resolve(cands):
    """Assign columns to stages, one column to at most one stage."""
    chosen, taken, contested = {}, set(), []
    order = sorted(cands, key=lambda s: -cands[s][0]["name_score"])
    for stage in order:
        for c in cands[stage]:
            if c["column"] in taken:
                continue
            chosen[stage] = c
            taken.add(c["column"])
            runners = [x for x in cands[stage][1:] if x["column"] not in taken][:2]
            if runners:
                contested.append({"stage": stage, "chosen": c, "also_matched": runners})
            break
    return chosen, contested


def pick_id(headers, sniffs):
    """The row identifier. A wrong one is the most expensive mistake in the file
    and the quietest: two deals sharing an id merge into one, which drops the
    deal count and splices two unrelated clocks into a single fake cycle.

    A date column is never eligible, however unique it looks. `Created` in a CRM
    that stamps a time is unique on almost every row and would sail through a
    pure uniqueness test -- and then every pair of deals created in the same
    minute would silently become one deal. If nothing here qualifies, the answer
    is a refusal and a re-export, not the next-most-unique column."""
    named = ["id", "opportunity id", "deal id", "lead id", "person id", "record id",
             "contact id", "uid", "guid", "mls", "mls number", "listing id"]
    best = None
    for h in headers:
        s = sniffs[h]
        if is_date_column(s):
            continue
        if s["non_empty"] < s["rows"] * ID_UNIQUE_RATE or s["unique_rate"] < ID_UNIQUE_RATE:
            continue
        score = max([name_score(h, a) for a in named] or [0.0])
        cand = (score, s["unique_rate"], h)
        if best is None or cand > best:
            best = cand
    return (best[2], round(best[0], 2)) if best else (None, 0.0)


def analyze(client, path, model_id, aliases, models):
    """Everything except writing files, so the tests can call it."""
    model = models.get(model_id)
    if not model:
        raise SystemExit("unknown model %r -- have %s" % (model_id, ", ".join(sorted(models))))
    stages = [s["id"] for s in model["stages"]]

    with io.open(path, "r", encoding="utf-8-sig", errors="replace", newline="") as fh:
        reader = csv.DictReader(fh)
        headers = [h for h in (reader.fieldnames or []) if h and h.strip()]
        rows = list(reader)
    if not headers or not rows:
        raise SystemExit("export has no header row or no data rows -- nothing to map")

    cols = {h: [(r.get(h) or "") for r in rows] for h in headers}
    sniffs = {h: sniff(v) for h, v in cols.items()}

    cands = propose_stages(headers, sniffs, stages, aliases.get("stage_synonyms", {}))
    chosen, contested = resolve(cands)
    id_col, id_conf = pick_id(headers, sniffs)

    stage_columns = {c["column"]: stage for stage, c in chosen.items()}
    used = set(stage_columns)
    if id_col:
        used.add(id_col)

    # Arms: boolean-ish only. A text field is not an arm, and a field that is
    # ALSO a cohort is a tautology waiting to happen -- the learner carries a
    # collinearity detector because that exact mistake shipped here once, and
    # intake's job is not to hand it the same trap twice.
    arm_columns, cohort_columns = {}, {}
    for name, al in (aliases.get("arm_synonyms") or {}).items():
        if name.startswith("_"):          # commentary key, not an arm
            continue
        best = None
        for h in headers:
            if h in used:
                continue
            s = sniffs[h]
            if s["bool_rate"] < BOOL_MIN_RATE or s["distinct"] > 4 or s["non_empty"] == 0:
                continue
            sc = max([name_score(h, a) for a in al] or [0.0])
            if sc > 0 and (best is None or sc > best[0]):
                best = (sc, h)
        if best:
            arm_columns[best[1]] = name
            used.add(best[1])

    for name, al in (aliases.get("cohort_synonyms") or {}).items():
        if name.startswith("_"):
            continue
        best = None
        for h in headers:
            if h in used:
                continue
            s = sniffs[h]
            if not (2 <= s["distinct"] <= COHORT_MAX_DISTINCT) or is_date_column(s):
                continue
            sc = max([name_score(h, a) for a in al] or [0.0])
            if sc > 0 and (best is None or sc > best[0]):
                best = (sc, h)
        if best:
            cohort_columns[best[1]] = name
            used.add(best[1])

    dead = [h for h in headers
            if max([name_score(h, a) for a in
                    (aliases.get("dead_stage_markers") or {}).get("columns", [])] or [0.0]) >= 0.70]

    # Wire the dead-deal column to the model's lost stage. This is not a nicety.
    # `analyze.py` reads `lost_stage` to decide which deals died rather than got
    # slow; without it every dead deal reads as still in flight, the conversion
    # rate cannot be computed at all, and the report loses the one column that
    # proves the cycle was not shortened by quietly dropping the hard deals.
    # A dead marker with no dates in it (a bare `Lost` checkbox) cannot be put on
    # a clock, and that is a stated limitation rather than something to infer.
    lost_stage = model.get("lost_stage")
    lost_col, lost_dateless = None, []
    if lost_stage:
        cands_dead = [h for h in dead if h not in used and is_date_column(sniffs[h])]
        lost_dateless = [h for h in dead if h not in used and not is_date_column(sniffs[h])]
        if cands_dead:
            lost_col = max(cands_dead, key=lambda h: sniffs[h]["dated_rows"])
            stage_columns[lost_col] = lost_stage
            used.add(lost_col)

    crm_guess, crm_hits = None, 0
    hset = set(norm(h) for h in headers)
    for cid, pack in (aliases.get("crm_packs") or {}).items():
        if cid.startswith("_"):
            continue
        hits = sum(1 for f in pack.get("fingerprint", []) if norm(f) in hset)
        if hits > crm_hits:
            crm_guess, crm_hits = cid, hits

    # ---------------------------------------------------------------- gates
    entry = stages[0]
    entry_c = chosen.get(entry)
    usable = [s for s in stages if s in chosen and chosen[s]["dated_rows"] >= MIN_DATED_ROWS]
    thin = [s for s in stages if s in chosen and chosen[s]["dated_rows"] < MIN_DATED_ROWS]

    span_days = 0
    if entry_c:
        s = sniffs[entry_c["column"]]
        if s["min_day"] and s["max_day"]:
            a = date(*[int(x) for x in s["min_day"].split("-")])
            b = date(*[int(x) for x in s["max_day"].split("-")])
            span_days = (b - a).days

    # Monotonicity: a later stage dated before an earlier one is either a
    # backdated record or the wrong column. Either way it is a day-one finding.
    order_viol, order_checked = 0, 0
    if len(usable) >= 2:
        pairs = [(usable[i], usable[i + 1]) for i in range(len(usable) - 1)]
        for r in rows:
            for a_s, b_s in pairs:
                ca, cb = chosen[a_s]["column"], chosen[b_s]["column"]
                da = parse_day_loose(r.get(ca), sniffs[ca]["dayfirst"])
                db = parse_day_loose(r.get(cb), sniffs[cb]["dayfirst"])
                if da and db:
                    order_checked += 1
                    if db < da:
                        order_viol += 1

    unsettled = [c["column"] for c in chosen.values()
                 if not sniffs[c["column"]]["order_settled"]
                 and any(re.match(r"^\d{1,2}[-/.]\d{1,2}[-/.]", (v or "").strip())
                         for v in cols[c["column"]][:400])]

    blockers, warnings = [], []
    if not id_col:
        blockers.append("no unique id column -- every row must carry a stable identifier "
                        "(uniqueness >= %d%%). Add one and re-export." % int(ID_UNIQUE_RATE * 100))
    if not entry_c:
        blockers.append("no column maps to the entry stage %r -- without a clock start there "
                        "is no cycle to measure" % entry)
    elif entry_c["dated_rows"] < MIN_ENTRY_DEALS:
        blockers.append("only %d dated rows at %r; the curve needs >= %d (call sheet Q2)"
                        % (entry_c["dated_rows"], entry, MIN_ENTRY_DEALS))
    if len(usable) < MIN_STAGES:
        blockers.append("%d usable stage column(s); need >= %d. One timestamp is not a cycle"
                        % (len(usable), MIN_STAGES))
    if entry_c and span_days and span_days < MIN_SPAN_DAYS:
        blockers.append("export spans %d days; entitlement is measured against the firm's OWN "
                        "best quarter and needs >= %d days to have quarters to compare"
                        % (span_days, MIN_SPAN_DAYS))

    if thin:
        warnings.append("thin stages (mapped, under %d dated rows, will censor heavily): %s"
                        % (MIN_DATED_ROWS, ", ".join(thin)))
    missing = [s for s in stages if s not in chosen]
    if missing:
        warnings.append("no column found for: %s" % ", ".join(missing))
    if contested:
        warnings.append("%d stage(s) had more than one candidate -- confirm before the report"
                        % len(contested))
    if unsettled:
        warnings.append("ambiguous d/m vs m/d (no value in the column ever settles it): %s "
                        "-- confirm the locale with the client" % ", ".join(unsettled))
    if order_checked and order_viol:
        warnings.append("%d of %d stage pairs run backwards (%.1f%%) -- backdated records or "
                        "the wrong column" % (order_viol, order_checked,
                                              100.0 * order_viol / order_checked))
    if lost_col:
        warnings.append("dead deals wired: %r -> %r (%d dated). They are excluded from the "
                        "cycle figure and counted in conversion, which is the column that "
                        "proves the cycle was not shortened by dropping hard deals."
                        % (lost_col, lost_stage, sniffs[lost_col]["dated_rows"]))
    elif lost_dateless:
        blockers.append("dead-deal marker %s carries no dates, so a death cannot be placed on "
                        "the clock. Without it every dead deal reads as still in flight and "
                        "there is no conversion rate to print beside the cycle time. Re-export "
                        "with the date the deal was marked lost." % ", ".join(lost_dateless))
    elif lost_stage:
        blockers.append("no dead-deal column found. Every opportunity that died will read as "
                        "still open, the conversion rate cannot be computed, and the cycle "
                        "figure loses the check that keeps it honest. Export the lost/archived "
                        "date, or say explicitly that this CRM does not record one.")
    if not arm_columns:
        warnings.append("no arm columns found -- the learner will have nothing to split on and "
                        "every plan line will be a structural prior, never 'measured'")

    verdict = "REFUSE" if blockers else ("USABLE" if not warnings else "USABLE WITH WARNINGS")

    mapping = {
        "_generated_by": "intake.py %s" % today_et().isoformat(),
        "_model": model_id,
        "_review": "PROPOSED, not confirmed. Every entry below was inferred from column names "
                   "and values. Read it against the export before the diagnostic runs.",
        "id_column": id_col,
        "stage_columns": stage_columns,
        "arm_columns": arm_columns,
        "cohort_columns": cohort_columns,
        "_dayfirst": {c["column"]: sniffs[c["column"]]["dayfirst"] for c in chosen.values()},
        "_provenance": {stage: {"column": c["column"], "name_score": c["name_score"],
                                "dated_rows": c["dated_rows"], "coverage": c["coverage"],
                                "order_settled": sniffs[c["column"]]["order_settled"]}
                        for stage, c in chosen.items()},
    }
    intake = {
        "client": client, "export": str(path), "model": model_id,
        "intake_at": today_et().isoformat(),
        "rows": len(rows), "columns": len(headers),
        "verdict": verdict, "blockers": blockers, "warnings": warnings,
        "id_column": id_col, "id_name_score": id_conf,
        "crm_guess": ({"pack": crm_guess, "fingerprint_hits": crm_hits,
                       "note": "UNVERIFIED pack -- a hint, never a mapping"}
                      if crm_guess else None),
        "stages_mapped": chosen,
        "stages_usable": usable, "stages_thin": thin, "stages_missing": missing,
        "contested": contested,
        "entry_stage": entry, "entry_dated_rows": entry_c["dated_rows"] if entry_c else 0,
        "span_days": span_days,
        "order_violations": {"checked": order_checked, "backwards": order_viol},
        "ambiguous_locale_columns": unsettled,
        "dead_deal_columns": dead,
        "lost_stage_column": lost_col,
        "dead_markers_without_dates": lost_dateless,
        "unmapped_columns": [h for h in headers if h not in used],
        "column_sniff": sniffs,
    }
    return mapping, intake, stages, chosen


def main():
    ap = argparse.ArgumentParser(description="Tempo intake -- CRM export to mapping.json")
    ap.add_argument("--client", required=True)
    ap.add_argument("--file", required=True, help="the raw CRM export (csv)")
    ap.add_argument("--model", default="re-listing")
    ap.add_argument("--force", action="store_true", help="overwrite an existing mapping.json")
    ap.add_argument("--dry-run", action="store_true", help="print the proposal, write nothing")
    args = ap.parse_args()

    aliases = read_json(ALIASES) or {}
    models = (read_json(MODELS) or {}).get("models", {})
    path = Path(args.file)
    if not path.exists():
        sys.exit("no export at %s" % path)

    mapping, intake, stages, chosen = analyze(args.client, path, args.model, aliases, models)

    print("intake %s -- %s" % (args.client, path.name))
    crm = intake["crm_guess"]
    print("  %d rows x %d columns | model %s%s"
          % (intake["rows"], intake["columns"], args.model,
             " | looks like %s (unverified)" % crm["pack"] if crm else ""))
    print("  id column: %s" % (intake["id_column"] or "NONE FOUND"))
    print("  stages:")
    for s in stages:
        c = chosen.get(s)
        if not c:
            print("    %-24s --" % s)
        else:
            flag = "  <- thin" if c["dated_rows"] < MIN_DATED_ROWS else ""
            print("    %-24s %-32s %5d dated  %3d%% cov%s"
                  % (s, c["column"][:32], c["dated_rows"],
                     round(c["coverage"] * 100), flag))
    if mapping["arm_columns"]:
        print("  arms:    " + ", ".join("%s -> %s" % (k, v)
                                        for k, v in mapping["arm_columns"].items()))
    if mapping["cohort_columns"]:
        print("  cohorts: " + ", ".join("%s -> %s" % (k, v)
                                        for k, v in mapping["cohort_columns"].items()))
    for c in intake["contested"]:
        print("  CONTESTED %s: took %r over %s"
              % (c["stage"], c["chosen"]["column"],
                 ", ".join(repr(x["column"]) for x in c["also_matched"])))
    for w in intake["warnings"]:
        print("  warn  %s" % w)
    for b in intake["blockers"]:
        print("  BLOCK %s" % b)
    print("  VERDICT: %s" % intake["verdict"])

    if args.dry_run:
        print("  (dry run -- nothing written)")
        return 1 if intake["blockers"] else 0

    cdir = CLIENTS / args.client
    cdir.mkdir(parents=True, exist_ok=True)
    write_json(cdir / "intake.json", intake)
    print("  -> %s" % (cdir / "intake.json"))

    target = cdir / "mapping.json"
    if intake["blockers"]:
        write_json(cdir / "mapping.proposed.json", mapping)
        print("  -> %s (NOT mapping.json -- the export did not clear the gates)"
              % (cdir / "mapping.proposed.json"))
        return 1
    if target.exists() and not args.force:
        write_json(cdir / "mapping.proposed.json", mapping)
        print("  mapping.json already exists and was left alone; proposal written to "
              "mapping.proposed.json (--force to overwrite)")
        return 0
    write_json(target, mapping)
    print("  -> %s" % target)
    print("  next: python gaas.py run --client %s --adapter csv --model %s"
          % (args.client, args.model))
    return 0


if __name__ == "__main__":
    sys.exit(main())
