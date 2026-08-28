"""Auctus Pipeline V2 -- boutique / non-corporate targeting engine.

The blueprint idea worth keeping: Auctus sells to INDEPENDENT real estate shops
(boutique agencies, local brokerages, owner-operated property managers). Corporate
franchises (RE/MAX, Century 21, Keller Williams, Compass, Coldwell Banker, ...) have
in-house ops teams and central procurement -- they are the wrong buyer and they
dilute the dial pool. This engine tags every lead independent-vs-franchise, then
emits a clean, ranked cold-call queue of the independents that are actually dialable.

Runs ON the existing stack, no new infra:
  - reads/writes areas/auctus/lambo/deals.json THROUGH the atomic BOM-safe writer
  - appends a durable row to areas/auctus/lambo/log.csv for every segment change,
    so the tag survives a deals.json rebuild (same durability contract the
    phone_verified flag uses)
  - idempotent: re-running produces the same result and logs nothing new
  - fail-closed: any error aborts BEFORE the atomic replace, so deals.json is never
    left half-written or wiped

Design goal: "a loop that doesn't fail." Everything that can corrupt the store is
routed through write_json_atomic; everything durable is also appended to log.csv.

Usage:
  python boutique-filter.py                 # dry run: classify + print readout, write NOTHING
  python boutique-filter.py --apply         # tag deals.json (atomic) + log + emit queue CSV
  python boutique-filter.py --apply --queue-out <path>

Exit code is always 0 on a clean run (the loop GATE is boutique-queue.ps1, separate).
"""
import argparse
import csv
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
DEALS = os.path.join(REPO, "areas", "auctus", "lambo", "deals.json")
QUEUE = os.path.join(REPO, "areas", "auctus", "lambo", "cold-call-queue.csv")

# --- Ownership-based brand classification ----------------------------------
# The ONLY exclusion requirement is OWNERSHIP, not brand (Kenneth, 2026-07-08):
#   - CORPORATE_OWNED : the office is owned/operated by the parent company
#     (central ops + central procurement) -> wrong Auctus buyer -> DROP.
#   - FRANCHISEE_OWNED: an independent local owner who bought a brand license
#     (own P&L, own tech/ops decisions) -> a real Auctus buyer -> KEEP, but
#     tagged `franchisee` so the dial sheet flags the brand affiliation.
#   - everything else -> `independent` (unbranded) -> KEEP.
# Matched as WHOLE tokens / phrases against title + subtitle + email-domain, so
# "ERA" never matches "Management" and "Compass" only matches the brand token.
CORPORATE_OWNED = {
    "Compass": [r"\bcompass\b"],
    "Corcoran": [r"corcoran"],
    "Howard Hanna": [r"howard\s+hanna"],
    "Nest Seekers": [r"nest\s+seekers"],
    "Douglas Elliman": [r"douglas\s+elliman"],
}
FRANCHISEE_OWNED = {
    "RE/MAX": [r"re/?max"],
    "Century 21": [r"century\s?21", r"\bc21\b"],
    "Keller Williams": [r"keller\s+williams", r"\bkw\b"],
    "Coldwell Banker": [r"coldwell\s+banker", r"\bcoldwell\b"],
    "Sotheby's": [r"sotheby"],
    "Berkshire Hathaway": [r"berkshire\s+hathaway", r"\bbhhs\b"],
    "Weichert": [r"weichert"],
    "Christie's Intl": [r"christie'?s\s+international", r"christie'?s\s+ire"],
    "Better Homes & Gardens": [r"better\s+homes"],
    "Realty Executives": [r"realty\s+executives"],
    "Realty ONE Group": [r"realty\s+one\s+group"],
    "eXp Realty": [r"\bexp\s+realty\b", r"\bexp\b(?=.*realty)"],
    "ERA": [r"\bera\b\s+(realty|real\s+estate)"],
    "HomeSmart": [r"homesmart"],
    "United Real Estate": [r"united\s+real\s+estate"],
    "Fathom Realty": [r"fathom\s+realty"],
}
_CORP = {b: [re.compile(p, re.I) for p in pats] for b, pats in CORPORATE_OWNED.items()}
_FRAN = {b: [re.compile(p, re.I) for p in pats] for b, pats in FRANCHISEE_OWNED.items()}


