#!/usr/bin/env python3
"""gt-adapt.py - read-only [GT] adapters for the two own-outcome sources that live OUTSIDE
areas/content/. Class C: deterministic, no model, no network, no key.

reflect-gt.ps1 reads one JSONL store of posts with an outcome field. Our real outcomes
are written by other OSes, in their own shapes, in their own folders (read-only to forge):

  auctus  os/auctus/inbound/assets.jsonl + inbound.jsonl (TORQUE, inbound.py)
          + areas/content/auctus/performance.jsonl (the /posted store, legacy posts)
          -> bin/loops/mkt/gt/auctus-content.jsonl   outcome = calls_booked   -> aston
  altego  os/altego/attribution/via-snapshot.json (CONTRACT - PRISM's via-readout.mjs
          does not write it yet) + views.json + areas/content/altego/performance.jsonl
          -> bin/loops/mkt/gt/altego-content.jsonl   outcome = outcome_value  -> ferrari/midas/pagani

The derived stores are regenerated whole on every run (they are a VIEW, not a log), hold
no prospect names (inbound `firm` and `how` never leave this script - counts only), and
are written only when their bytes change. Status goes to bin/loops/mkt/gt/STATUS.md.

THE MEASUREMENT RULES, because a scored guess becomes a [GT] lesson that overrides
everything else, so a wrong 0 is worse than a missing one:
  auctus  winner = >= 1 inbound call attributed to the asset (a call is a fact, any age).
          dud    = 0 calls AND the asset is >= MATURE_DAYS old AND the capture layer was
                   provably live in its window (>= 1 inbound row logged on/after it was
                   posted, i.e. somebody arrived and was asked "what made you reach out").
          A legacy /posted row keeps its hand-logged calls_booked; inbound calls fill it
          only when it is still null. Anything else stays null = pending, never 0.
  altego  outcome_value = intake_complete_signed_in for the post's ?via= tag - the only
          column via-readout says a forger cannot fake cheaply.
          winner = >= 1. dud = 0 AND the snapshot was read >= MATURE_DAYS after the post
          AND views.json has views > 0 for that tag. Else null.

Usage:  python -I -B bin/loops/mkt/gt-adapt.py [--check]   (--check: print, write nothing)
"""
import datetime, glob, json, os, sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
# GT_ADAPT_ROOT exists for fixture tests ONLY, and it moves the output too, so a fixture
# run can never write into the real bin/loops/mkt/gt/.
ROOT = os.path.abspath(os.environ.get("GT_ADAPT_ROOT") or os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "bin", "loops", "mkt", "gt")
TODAY = datetime.date.today()
MATURE_DAYS = 14


def P(*a):
    return os.path.join(ROOT, *a)


def rel(p):
    return os.path.relpath(p, ROOT).replace("\\", "/")


