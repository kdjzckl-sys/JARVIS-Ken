#!/usr/bin/env python3
"""Presentation fit -- Kenneth's decision card for a booked appointment.

Class C. Stdlib only, no model, no keys, no network.

WHAT THIS IS FOR
----------------
The whole outreach SOP exists so that Kenneth's only job is choosing which
presentation fits a prospect. That only works if the choice arrives as a short
ranked list with the evidence attached -- otherwise "pick the presentation"
means re-reading the whole record, which is the job the SOP was supposed to
remove.

So this scores the library in `presentations.json` against one deal and prints
2-3 ranked variants, the evidence behind each ranking, and one line saying what
would change it. Kenneth confirms or overrides. That is the entire human
surface of the SOP.

WHY DETERMINISTIC
-----------------
A model asked to "pick the best pitch" will produce a fluent ranking from an
empty record just as readily as from a rich one, and there is no way to tell
those apart afterwards. This scores from fields, prints the matched substrings,
and says out loud when the evidence is thin -- `LOW CONFIDENCE` is a real
output here, not a failure.

THE PROOF RULE
--------------
A presentation may only cite a proof block marked `available`. Auctus has one
closed deal and it is currently contested in the store, so every cell resolves
to the mechanism demo. That is the honest asset and the site already leads with
it. This tool will not emit a case study that did not happen.

USAGE
  python bin/sop/fit.py "EFK Group"              # the decision card
  python bin/sop/fit.py --stage meeting          # every booked deal
  python bin/sop/fit.py "EFK Group" --choose response-time [--note "..."]
  python bin/sop/fit.py --json "EFK Group"
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
LIBRARY = HERE / "presentations.json"
DEALS = REPO / "areas" / "auctus" / "lambo" / "deals.json"
CHOICES = REPO / "areas" / "auctus" / "lambo" / "presentations.jsonl"
ENC = "utf-8-sig"

W_TRIGGER = 6      # a trigger matched in the SIGNAL -- the researched note that sourced them
W_IDENTITY = 2     # the same trigger matched only in the contact's job title
W_SEGMENT = 8      # the prospect's segment is one this presentation is built for
W_QUAL = 4         # per point of the presentation's qual boost, when BANT confirms it
MIN_EVIDENCE = 2   # below this many distinct matches, say so rather than ranking


def load(path):
    try:
        return json.loads(path.read_text(encoding=ENC))
    except FileNotFoundError:
        sys.exit("missing: {}".format(path))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        sys.exit("unreadable {}: {}".format(path, e))


def haystacks(deal):
    """Two fields, deliberately weighted apart.

    `signal` is the researched entry note that caused BMW to source them -- an
    observation about the business. `identity` is the contact's name and job
    title, which is a fact about one person and matches "founder / ceo /
    president" on literally every owner-operated lead in the book.

    Scored together, identity swamps signal and every small firm ranks as a
    founder-bottleneck pitch. That is a tautology wearing a score, so identity
    hits are worth a third as much and are labelled as weak in the output.
    """
    sig = " ".join(str(deal.get(f) or "") for f in ("notes", "source", "next_action")).lower()
    ident = " ".join(str(deal.get(f) or "") for f in ("title", "subtitle")).lower()
    return sig, ident


def score(deal, pres, lib):
    sig, ident = haystacks(deal)
    hay = sig + " " + ident
    ev = []
    pts = 0

    def matched(t, where):
        # word-boundary match so "ceo" does not fire inside "ceoified" and
        # "solo" does not fire inside "absolutely"
        return re.search(r"(?<![a-z]){}(?![a-z])".format(re.escape(t.lower())), where)

    hits, weak = [], []
    for t in pres.get("triggers", []):
        if matched(t, sig):
            hits.append(t)
        elif matched(t, ident):
            weak.append(t)
    if hits:
        pts += W_TRIGGER * len(hits)
        ev.append("signal matched ({}): {}".format(len(hits), ", ".join(hits)))
    if weak:
        pts += W_IDENTITY * len(weak)
        ev.append("job-title only ({}, weak): {}".format(len(weak), ", ".join(weak)))

    segs = [s for s in pres.get("segments", []) if s.lower() in hay]
    if segs:
        pts += W_SEGMENT * len(segs)
        ev.append("segment: " + ", ".join(segs))

    checklist = (deal.get("qual") or {}).get("checklist") or {}
    for k, boost in (pres.get("qual_boost") or {}).items():
        if checklist.get(k):
            pts += W_QUAL * boost
            ev.append("BANT {} confirmed (+{})".format(k, W_QUAL * boost))

    dq = [d for d in pres.get("disqualify_if", []) if d.lower() in hay]
    if dq:
        pts = 0
        ev.append("DISQUALIFIED: " + "; ".join(dq))

    proof = (lib.get("proof") or {}).get(pres.get("proof"), {})
    return {"id": pres["id"], "name": pres["name"], "points": pts,
            "evidence": ev, "n_evidence": len(hits) + len(segs),  # weak identity hits deliberately excluded
            "pres": pres, "proof": proof, "disqualified": bool(dq)}


def rank(deal, lib):
    rows = [score(deal, p, lib) for p in lib["presentations"]]
    rows.sort(key=lambda r: (-r["points"], r["name"]))
    return rows


def find_deals(args):
    doc = load(DEALS)
    deals = doc.get("deals", doc)
    if args.name:
        q = args.name.lower()
        hits = [d for d in deals if q in (d.get("title") or "").lower()]
        if not hits:
            sys.exit("no deal matching {!r}".format(args.name))
        return hits
    return [d for d in deals if d.get("stage") == args.stage]


def builds_for(lib, pres_id):
    """Menu builds (presentations.json `builds`) that sit under one presentation.

    Menu-only items: things to DISCUSS, never cited as delivered work. A build
    marked delivered=true would need a proof block that actually happened, and
    none exists, so this refuses to list one rather than let it read as a result.
    """
    out = []
    for b in lib.get("builds") or []:
        if pres_id in (b.get("fits_under") or []):
            if b.get("delivered"):
                raise SystemExit("presentations.json build '{}' says delivered=true with no "
                                 "proof block -- fix the file, do not ship the claim".format(b.get("id")))
            out.append(b)
    return out


def card(deal, lib, top_n=3):
    rows = rank(deal, lib)
    live = [r for r in rows if not r["disqualified"]]
    top = live[:top_n]
    out = []

    q = deal.get("qual") or {}
    cl = q.get("checklist") or {}
    bant = ", ".join(k for k, v in cl.items() if v) or "none confirmed"
    out.append("=" * 72)
    out.append("{}  --  {}".format(deal.get("title"), deal.get("subtitle") or ""))
    out.append("stage {} | score {} ({}) | BANT: {}".format(
        deal.get("stage"), q.get("score"), q.get("band"), bant))
    ch = deal.get("channels") or {}
    out.append("reach: " + (", ".join("{}={}".format(k, v) for k, v in ch.items()) or "none"))
    out.append("=" * 72)

    if not top or top[0]["points"] == 0:
        out.append("")
        out.append("NO FIT COMPUTABLE. Nothing in this record matches any presentation.")
        out.append("This is a finding, not a default -- do not pick one anyway.")
        out.append("Fix the record first (the entry signal that sourced them is the")
        out.append("input this reads), or run the diagnostic offer cold.")
        return "\n".join(out)

    lead = top[0]
    thin = lead["n_evidence"] < MIN_EVIDENCE
    if thin:
        out.append("")
        out.append("LOW CONFIDENCE -- only {} distinct match(es) behind the top rank.".format(
            lead["n_evidence"]))
        out.append("Treat this as a coin flip with a suggestion attached.")

    for i, r in enumerate(top, 1):
        p = r["pres"]
        out.append("")
        out.append("{}. {}   [{} pts]   lead mode: {}".format(
            i, r["name"].upper(), r["points"], p["lead_mode"]))
        out.append("   symptom : {}".format(p["symptom"]))
        out.append("   say     : {}".format(p["site_line"]))
        out.append("   open     : {}".format(p["opens_with"]))
        for e in r["evidence"]:
            out.append("   why     : {}".format(e))
        xu = p.get("external_use") or {}
        if xu.get("blocked"):
            out.append("   !! NAME BLOCKED -- do not say \"{}\" to a prospect.".format(
                p.get("internal_name", "")))
            out.append("      {}".format(xu.get("why", "")))
            out.append("      instead : {}".format(xu.get("say_instead", "")))

        for b in builds_for(lib, p["id"]):
            out.append("   menu    : {} -- {} [MENU ONLY, never delivered]".format(
                b["name"], b.get("week_one_number") or b["what"]))

        pr = r["proof"]
        if pr.get("available"):
            out.append("   proof   : {} -- {}".format(pr.get("label"), pr.get("body")))
        else:
            out.append("   proof   : NONE CITABLE. {}".format(pr.get("blocked_why", "")))
            out.append("             Run the mechanism demo. Do not invent a case study.")

    if len(top) > 1:
        gap = top[0]["points"] - top[1]["points"]
        out.append("")
        out.append("WHAT WOULD CHANGE THIS: {} leads {} by {} pts.".format(
            top[0]["name"], top[1]["name"], gap))
        if gap <= W_SEGMENT:
            out.append("  That is inside one segment match -- the ranking is not robust.")
            out.append("  One discovery question about {} would settle it."
                       .format(top[1]["pres"]["symptom"].split(".", 1)[-1].strip().rstrip(".")))
        else:
            out.append("  A confirmed '{}' would flip it."
                       .format(top[1]["pres"]["symptom"].split(".", 1)[-1].strip().rstrip(".")))

    dqs = [r for r in rows if r["disqualified"]]
    if dqs:
        out.append("")
        out.append("RULED OUT: " + "; ".join(
            "{} ({})".format(r["name"], r["evidence"][-1]) for r in dqs))

    eo = lib["entry_offer"]
    out.append("")
    out.append("ENTRY OFFER (same for every row): {} -- ${:,} -- {}".format(
        eo["name"], eo["price"], eo["terms"]))
    out.append("  {}".format(eo["why_public"]))
    out.append("")
    out.append("CHOOSE: python bin/sop/fit.py \"{}\" --choose <id>".format(deal.get("title")))
    return "\n".join(out)


def record_choice(deal, lib, chosen_id, note, overridden):
    ids = [p["id"] for p in lib["presentations"]]
    if chosen_id not in ids:
        sys.exit("unknown presentation {!r}. known: {}".format(chosen_id, ", ".join(ids)))
    rows = rank(deal, lib)
    top = rows[0]["id"] if rows else None
    rec = {"ts": datetime.now(timezone.utc).isoformat(),
           "deal": deal.get("title"), "deal_id": deal.get("id"),
           "stage_at_choice": deal.get("stage"),
           "chosen": chosen_id, "recommended": top,
           "decision": "overridden" if (overridden or chosen_id != top) else "chosen",
           "points": {r["id"]: r["points"] for r in rows},
           "note": note or ""}
    CHOICES.parent.mkdir(parents=True, exist_ok=True)
    with CHOICES.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec) + "\n")
    print("recorded: {} -> {} ({})".format(rec["deal"], chosen_id, rec["decision"]))
    if rec["decision"] == "overridden":
        print("  ranked #1 was {}. Overrides are the signal worth reading later --".format(top))
        print("  a pattern of them means the triggers in presentations.json are wrong.")
    print("  {}".format(CHOICES))


def main():
    ap = argparse.ArgumentParser(description="Rank presentations for a booked deal. Class C.")
    ap.add_argument("name", nargs="?", help="deal title substring")
    ap.add_argument("--stage", default="meeting", help="when no name: which stage to card (default meeting)")
    ap.add_argument("--choose", metavar="ID", help="record the presentation Kenneth picked")
    ap.add_argument("--note", default="")
    ap.add_argument("--override", action="store_true", help="force-mark the choice as an override")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    lib = load(LIBRARY)
    deals = find_deals(a)

    if a.choose:
        if len(deals) != 1:
            sys.exit("--choose needs exactly one deal; {!r} matched {}".format(a.name, len(deals)))
        return record_choice(deals[0], lib, a.choose, a.note, a.override)

    if a.json:
        print(json.dumps([{"deal": d.get("title"),
                           "ranked": [{k: r[k] for k in ("id", "name", "points", "evidence", "disqualified")}
                                      for r in rank(d, lib)]} for d in deals], indent=2))
        return 0

    if not deals:
        print("no deals at stage {!r}. Nothing to choose between --".format(a.stage))
        print("that is the SOP's booked stage being empty, not a tool failure.")
        return 0

    print("\n\n".join(card(d, lib) for d in deals))
    return 0


if __name__ == "__main__":
    sys.exit(main())
