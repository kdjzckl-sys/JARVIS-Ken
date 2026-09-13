#!/usr/bin/env python3
"""SOP instrument -- does the procedure actually run?

Class C. Stdlib only, no model, no keys, no network. Free to run on a loop.

WHY THIS EXISTS
---------------
`docs/learning-layers-audit.md` section 3.2 calls `assert_signal_wiring()` the
most reusable artifact in the stack:

    "Nightly, assert that what the human sees matches what the model scores.
     Fail the run -- do not log."

This is that assertion generalised from a scoring path to a *procedure*: assert
that every step an SOP claims to run actually emitted evidence, and fail loudly
when it did not.

It is deliberately NOT a third learning layer. Section 3.4 of the same audit
says not to build one, and it is right -- the two that exist are starved on
outcome density (860 deals, 1 won). This instrument never reads an outcome
label. Its unit of observation is a *step execution*, of which the repo holds
thousands, so it is fully powered from day one.

The failure it is built to catch is the one that audit names twice: a starved
process returns a clean, plausible, green result. Briefs get written, leads get
routed, drafts get staged -- and nothing sends, for months, while every surface
reports success.

WHAT IT DOES
------------
Reads a manifest describing an SOP's stages and preconditions, counts the real
evidence for each from the live stores, and reports:

  BREAK       a stage at zero whose predecessor is not -- the procedure is cut
  STALL       a stage whose count has not moved while upstream supply grew
  CONSTRAINT  the largest absolute drop between consecutive stages
  BLOCKED     a precondition that is false, with the command that clears it

Appends one snapshot per run to `ledger.jsonl` (append-only; this is the only
writer). Drift is the diff between snapshots, not an opinion.

EXIT CODES -- the point is that it raises
  0  every precondition holds and no stage is BREAK
  1  a BREAK or a failed precondition (use in a loop gate: a run that cannot
     send should not report success)
  2  bad manifest / unreadable store

USAGE
  python bin/sop/measure.py outreach-to-booked-appointment
  python bin/sop/measure.py <sop-id> --check       # exit 1 on BREAK, terse
  python bin/sop/measure.py <sop-id> --json        # machine output
  python bin/sop/measure.py <sop-id> --no-ledger   # do not append a snapshot
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
MANIFEST_DIR = HERE / "manifest"
LEDGER = HERE / "ledger.jsonl"

# Every store is read BOM-tolerant. deals.json has been corrupted by a
# PowerShell BOM before (project_deals_bom_verified_wipe) and decoded as cp1252
# by accident; neither should ever take this tool down or, worse, be silently
# counted as an empty store.
ENC = "utf-8-sig"


# --------------------------------------------------------------------------
# store readers -- each returns a count, and each is allowed to fail loudly
# --------------------------------------------------------------------------

class EvidenceError(Exception):
    """A store could not be read. Never silently counted as zero."""


def _resolve(p):
    return Path(p) if os.path.isabs(p) else (REPO / p)


def _load_json(path):
    try:
        return json.loads(path.read_text(encoding=ENC))
    except FileNotFoundError:
        raise EvidenceError("missing store: {}".format(path))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        raise EvidenceError("unreadable store {}: {}".format(path, e))


def _rows(spec):
    doc = _load_json(_resolve(spec["path"]))
    if isinstance(doc, dict):
        doc = doc.get(spec.get("collection", "deals"), doc)
    if not isinstance(doc, list):
        raise EvidenceError("{}: expected a list of records".format(spec["path"]))
    return doc


def ev_deal_stage(spec):
    """Count records in a deal store whose `stage` is in `values`."""
    wanted = set(spec["values"])
    field = spec.get("field", "stage")
    return sum(1 for r in _rows(spec) if r.get(field) in wanted)


def ev_deal_field(spec):
    """Count records where a (possibly nested) field is present and non-empty."""
    path = spec["field"].split(".")
    n = 0
    for r in _rows(spec):
        cur = r
        for seg in path:
            cur = cur.get(seg) if isinstance(cur, dict) else None
            if cur is None:
                break
        if cur not in (None, "", [], {}, False):
            n += 1
    return n


def ev_csv_event(spec):
    """Count rows in an append-only CSV where `column` is in `values`.

    Uses csv.DictReader, not a split -- the lambo log carries note bodies with
    embedded commas and quoted company names ("Acme, LLC"). A naive split
    miscounts those as their own event types, which is exactly how a stage can
    appear to have activity it does not have.
    """
    path = _resolve(spec["path"])
    if not path.exists():
        raise EvidenceError("missing store: {}".format(path))
    since = spec.get("since_days")
    cutoff = (date.today() - timedelta(days=since)) if since else None
    col = spec.get("column", "event")
    wanted = set(spec["values"])
    datecol = spec.get("date_column", "date")
    n = 0
    with path.open(encoding=ENC, newline="") as fh:
        for row in csv.DictReader(fh):
            if row.get(col) not in wanted:
                continue
            if cutoff:
                raw = (row.get(datecol) or "")[:10]
                try:
                    if datetime.strptime(raw, "%Y-%m-%d").date() < cutoff:
                        continue
                except ValueError:
                    continue
            n += 1
    return n


def ev_csv_distinct(spec):
    """Distinct values of `key_column` among matching rows.

    Counting rows overstates a stage whenever one entity emits many events -- a
    lead dragged across the board four times is one meeting, not four.
    """
    path = _resolve(spec["path"])
    if not path.exists():
        raise EvidenceError("missing store: {}".format(path))
    col = spec.get("column", "event")
    wanted = set(spec["values"])
    seen = set()
    with path.open(encoding=ENC, newline="") as fh:
        for row in csv.DictReader(fh):
            if row.get(col) in wanted:
                seen.add((row.get(spec.get("key_column", "company")) or "").strip())
    seen.discard("")
    return len(seen)


def ev_file_glob(spec):
    """Count files matching a glob. An artifact on disk is evidence a step ran."""
    pats = spec.get("patterns") or [spec["pattern"]]
    hits = set()
    for pat in pats:
        hits.update(glob.glob(str(REPO / pat), recursive=True))
    for pat in spec.get("exclude", []):
        hits -= set(glob.glob(str(REPO / pat), recursive=True))
    return len(hits)


def ev_jsonl_field(spec):
    """Count JSONL records where `field` is in `values`.

    A missing file is a true zero here, not an unreadable store: an append-only
    audit log that does not exist means nothing was ever audited.
    """
    path = _resolve(spec["path"])
    if not path.exists():
        return 0
    field = spec["field"]
    wanted = set(spec["values"])
    n = 0
    for line in path.read_text(encoding=ENC).splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get(field) in wanted:
            if spec.get("require_live") and not rec.get("live"):
                continue
            n += 1
    return n


def ev_json_len(spec):
    """Sum the lengths of one or more lists in a JSON document.

    For a store that splits one population across several buckets -- a warm list
    sorted into email-reachable, paste-only and needs-review -- the top of the
    funnel is the sum, not any single bucket. Reading only one bucket makes the
    list look smaller than it is and the drop below it look worse.
    """
    doc = _load_json(_resolve(spec["path"]))
    total = 0
    for key in spec["collections"]:
        cur = doc
        for seg in key.split("."):
            cur = cur.get(seg) if isinstance(cur, dict) else None
            if cur is None:
                break
        if isinstance(cur, list):
            total += len(cur)
        elif cur is not None:
            raise EvidenceError("{}: '{}' is not a list".format(spec["path"], key))
    return total


def ev_json_glob_len(spec):
    """Sum one list across every JSON file matching a glob -- people, not batches.

    `file_glob` counts artifacts, which is the right instrument for "did a step run"
    and the wrong one for "how many people are in the queue": one batch file holding
    fifteen messages counts as 1, and the stage below it then reports a conversion
    rate against a file tally. A stage whose unit is people has to count people.
    """
    pats = spec.get("patterns") or [spec["pattern"]]
    hits = set()
    for pat in pats:
        hits.update(glob.glob(str(REPO / pat), recursive=True))
    for pat in spec.get("exclude", []):
        hits -= set(glob.glob(str(REPO / pat), recursive=True))

    key = spec.get("collection", "messages")
    total = 0
    for path in sorted(hits):
        doc = _load_json(Path(path))
        rows = doc.get(key) if isinstance(doc, dict) else None
        if isinstance(rows, list):
            total += len(rows)
        elif rows is not None:
            raise EvidenceError("{}: '{}' is not a list".format(path, key))
    return total


EVIDENCE = {
    "deal_stage": ev_deal_stage,
    "deal_field": ev_deal_field,
    "json_len": ev_json_len,
    "csv_event": ev_csv_event,
    "csv_distinct": ev_csv_distinct,
    "file_glob": ev_file_glob,
    "jsonl_field": ev_jsonl_field,
    "json_glob_len": ev_json_glob_len,
}


# --------------------------------------------------------------------------
# preconditions -- the things that make every downstream stage impossible
# --------------------------------------------------------------------------

def pc_env_set(spec):
    return bool(os.environ.get(spec["var"]))


def pc_json_field_set(spec):
    """True when a config field holds a real value.

    `null` is the fail-closed default in gate.config.json, so this is the
    difference between configured and stubbed.
    """
    try:
        doc = _load_json(_resolve(spec["path"]))
    except EvidenceError:
        return False
    cur = doc
    for seg in spec["field"].split("."):
        cur = cur.get(seg) if isinstance(cur, dict) else None
        if cur is None:
            return False
    return cur not in ("", [], {}, False)


def pc_file_absent(spec):
    return not _resolve(spec["path"]).exists()


def pc_file_present(spec):
    return _resolve(spec["path"]).exists()


def pc_stores_agree(spec):
    """The assert_signal_wiring transplant, and the most valuable check here.

    An append-only event log and a mutable record store are two paths to the
    same fact. Nothing in this repo reconciles them, and the audit in
    `docs/learning-layers-audit.md` names that exact shape -- "a display path
    and a scoring path reading different stores with nothing reconciling them"
    -- as the anatomy of every silent failure it found.

    This replays the log to each entity's latest stage and diffs it against the
    record store. It exists because it fires on real data: Stanton Company
    REALTORS was logged `won` on 2026-08-24 with ACV 3000, flipped twice by the
    board's write-rename bug, corrected twice by hand, and sits in the store as
    `lost` with `next_action: "Onboard"` still attached.

    Returns (ok, detail) -- the detail is computed, not written in the manifest,
    because the disagreement is what you need to read and it changes every run.
    """
    log = _resolve(spec["log_path"])
    if not log.exists():
        return False, "missing log: {}".format(log)

    stage_col = spec.get("stage_column", "to_stage")
    key_col = spec.get("key_column", "company")
    tracked = set(spec.get("tracked_stages", []))

    latest = {}
    with log.open(encoding=ENC, newline="") as fh:
        for row in csv.DictReader(fh):
            st = (row.get(stage_col) or "").strip()
            key = (row.get(key_col) or "").strip()
            if key and st and (not tracked or st in tracked):
                latest[key] = st  # append-only: last write wins

    try:
        recs = _rows({"path": spec["store_path"],
                      "collection": spec.get("collection", "deals")})
    except EvidenceError as e:
        return False, str(e)

    store = {(r.get(spec.get("title_field", "title")) or "").strip():
             r.get(spec.get("store_stage_field", "stage"))
             for r in recs}

    only = set(spec.get("only_stages", [])) or None
    gaps = []
    for key, log_stage in sorted(latest.items()):
        if only and log_stage not in only:
            continue
        if key not in store:
            gaps.append("{} (log={}, absent from store)".format(key, log_stage))
        elif store[key] != log_stage:
            gaps.append("{} (log={}, store={})".format(key, log_stage, store[key]))

    if not gaps:
        return True, ""
    return False, "{} entity/entities disagree: {}".format(len(gaps), "; ".join(gaps))


def _get(rec, dotted):
    cur = rec
    for seg in dotted.split("."):
        cur = cur.get(seg) if isinstance(cur, dict) else None
        if cur is None:
            return None
    return cur


def pc_no_contradiction(spec):
    """Catch a record that disagrees with itself.

    `stores_agree` compares two stores and passes when they match -- but two
    stores can agree on a wrong value, and then agreement proves nothing. That
    is not hypothetical: the board's write-rename bug flipped Stanton Company
    REALTORS three times and its final flip landed on `lost` in BOTH the log and
    the store, so they agree perfectly, while the same record still carries
    `acv: 3000` and `next_action: "Onboard"`.

    You do not onboard a lost deal, and you do not book revenue against one. A
    field set that cannot all be true at once is the only evidence left when
    every store has been corrupted the same way.
    """
    try:
        recs = _rows({"path": spec["path"],
                      "collection": spec.get("collection", "deals")})
    except EvidenceError as e:
        return False, str(e)

    label = spec.get("label_field", "title")
    hits = []
    for rule in spec.get("rules", []):
        when_f, when_v = rule["when"]["field"], set(rule["when"]["values"])
        f = rule["forbid"]
        for r in recs:
            if _get(r, when_f) not in when_v:
                continue
            val = _get(r, f["field"])
            bad = (val not in (None, "", [], {}, False)) if f.get("mode", "non_empty") == "non_empty" \
                else (val in set(f.get("values", [])))
            if bad:
                hits.append("{}: {}={} but {}={!r} -- {}".format(
                    _get(r, label), when_f, _get(r, when_f), f["field"], val,
                    rule.get("name", "contradiction")))

    if not hits:
        return True, ""
    return False, "{} record(s) contradict themselves: {}".format(
        len(hits), " | ".join(hits))


PRECONDITION = {
    "env_set": pc_env_set,
    "json_field_set": pc_json_field_set,
    "file_absent": pc_file_absent,
    "file_present": pc_file_present,
    "stores_agree": pc_stores_agree,
    "no_contradiction": pc_no_contradiction,
}


# --------------------------------------------------------------------------
# measurement
# --------------------------------------------------------------------------

def last_snapshot(sop_id):
    if not LEDGER.exists():
        return None
    prev = None
    for line in LEDGER.read_text(encoding=ENC).splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get("sop_id") == sop_id:
            prev = rec
    return prev


def measure(man):
    sop_id = man["sop_id"]
    prev = last_snapshot(sop_id)
    prev_counts = (prev or {}).get("counts", {})
    prev_ts = (prev or {}).get("ts")
    stall_days = man.get("stall_days", 7)

    age_days = None
    if prev_ts:
        try:
            age_days = (datetime.now(timezone.utc)
                        - datetime.fromisoformat(prev_ts)).days
        except ValueError:
            pass

    # Preconditions first. A blocked precondition explains every zero below it,
    # and a conversion rate computed over a gate that denies everything is not a
    # rate -- it is the shape of a number where no process ran.
    pcs = []
    for p in man.get("preconditions", []):
        fn = PRECONDITION.get(p["kind"])
        if fn is None:
            raise EvidenceError("unknown precondition kind: {}".format(p["kind"]))
        res = fn(p)
        # A precondition may return a bool, or (bool, detail) when the reason it
        # failed is computed rather than known when the manifest was written.
        ok, detail = res if isinstance(res, tuple) else (res, "")
        pcs.append({"id": p["id"], "ok": ok,
                    "why": detail or p.get("why", ""),
                    "unblock": p.get("unblock", ""),
                    "scope": p.get("scope", "")})

    stages, counts, errors = [], {}, []
    for st in man["stages"]:
        spec = st["evidence"]
        fn = EVIDENCE.get(spec["kind"])
        if fn is None:
            raise EvidenceError("unknown evidence kind: {}".format(spec["kind"]))
        try:
            n, err = fn(spec), None
        except EvidenceError as e:
            n, err = None, str(e)
            errors.append("{}: {}".format(st["id"], e))
        counts[st["id"]] = n
        stages.append({"id": st["id"], "name": st["name"],
                       "owner": st.get("owner", "-"), "count": n, "error": err,
                       "manual": st.get("manual", False),
                       "prev": prev_counts.get(st["id"])})

    blocked = any(not p["ok"] for p in pcs)
    prior = None
    for s in stages:
        n, p = s["count"], s["prev"]
        s["delta"] = (n - p) if (n is not None and isinstance(p, int)) else None
        s["conv"] = (n / prior * 100.0) if (n is not None and prior) else None
        s["drop"] = (prior - n) if (n is not None and prior is not None) else None

        if n is None:
            s["verdict"] = "UNREADABLE"
        elif n == 0 and prior:
            s["verdict"] = "BREAK"
        elif s["delta"] == 0 and age_days is not None and age_days >= stall_days:
            s["verdict"] = "STALL"
        else:
            s["verdict"] = "OK"
        if n is not None:
            prior = n

    # The constraint is the largest absolute drop, but a BREAK always wins: a cut
    # procedure has no meaningful conversion rates downstream of the cut.
    breaks = [s for s in stages if s["verdict"] == "BREAK"]
    if breaks:
        constraint = breaks[0]["id"]
    else:
        drops = [s for s in stages if s.get("drop")]
        constraint = max(drops, key=lambda s: s["drop"])["id"] if drops else None

    return {"sop_id": sop_id, "title": man.get("title", sop_id),
            "ts": datetime.now(timezone.utc).isoformat(),
            "prev_ts": prev_ts, "age_days": age_days,
            "preconditions": pcs, "stages": stages, "counts": counts,
            "constraint": constraint, "blocked": blocked,
            "breaks": [s["id"] for s in breaks], "errors": errors}


# --------------------------------------------------------------------------
# render
# --------------------------------------------------------------------------

MARK = {"OK": "  ", "BREAK": "!!", "STALL": "~~", "UNREADABLE": "??"}


def render(r):
    out = ["SOP  {}  ({})".format(r["title"], r["sop_id"]),
           "read {}Z".format(r["ts"][:19])
           + ("   last run {}d ago".format(r["age_days"])
              if r["age_days"] is not None else "   first run")]

    out.append("")
    out.append("PRECONDITIONS")
    if not r["preconditions"]:
        out.append("  (none declared)")
    for p in r["preconditions"]:
        line = "  [{}] {}".format("PASS" if p["ok"] else "FAIL", p["id"])
        if not p["ok"] and p["why"]:
            line += "  -- " + p["why"]
        out.append(line)
        if not p["ok"] and p["unblock"]:
            out.append("         unblock: " + p["unblock"])

    out.append("")
    out.append("{:2} {:<26} {:<10} {:>7} {:>7} {:>7}".format(
        "", "STAGE", "OWNER", "COUNT", "DELTA", "CONV"))
    for s in r["stages"]:
        cnt = "ERR" if s["count"] is None else str(s["count"])
        dlt = "" if s["delta"] is None else "{:+d}".format(s["delta"])
        cnv = "" if s["conv"] is None else "{:.1f}%".format(s["conv"])
        star = "*" if s["manual"] else " "
        out.append("{:2} {:<25}{} {:<10} {:>7} {:>7} {:>7}".format(
            MARK.get(s["verdict"], "  "), s["name"][:25], star,
            s["owner"][:9], cnt, dlt, cnv))

    out.append("")
    if r["errors"]:
        out.append("UNREADABLE STORES -- counted as nothing, not as zero:")
        out += ["  " + e for e in r["errors"]]
        out.append("")

    if r["blocked"]:
        failing = [p for p in r["preconditions"] if not p["ok"]]
        fails = [p["id"] for p in failing]
        out.append("BLOCKED   {} precondition(s) fail: {}".format(
            len(fails), ", ".join(fails)))
        # A precondition that gates one channel does not explain a zero on another.
        # Claiming it does sends the operator to fix a credential when the real
        # constraint is a queue nobody worked -- see the Primerica lane, 2026-09-12.
        scoped = [p for p in failing if p.get("scope")]
        if scoped and len(scoped) == len(failing):
            out.append("          These are SCOPED -- they do not explain every zero below:")
            for p in scoped:
                out.append("            {} -- {}".format(p["id"], p["scope"]))
        else:
            out.append("          Every zero below the first failure is explained by it.")
            for p in scoped:
                out.append("          EXCEPT {} -- {}".format(p["id"], p["scope"]))
        out.append("          Conversion under a blocked gate is not a real rate.")
    if r["breaks"]:
        out.append("BREAK     {} -- at zero with supply upstream.".format(
            ", ".join(r["breaks"])))
        out.append("          The procedure is cut here. Steps past the cut never ran.")
    if r["constraint"] and not r["breaks"]:
        out.append("CONSTRAINT  {} -- largest drop. Work this before anything "
                   "downstream.".format(r["constraint"]))
    if not r["blocked"] and not r["breaks"]:
        out.append("OK        every stage has evidence and every precondition holds.")
    out.append("")
    out.append("  * = stage whose owner is Kenneth, not an agent.")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Assert an SOP actually runs. Class C.")
    ap.add_argument("sop_id")
    ap.add_argument("--check", action="store_true",
                    help="terse; exit 1 on BREAK or a failed precondition")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-ledger", action="store_true")
    a = ap.parse_args()

    mf = MANIFEST_DIR / (a.sop_id + ".json")
    if not mf.exists():
        avail = ", ".join(sorted(p.stem for p in MANIFEST_DIR.glob("*.json"))) or "(none)"
        print("no manifest for '{}'. available: {}".format(a.sop_id, avail),
              file=sys.stderr)
        return 2

    try:
        man = json.loads(mf.read_text(encoding=ENC))
        r = measure(man)
    except EvidenceError as e:
        print("manifest/store error: {}".format(e), file=sys.stderr)
        return 2

    if not a.no_ledger:
        LEDGER.parent.mkdir(parents=True, exist_ok=True)
        snap = {"ts": r["ts"], "sop_id": r["sop_id"], "counts": r["counts"],
                "constraint": r["constraint"], "blocked": r["blocked"],
                "breaks": r["breaks"]}
        with LEDGER.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(snap) + "\n")

    if a.json:
        print(json.dumps(r, indent=2))
    elif a.check:
        bad = r["breaks"] + [p["id"] for p in r["preconditions"] if not p["ok"]]
        print("{}: {}".format(r["sop_id"],
                              "FAIL -- " + ", ".join(bad) if bad else "PASS"))
    else:
        print(render(r))

    return 1 if (r["blocked"] or r["breaks"]) else 0


if __name__ == "__main__":
    sys.exit(main())