def read_jsonl(p):
    if not os.path.exists(p):
        return None
    rows = []
    with open(p, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except ValueError:
                pass
    return rows


def d(s):
    try:
        return datetime.date.fromisoformat(str(s)[:10])
    except Exception:
        return None


def norm_hook(h):
    return " ".join("".join(ch.lower() if ch.isalnum() else " " for ch in (h or "")).split())


def write_if_changed(path, text, check):
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old == text:
        return "unchanged"
    if check:
        return "would write"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return "written"


# --------------------------------------------------------------------------- auctus
def auctus():
    assets_p = P("os", "auctus", "inbound", "assets.jsonl")
    inbound_p = P("os", "auctus", "inbound", "inbound.jsonl")
    legacy_p = P("areas", "content", "auctus", "performance.jsonl")
    posts_dir = P("os", "auctus", "inbound", "posts")
    assets = read_jsonl(assets_p) or []
    inbound = read_jsonl(inbound_p)
    legacy = read_jsonl(legacy_p) or []
    st = {"source": "auctus", "agent": "aston", "inputs": {
        rel(assets_p): len(assets), rel(inbound_p): ("MISSING" if inbound is None else len(inbound)), rel(legacy_p): len(legacy)}}
    inbound = inbound or []
    calls = {}
    for r in inbound:
        a = r.get("asset") or "unattributed"
        if r.get("call") == "yes":
            calls[a] = calls.get(a, 0) + 1
    in_dates = sorted(x for x in (d(r.get("date")) for r in inbound) if x)

    def live_since(posted):
        return posted is not None and any(x >= posted for x in in_dates)

    rows, seen_ids, seen_hooks = [], set(), set()
    # Legacy /posted rows first: their calls_booked was logged by hand and wins.
    for r in legacy:
        rid = r.get("id")
        if not rid or rid in seen_ids:
            continue
        cb = r.get("calls_booked")
        src = r.get("outcome_source") or "posted-store"
        if cb is None and calls.get(rid):
            cb, src = calls[rid], "inbound.py-first-touch"
        rows.append({"id": rid, "posted": r.get("posted"), "platform": r.get("platform"), "hook": r.get("hook") or "",
                     "snapshot": r.get("snapshot"), "calls_booked": cb, "outcome_source": src, "origin": "posted-store"})
        seen_ids.add(rid)
        if r.get("hook"):
            seen_hooks.add(norm_hook(r["hook"]))
    no_text = 0
    for a in assets:
        aid = a.get("id")
        if not aid or aid in seen_ids:
            continue
        if a.get("hook") and norm_hook(a["hook"]) in seen_hooks:
            continue                                  # the same post registered twice, once per writer
        snap = a.get("snapshot")
        if not snap:
            hits = sorted(glob.glob(os.path.join(posts_dir, "*%s*.md" % aid)))
            snap = rel(hits[0]) if hits else None
        if not snap and not a.get("hook"):
            no_text += 1                               # nothing for a reflector to contrast
            continue
        posted = d(a.get("posted"))
        n = calls.get(aid, 0)
        if n > 0:
            cb = n
        elif posted and (TODAY - posted).days >= MATURE_DAYS and live_since(posted):
            cb = 0
        else:
            cb = None
        rows.append({"id": aid, "posted": a.get("posted"), "platform": a.get("channel"), "hook": a.get("hook") or "",
                     "snapshot": snap, "calls_booked": cb, "outcome_source": "inbound.py-first-touch", "origin": "inbound-assets"})
        seen_ids.add(aid)
    measured = [r for r in rows if r["calls_booked"] is not None]
    st.update({"rows": len(rows), "measured": len(measured),
               "winners": sum(1 for r in measured if r["calls_booked"] > 0),
               "duds": sum(1 for r in measured if r["calls_booked"] == 0),
               "assets_without_text": no_text,
               "capture": ("DARK - inbound.jsonl does not exist; every zero is UNMEASURED, so no asset can be a dud"
                           if not os.path.exists(inbound_p) else
                           "live - %d inbound row(s), last %s" % (len(inbound), in_dates[-1] if in_dates else "n/a")),
               "out": "bin/loops/mkt/gt/auctus-content.jsonl"})
    return rows, st


# --------------------------------------------------------------------------- altego
def altego():
    snap_p = P("os", "altego", "attribution", "via-snapshot.json")
    views_p = P("os", "altego", "attribution", "views.json")
    store_p = P("areas", "content", "altego", "performance.jsonl")
    posted = read_jsonl(store_p) or []
    st = {"source": "altego", "agent": "ferrari, midas, pagani", "inputs": {
        rel(snap_p): "present" if os.path.exists(snap_p) else "MISSING",
        rel(views_p): "present" if os.path.exists(views_p) else "missing (optional until a dud is possible)",
        rel(store_p): len(posted)}, "out": "bin/loops/mkt/gt/altego-content.jsonl"}
    if not os.path.exists(snap_p):
        st.update({"rows": 0, "measured": 0, "winners": 0, "duds": 0,
                   "blocked": "via-readout.mjs prints a terminal table only; no file to read. Contract below."})
        return [], st
    try:
        snap = json.load(open(snap_p, encoding="utf-8-sig"))
        by_via = {str(r.get("via")): r for r in snap.get("rows", [])}
        read_at = d(snap.get("read_at"))
    except Exception as ex:
        st.update({"rows": 0, "measured": 0, "winners": 0, "duds": 0, "blocked": "via-snapshot.json unreadable: %s" % ex})
        return [], st
    try:
        views = json.load(open(views_p, encoding="utf-8-sig")) if os.path.exists(views_p) else {}
    except Exception:
        views = {}
    rows, untagged = [], 0
    # ONE TAG, ONE POST. PRISM's README option 1 swaps a single bio link between episodes,
    # so an old reel's clicks land on whichever tag is live. Two posts sharing a tag cannot
    # be told apart: neither is scored, rather than both being credited with the same starts.
    tag_count = {}
    for r in posted:
        if r.get("via"):
            tag_count[r["via"]] = tag_count.get(r["via"], 0) + 1
    shared = sorted(t for t, n in tag_count.items() if n > 1)
    for r in posted:
        via = r.get("via")
        if not via:
            untagged += 1                              # no tag = no attribution = never scored
            continue
        v = by_via.get(via, {})
        signed = v.get("intake_complete_signed_in")
        pd = d(r.get("posted"))
        val = None
        if via in shared:
            signed = None
        if signed is not None and int(signed) > 0:
            val = int(signed)
        elif signed is not None and pd and read_at and (read_at - pd).days >= MATURE_DAYS and int(views.get(via, 0) or 0) > 0:
            val = 0
        rows.append({"id": r.get("id"), "posted": r.get("posted"), "platform": r.get("platform"), "hook": r.get("hook") or "",
                     "snapshot": r.get("snapshot"), "via": via, "views": views.get(via),
                     "landed": v.get("landed"), "intake_start": v.get("intake_start"),
                     "outcome_value": val, "outcome_label": "intake_complete_signed_in",
                     "outcome_source": "via-first-touch"})
    measured = [x for x in rows if x["outcome_value"] is not None]
    st.update({"rows": len(rows), "measured": len(measured), "winners": sum(1 for x in measured if x["outcome_value"] > 0),
               "duds": sum(1 for x in measured if x["outcome_value"] == 0), "posts_without_via": untagged,
               "shared_tags_unscored": ", ".join(shared) or "none", "snapshot_read_at": snap.get("read_at")})
    return rows, st


CONTRACT = """## What the owning OS must change (the contract)

### PRISM (altego) - `os/altego/attribution/via-readout.mjs`
1. Add `--json` (default path `os/altego/attribution/via-snapshot.json`) that writes, in addition to the table:
   `{"read_at": "YYYY-MM-DD", "days": <window>, "attribution": "first-touch",
     "rows": [{"via": "kenneth-ep6", "landed": n, "cta": n, "intake_start": n, "intake_complete": n, "intake_complete_signed_in": n}],
     "truncated": false}`
   Same `clean()` on `via` before writing (stored values are untrusted). No anon_id, no user ids: counts per tag only.
2. Every reel registered with /posted must carry its tag: `log-post.ps1 register -Via kenneth-ep6` (forge added `-Via`
   2026-10-08; it refuses anything that is not `<source>-ep<N>`). One tag per post: a tag shared by two posts (the bio-link
   swap) scores neither. `.claude/commands/posted.md` must pass `--via` through (JARVIS edits it; forge is walled out).
3. Run `via-readout.mjs --json` on a cadence (weekly is enough) so `read_at` advances; a stale snapshot means no dud can be scored.

### TORQUE (auctus) - nothing required; two optional improvements
1. `inbound.py asset --snapshot <path>` (or keep naming post files `os/auctus/inbound/posts/*<asset-id>*.md`) so the reflector
   contrasts the full post, not the 140-char hook. Assets with neither a hook nor a file are skipped (today: the 6 newsletter issues).
2. The capture layer must be live (`inbound.py log` for every inbound, asked "what made you reach out?"). Until inbound.jsonl
   exists, no asset can ever be a dud, so aston's [GT] stays below the 2-winner / 2-dud floor by design.
"""


def main():
    check = "--check" in sys.argv[1:]
    out = []
    for name, fn, path in (("auctus", auctus, os.path.join(OUT, "auctus-content.jsonl")),
                           ("altego", altego, os.path.join(OUT, "altego-content.jsonl"))):
        rows, st = fn()
        if rows:
            text = "".join(json.dumps(r, ensure_ascii=True, sort_keys=True) + "\n" for r in rows)
            st["write"] = write_if_changed(path, text, check)
        else:
            st["write"] = "no rows - store not written"
        out.append(st)
    L = ["# [GT] wiring status - own outcomes outside areas/content/", "",
         "Written by `bin/loops/mkt/gt-adapt.py` (Class C) when it changes; run nightly by reflect-all.ps1 before reflect-gt.",
         "reflect-gt.ps1 emits nothing below 2 winners AND 2 duds per store. A null outcome is pending, never 0.", ""]
    for st in out:
        L.append("## %s -> %s" % (st["source"], st["agent"]))
        L.append("")
        for k, v in st["inputs"].items():
            L.append("- input `%s`: %s" % (k, v))
        for k in ("capture", "blocked", "rows", "measured", "winners", "duds", "assets_without_text", "posts_without_via", "shared_tags_unscored", "snapshot_read_at", "out"):  # not "write": it flips run to run and would churn this file
            if k in st:
                L.append("- %s: %s" % (k, st[k]))
        L.append("")
    L.append(CONTRACT)
    text = "\n".join(L) + "\n"
    res = write_if_changed(os.path.join(OUT, "STATUS.md"), text, check)
    for st in out:
        print("gt-adapt[%s]: rows=%s measured=%s winners=%s duds=%s store=%s%s" % (
            st["source"], st["rows"], st["measured"], st["winners"], st["duds"], st["write"],
            (" BLOCKED: " + st["blocked"]) if st.get("blocked") else (" capture: " + st["capture"] if st.get("capture") else "")))
    print("gt-adapt: STATUS.md %s" % res)


if __name__ == "__main__":
    main()