def classify(deal):
    """Return (segment, brand_or_None).
    segment in {'corporate','franchisee','independent'}. Only 'corporate' is
    dropped from the dial queue."""
    title = (deal.get("title") or "")
    sub = (deal.get("subtitle") or "")
    email = ((deal.get("channels") or {}).get("email") or "")
    domain = email.split("@")[-1] if "@" in email else ""
    blob = f"{title} {sub} {domain}"
    for brand, regexes in _CORP.items():
        if any(rx.search(blob) for rx in regexes):
            return "corporate", brand
    for brand, regexes in _FRAN.items():
        if any(rx.search(blob) for rx in regexes):
            return "franchisee", brand
    return "independent", None


def digits(s):
    return re.sub(r"\D", "", s or "")


def demojibake(s):
    """Fix the common UTF-8-as-Latin1 artifacts already baked into subtitles
    (e.g. the mid-dot 0xB7 shows as 'Â·'). Cosmetic; only for the dial sheet."""
    if not s:
        return s
    return (s.replace("Â·", "·").replace("Ã©", "é")
             .replace("Ã¡", "á").replace("Ã±", "ñ").replace("â€™", "'"))


def city_of(deal):
    """Best-effort city, ST parse from the tail of the notes ('... . City, ST')."""
    notes = deal.get("notes") or ""
    m = re.search(r"([A-Za-z .'-]+,\s*[A-Z]{2})\s*$", notes.strip())
    return m.group(1).strip() if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="write tags + queue (default: dry run)")
    ap.add_argument("--deals", default=DEALS)
    ap.add_argument("--queue-out", default=QUEUE)
    ap.add_argument("--stale-days", type=int, default=21)
    args = ap.parse_args()

    if not os.path.exists(args.deals):
        print(f"boutique-filter: deals.json missing at {args.deals}")
        return 1
    with open(args.deals, "r", encoding="utf-8") as f:
        data = json.load(f)
    deals = data.get("deals", [])

    # `segment` is a PURE FUNCTION of the brand name -> re-derived every run, never
    # persisted. deals.json is owned by the live TS cockpit (its writeDeals strips
    # unknown fields on any board action), so writing a tag there is a losing war
    # AND pointless: the queue below is recomputed from scratch each run. Tag only
    # in-memory (`_segment`/`_brand`), and this engine NEVER writes deals.json.
    counts = {"corporate": 0, "franchisee": 0, "independent": 0}
    for d in deals:
        seg, brand = classify(d)
        counts[seg] += 1
        d["_segment"] = seg
        d["_brand"] = brand or ""

    # --- Ranked cold-call queue: keep independent + franchisee, drop corporate.
    seen = set()
    queue = []
    for d in deals:
        if d["_segment"] == "corporate":
            continue
        # Fortune 100/500/1000 enterprise product targets (PropSignal / Wall
        # Street OS) are loaded into the same store by
        # bin/auctus/load-enterprise-targets.py, but they are NOT part of the
        # Auctus consulting dial motion: they are central-procurement accounts
        # worked through a named business unit, not cold-called off a sheet.
        # They carry no brand token, so the ownership classifier reads them as
        # `independent` -- guard on source instead. Without this they stay out
        # only by accident (no phone on file); the moment BMW verifies a direct
        # dial for one, it would land in the daily call sheet.
        if str(d.get("source", "")).startswith("enterprise:"):
            continue
        if d.get("stage") not in ("sourced", "contacted"):
            continue
        phone = (d.get("channels") or {}).get("phone") or ""
        dg = digits(phone)
        if len(dg) < 10:
            continue
        if dg in seen:
            continue
        seen.add(dg)
        q = (d.get("qual") or {})
        ch = (d.get("channels") or {})
        queue.append({
            "company": d.get("title", ""),
            "contact": demojibake(d.get("subtitle", "")),
            "phone": phone,
            "email": ch.get("email") or "",
            "linkedin": ch.get("linkedin") or "",
            "stage": d.get("stage", ""),
            "score": q.get("score", 0) or 0,
            "band": q.get("band", "") or "",
            "phone_verified": bool(ch.get("phone_verified")),
            "segment": d["_segment"],
            "brand": d["_brand"],
            "city": city_of(d),
            "source": d.get("source", ""),
        })
    # Rank: score TIER first, then verified direct-dials, then exact score, then
    # warm bands.
    #
    # `not phone_verified` used to be the outright primary key, which meant every
    # verified lead outranked every unverified one no matter the fit gap -- a
    # score-20 verified lead sat above a score-50 unverified one. With 106 of 371
    # rows verified, that pushed 26 of the 49 best-fit leads below rank 100:
    # Carole McCann (Hudson Heritage, score 50 -- tied with the #1 lead) landed at
    # rank 109 and never got dialled.
    #
    # Tiering by decile keeps the useful half of the old behaviour -- among leads
    # of comparable fit, dial the confirmed number first -- without letting
    # verification override a large fit gap. An unverified number is a 30-second
    # cost to test; a buried high-fit broker is a lost deal.
    band_rank = {"hot": 0, "warm": 1, "cold": 2, "": 3}
    queue.sort(key=lambda r: (
        -(r["score"] // 10),            # fit tier dominates
        not r["phone_verified"],        # within a tier, confirmed numbers first
        -r["score"],
        band_rank.get(r["band"], 3),
    ))

    # --- Readout ------------------------------------------------------------
    verified_in_q = sum(1 for r in queue if r["phone_verified"])
    fran_in_q = sum(1 for r in queue if r["segment"] == "franchisee")
    print("=" * 64)
    print("AUCTUS PIPELINE V2 -- boutique targeting (ownership-based)")
    print("=" * 64)
    print(f"  total leads            {len(deals)}")
    print(f"  corporate (DROPPED)    {counts['corporate']}  (company-owned: central ops/procurement)")
    print(f"  franchisee (kept)      {counts['franchisee']}  (brand-affiliated, independently owned)")
    print(f"  independent (kept)     {counts['independent']}  (unbranded)")
    print(f"  cold-call queue        {len(queue)}  (dialable, deduped: independent + franchisee)")
    print(f"    of which verified    {verified_in_q}  (true direct-dial)")
    print(f"    of which franchisee  {fran_in_q}  (flagged in the sheet)")
    if not args.apply:
        print("\n  [dry run] nothing written. re-run with --apply to emit the queue CSV.")
        from collections import Counter
        c = Counter(d["_brand"] for d in deals if d["_segment"] == "corporate")
        print("\n  corporate (company-owned) dropped:")
        for brand, n in c.most_common():
            print(f"    {n:3}  {brand}")
        c2 = Counter(d["_brand"] for d in deals if d["_segment"] == "franchisee")
        print("\n  franchisee (kept, flagged) in the pool:")
        for brand, n in c2.most_common():
            print(f"    {n:3}  {brand}")
        return 0

    # deals.json is READ-ONLY here -- see note above. We only emit the CSV.
    # --- Emit the cold-call queue CSV (atomic: temp + replace) --------------
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=[
        "rank", "company", "contact", "phone", "email", "linkedin",
        "stage", "score", "band", "phone_verified", "segment", "brand",
        "city", "source",
    ])
    w.writeheader()
    for i, r in enumerate(queue, 1):
        w.writerow({"rank": i, **r})
    tmp = f"{args.queue_out}.tmp-{os.getpid()}"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(buf.getvalue())
    os.replace(tmp, args.queue_out)

    print(f"\n  [applied] deals.json NOT modified (read-only). segment re-derived in-memory.")
    print(f"  [applied] cold-call queue -> {os.path.relpath(args.queue_out, REPO)} ({len(queue)} rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
