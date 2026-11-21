"""reviewmine: find local service businesses whose 1-2 star reviews name the leaks Auctus fixes,
and write the diagnosis before the first call.

  py -3 os/auctus/reviewmine/run.py --trade plumber --area "Montclair NJ"
  py -3 os/auctus/reviewmine/run.py --trade "hvac contractor" --area "Irvine CA" --places 15 --promote 5
  py -3 os/auctus/reviewmine/run.py --batch os/auctus/reviewmine/targets.json      # every trade x area in the file
  py -3 os/auctus/reviewmine/run.py --batch os/auctus/reviewmine/targets.json --rotate 3   # the 3 least recently read
  py -3 os/auctus/reviewmine/run.py --from-raw <raw.json>                          # re-score a saved run, no browsing

Class C: no model. Google Maps (gmaps.py) -> regex leak classifier (classify.py) -> ranked diagnosis.
Outputs (stage only unless --promote):
  out/YYYY-MM-DD-<slug>.md      the diagnosis, one card per business, read this before dialing
  ../leadsources/out/...csv     bmw's 35-column CSV via leadsources/common.write (same intake as every lead source)
  %LOCALAPPDATA%/jarvis/reviewmine/raw/<slug>.json   what the page showed (untrusted data, outside the repo)
Nothing contacts anyone. --promote N enters the pipeline only with a named owner AND a dialable phone.

Exit codes: 0 done; 3 Google's sign-in wall stopped the run (retry later, see gmaps.py); 2 bad arguments.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import random
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "leadsources"))
import classify as C  # noqa: E402
import common  # noqa: E402

OUT = HERE / "out"
STATE = Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "jarvis" / "reviewmine"
RAW = STATE / "raw"
ROTATION = STATE / "rotation.json"  # {target slug: last date it was read without hitting the wall}

# National brands and franchise systems: the owner isn't reachable and the leak isn't theirs to fix.
CHAINS = re.compile(r"roto-?rooter|mr\.? rooter|benjamin franklin|one hour|ars ?/|rescue rooter|aire serv|mr\.? electric|"
                    r"mister sparky|home depot|lowe'?s|sears|best buy|geek squad|jiffy lube|midas|meineke|pep boys|"
                    r"firestone|goodyear|valvoline|monro|aspen dental|western dental|bright now|coast dental|"
                    r"servpro|servicemaster|stanley steemer|chem-?dry|terminix|orkin|truly nolen|rollins|"
                    r"two men and a truck|college hunks|1-800|molly maid|merry maids|the maids|window world|"
                    r"renewal by andersen|leaf ?filter|bath fitter|re-?bath|mr\.? handyman|handyman connection|"
                    r"precision garage|overhead door|amazon|angi|homeadvisor|thumbtack|yelp", re.I)

RECENT = re.compile(r"(minute|hour|day|week|month)s? ago|a year ago", re.I)  # Google's relative dates: <= ~12 months

QUESTION = {  # ask_first: one question per leak, asked before any pitch
    "callback": "When a call comes in while your crew is on a job or after hours, what happens to it today?",
    "punctuality": "How do customers find out you're running late or that the window moved?",
    "quote": "When the job turns out bigger than the quote, how does the customer approve the change?",
    "explanation": "After a visit, what does the customer get in writing about what was done and why?",
}
PLAIN = {
    "callback": "nobody called them back",
    "punctuality": "nobody showed up when promised",
    "quote": "the price changed from the quote",
    "explanation": "nobody explained what was going on",
}

OWNER_SIG = re.compile(
    r"(?:[-–—~]\s*|(?:thanks|thank you|regards|sincerely|best|respectfully),?\s+)"
    r"([A-Z][a-z]{2,15}(?: [A-Z]\.?)?(?: [A-Z][a-z]{2,20})?)\s*(?:,|\(|-|–|—)?\s*"
    r"(owner|co-owner|president|founder|ceo|general manager|gm|operations manager|office manager)\b",
    re.I)
NOT_NAMES = {"The", "Our", "Management", "Team", "Staff", "Office", "Customer", "Service", "Owner", "Thanks"}


def owner_from_replies(replies: list[str]) -> tuple[str, str]:
    """A name the business itself signs replies with ("- Mike, Owner"). Needs the role word: a bare
    sign-off could be anyone on staff. Returns (name, title) or ('', '')."""
    votes: dict[tuple[str, str], int] = {}
    for r in replies:
        for m in OWNER_SIG.finditer(r or ""):
            name, role = m.group(1).strip(), m.group(2).strip()
            if name.split()[0] in NOT_NAMES:
                continue
            key = (name, "Owner" if "owner" in role.lower() else role.title() if len(role) > 3 else role.upper())
            votes[key] = votes.get(key, 0) + 1
    if not votes:
        return "", ""
    return max(votes, key=votes.get)


def owner_of(b: dict) -> tuple[str, str, str]:
    """(name, title, where it came from). The business's own signed replies first, then CSLB for CA."""
    name, title = owner_from_replies([r.get("owner_reply", "") for r in b.get("low_reviews", [])])
    if name:
        return name, title, "signs the business's review replies"
    c = b.get("_cslb")
    if c:
        how = {"phone": "license phone = listing phone",
               "name": "business-name match, confirm on the call",
               "name+county": "business-name match in the same county, confirm on the call"}.get(c["match"], c["match"])
        return c["name"], c["title"], f"CSLB license #{c['license']} ({how})"
    return "", "", ""


def city_state(address: str, area: str = "") -> tuple[str, str]:
    m = re.search(r",\s*([^,]+?),\s*([A-Z]{2})\s+\d{5}", address or "")
    if m:
        return m.group(1).strip(), m.group(2)
    # No street address on the listing (service-area businesses hide it): fall back to the searched area.
    a = re.match(r"^(.*?)[,\s]+([A-Z]{2})$", (area or "").strip())
    return (a.group(1).strip(), a.group(2)) if a else ("", "")


def excerpt(text: str, n: int = 190) -> str:
    t = re.sub(r"\s+", " ", text).strip()
    return t if len(t) <= n else t[: n - 1].rsplit(" ", 1)[0] + "…"


def score(biz: dict) -> dict:
    low = biz.get("low_reviews", [])
    rows = []
    for r in low:
        c = C.classify(r["text"])
        rows.append({**r, **c, "recent": bool(RECENT.search(r.get("date", ""))),
                     "core": [b for b in c["buckets"] if b in C.CORE]})
    counts = {b: sum(1 for r in rows if b in r["core"]) for b in C.CORE}
    recent_counts = {b: sum(1 for r in rows if b in r["core"] and r["recent"]) for b in C.CORE}
    core_reviews = [r for r in rows if r["core"]]
    recent_core = [r for r in core_reviews if r["recent"]]
    unanswered = [r for r in core_reviews if not r.get("owner_reply")]
    quality = sum(1 for r in rows if "quality" in r["buckets"])
    top = max(C.CORE, key=lambda b: (recent_counts[b], counts[b])) if core_reviews else ""
    # Rank: recent leak reviews count double; silence on them adds; a business drowning in
    # workmanship complaints is a worse fit (Auctus can't fix the work).
    pts = 2 * len(recent_core) + len(core_reviews) + 0.5 * len(unanswered) - 0.5 * quality
    biz.update(scored=rows, counts=counts, recent_counts=recent_counts, top=top, core_n=len(core_reviews),
               recent_core_n=len(recent_core), unanswered_n=len(unanswered), quality_n=quality, low_n=len(rows),
               points=round(pts, 1))
    return biz


def diagnosis(b: dict) -> str:
    if not b["core_n"]:
        return ""
    top = b["top"]
    def say(n: int) -> str:
        return f"{n} says" if n == 1 else f"{n} say"
    parts = [f"{say(b['counts'][k])} {PLAIN[k]}" for k in C.CORE if b["counts"][k]]
    n_low, n_core = b["low_n"], b["core_n"]
    lead = (f"{b['name']} has {n_low} one- and two-star Google review{'s' if n_low != 1 else ''}"
            f"{' in the sample read' if n_low >= 40 else ''}; "
            + ("it isn't about the work. " if n_low == 1 else
               f"{n_core} of them {'isn' if n_core == 1 else 'aren'}'t about the work. "))
    body = (parts[0][0].upper() + parts[0][1:] if len(parts) == 1 else
            ", ".join(parts[:-1]) + " and " + parts[-1]) + ". "
    body = body[0].upper() + body[1:]
    r = b["recent_core_n"]
    rec = ("None of those are from the last year. " if not r else
           f"{'That one is' if n_core == 1 else ('1 of those is' if r == 1 else f'{r} of those are')} from the last year. ")
    u = b["unanswered_n"]
    silent = ("The business replied to every one. " if not u else
              "It got no reply from the business. " if n_core == 1 else f"{u} got no reply from the business. ")
    leak, fix = C.FIX[top]
    return lead + body + rec + silent + f"The biggest leak is {leak}; the fix is {fix}."


def to_row(b: dict, trade: str) -> dict:
    city, st = city_state(b.get("address", ""), b.get("_area", ""))
    owner, title, owner_src = owner_of(b)
    phone = common.phone10(b.get("phone", ""))
    shipped = bool(owner and phone and not common.is_toll_free(phone))
    sig = (f"{b['core_n']} of {b['low_n']} 1-2 star Google reviews name ops leaks "
           f"({', '.join(f'{k} {v}' for k, v in b['counts'].items() if v)}); {b['recent_core_n']} in the last year; "
           f"{b['unanswered_n']} unanswered.")
    return {
        "company": common.company_name(b["name"]), "industry": b.get("category") or trade,
        "hq_city": city, "hq_state": st, "decision_maker_name": owner, "title": title,
        "phone": phone, "phone_confidence": "main line (Google Maps listing)" if phone else "",
        "signal": sig, "signal_source": "Google Maps reviews (lowest rating first)", "fit": "ops-leak",
        "signal_score": b["points"], "reachability": "phone" if phone else "",
        "notes": "; ".join(x for x in (f"rating {b.get('rating')} ({b.get('review_count')} reviews)", b.get("website", ""),
                                        f"owner: {owner_src}" if owner else "no owner name found: bosch to fill") if x),
        "market_tier": common.market_tier(st), "niche": trade,
        "problems": "; ".join(f"{k}: {v}" for k, v in b["counts"].items() if v),
        "ask_first": QUESTION.get(b["top"], ""),
        "gate_status": "shipped" if shipped else "needs_dm",
        "phone_source_url": b.get("url", ""), "signal_date": dt.date.today().isoformat(),
    }


def card(i: int, b: dict) -> list[str]:
    city, st = city_state(b.get("address", ""), b.get("_area", ""))
    owner, title, owner_src = owner_of(b)
    L = [f"## {i}. {b['name']}  ·  {city}, {st}  ·  {b['points']} pts", "",
         f"- **Listing:** {b.get('category','')}, {b.get('rating')}★ from {b.get('review_count')} reviews · "
         f"{common.phone10(b.get('phone','')) or 'no phone'} · {b.get('website') or 'no site'}",
         f"- **Owner:** {owner + ' (' + title + '; ' + owner_src + ')' if owner else 'not named (no signed replies' + (', no CSLB match' if st == 'CA' else '') + ')'}",
         f"- **Leaks in {b['low_n']} low reviews:** " + ", ".join(f"{k} {v} ({b['recent_counts'][k]} recent)" for k, v in b["counts"].items()) +
         f" · workmanship {b['quality_n']} · unanswered leak reviews {b['unanswered_n']}", "",
         f"**The diagnosis, already written.** {diagnosis(b)}", "",
         f"**Ask first:** {QUESTION.get(b['top'], '')}", "", "**In their customers' words:**"]
    used: set[str] = set()
    for k in sorted(C.CORE, key=lambda k: -b["counts"][k]):
        for r in [r for r in b["scored"] if k in r["core"] and r["id"] not in used][:2]:
            if len(used) >= 4:
                break
            used.add(r["id"])
            L.append(f"> {r['stars']}★, {r.get('date','')} ({', '.join(r['core'])}): \"{excerpt(r['text'])}\""
                     f"{'' if r.get('owner_reply') else ' *No reply.*'}")
    return L + ["", f"[Google Maps listing]({b.get('url','')})", ""]


def report(bizs: list[dict], title: str, funnel: list[str], path: Path, gated: dict | None = None) -> None:
    ranked = [b for b in bizs if b["core_n"]]
    L = [f"# Review diagnosis: {title}", "", f"Run {dt.date.today().isoformat()} · Class C (no model) · nothing contacted.", "",
         "**Funnel.**", *[f"- {x}" for x in funnel], "",
         "**How to use it.** Each card is the call prep: the diagnosis line is what you'd say after the opener, "
         "and \"ask first\" is the question before any pitch. Quote their customers back only if they ask how you know; "
         "lead with the question.", ""]
    if gated:
        n = gated.get("read", 0)
        L += [f"**Run stopped early.** Google showed its sign-in wall instead of the review sort after {n} "
              f"business{'es' if n != 1 else ''} had been read, so the rest of the search went unread. That says nothing "
              "about those businesses; this target re-runs first next time.", ""]
    if not ranked and bizs:
        L.append("No business read in this run had a 1-2 star review naming one of the four leaks.")
    elif not bizs and not gated:
        L.append("No business in the search was read; the funnel above says why.")
    for i, b in enumerate(ranked, 1):
        L += card(i, b)
    L += ["---", "**Honest limits.** Counts are from Google's lowest-rated reviews as shown to a logged-out reader on the run date. "
          "The classifier is keyword rules, so it can miss a complaint or misread one; read the quotes before you lean on a number. "
          "Owner names come only from replies the business signed with a role (\"- Mike, Owner\") or, in California, the "
          "principal on the CSLB license whose phone (or exact name, same county) matches the listing; "
          "everything else needs bosch or a filing.", ""]
    path.write_text("\n".join(L), encoding="utf-8")


def collect(trade: str, area: str, places: int, max_low: int, min_reviews: int, max_reviews: int, headless: bool,
            gap: float = 12.0) -> dict:
    import gmaps
    known = common.known_names()
    m = gmaps.Maps(headless=headless)
    skipped = {"chain": 0, "known": 0, "size": 0, "closed": 0, "unsorted": 0}
    out: list[dict] = []
    hits: list[dict] = []
    gated = None
    try:
        hits = m.search(f"{trade} {area}", limit=places * 2)
        for h in hits:
            if len(out) >= places:
                break
            if CHAINS.search(h["name"]):
                skipped["chain"] += 1
                continue
            if common.norm_key(h["name"]) in known:
                skipped["known"] += 1
                continue
            try:
                b = m.place(h["url"], max_low=max_low)
            except gmaps.Gated as e:
                # Network-wide, not this listing: every further click deepens the flag. Stop here.
                gated = {"read": len(out), "at": h["name"], "why": str(e)}
                print(f"  ! STOPPED: {e}. Google's sign-in wall is up for this network; {len(out)} read before it. Retry later.")
                break
            except Exception as e:  # one bad page never kills the run
                print(f"  ! {h['name']}: {type(e).__name__}: {str(e)[:80]}")
                continue
            if b.get("closed"):
                skipped["closed"] += 1
                continue
            if not (min_reviews <= (b.get("review_count") or 0) <= max_reviews):
                skipped["size"] += 1
                continue
            if b.get("review_count") and not b.get("sorted"):
                skipped["unsorted"] += 1
                print(f"  ! {b['name']}: couldn't sort reviews lowest-first; skipped rather than miscounted")
                continue
            out.append(b)
            print(f"  {b['name'][:40]:40} {b.get('rating')}★ ({b.get('review_count')})  low read: {len(b['low_reviews'])}")
            gmaps.pause(gap * 0.7, gap * 1.3)  # human pace between businesses; the wall followed a fast run
    finally:
        m.close()
    return {"trade": trade, "area": area, "run": dt.date.today().isoformat(), "searched": len(hits), "skipped": skipped,
            "gated": gated, "businesses": out}


def collect_lead(name: str, area: str, max_low: int, headless: bool) -> dict:
    """One named business (a pipeline lead before its call): no chain, known, or size filters, one listing only.
    Kenneth 2026-11-21: the pre-call review read "should be handled by the review miner"."""
    import gmaps
    m = gmaps.Maps(headless=headless)
    out, hits, gated = [], [], None
    try:
        hits = m.search(f"{name} {area}", limit=3)
        key = common.norm_key(name)
        pick = next((h for h in hits if common.norm_key(h["name"]) == key), hits[0] if hits else None)
        if pick:
            try:
                b = m.place(pick["url"], max_low=max_low)
                out.append(b)
                print(f"  {b['name'][:40]:40} {b.get('rating')}* ({b.get('review_count')})  low read: {len(b.get('low_reviews', []))}")
            except gmaps.Gated as e:
                gated = {"read": 0, "at": pick["name"], "why": str(e)}
                print(f"  ! STOPPED: {e}. Google's sign-in wall is up; retry later.")
    finally:
        m.close()
    return {"trade": "lead", "area": f"{name}, {area}", "run": dt.date.today().isoformat(), "searched": len(hits),
            "skipped": {}, "gated": gated, "businesses": out}


def finish(raw: dict, promote: int, stage: bool = True) -> None:
    trade, area = raw["trade"], raw["area"]
    slug = "reviews-" + re.sub(r"[^a-z0-9]+", "-", f"{trade} {area}".lower()).strip("-")
    for b in raw["businesses"]:
        b["_area"] = area
    bizs = sorted((score(b) for b in raw["businesses"]), key=lambda b: -b["points"])
    # California contractors: name the owner from the cached CSLB files when the replies don't.
    ca = {b["url"]: (common.phone10(b.get("phone", "")), b["name"], city_state(b.get("address", ""), area)[0])
          for b in bizs
          if b["core_n"] and city_state(b.get("address", ""), area)[1] == "CA" and not owner_from_replies(
              [r.get("owner_reply", "") for r in b.get("low_reviews", [])])[0]}
    if ca:
        import cslb_owner
        found = cslb_owner.lookup(ca)
        for b in bizs:
            if b["url"] in found:
                b["_cslb"] = found[b["url"]]
        st = cslb_owner.stats()
        print(f"  CSLB: owner named for {len(found)} of {len(ca)} CA businesses "
              f"({st.get('licensed', 0)} matched a live license"
              + (f"; refused {st['refused']}" if st.get("refused") else "")
              + (f"; {len(st['no_principal'])} license(s) with no principal on file" if st.get("no_principal") else "")
              + ("" if st.get("personnel_complete", True) else f"; personnel cache partial, ends at #{st.get('personnel_last_lic')}")
              + (f"; {st['error']}" if st.get("error") else "") + ")")
    sk = raw.get("skipped", {})
    funnel = [f"Google Maps search \"{trade} {area}\": {raw.get('searched', '?')} listings",
              f"Skipped: {sk.get('chain',0)} chains, {sk.get('known',0)} already in the pipeline, {sk.get('size',0)} outside the size band, "
              f"{sk.get('closed',0)} closed, {sk.get('unsorted',0)} unsortable",
              f"Read: {len(bizs)} businesses, {sum(b['low_n'] for b in bizs)} one- and two-star reviews",
              f"With at least one leak review: {sum(1 for b in bizs if b['core_n'])}"]
    gated = raw.get("gated")
    if gated:
        funnel.append(f"Stopped by Google's sign-in wall at '{gated.get('at', '?')}' after {gated.get('read', 0)} read; "
                      "the rest of the search was not read")
    OUT.mkdir(parents=True, exist_ok=True)
    md = OUT / f"{raw['run']}-{slug}.md"
    report(bizs, f"{trade}, {area}", funnel, md, gated)
    rows = [to_row(b, trade) for b in bizs if b["core_n"]]
    shipped = sum(1 for r in rows if r["gate_status"] == "shipped")
    print(f"[{slug}] {len(bizs)} read, {len(rows)} with leaks ({shipped} with a named owner) -> {md}")
    if not stage:                     # a pipeline lead's pre-call read: the card is the product, nothing to stage
        return {"read": len(bizs), "leaks": len(rows), "named": shipped, "report": str(md), "staged": ""}
    if not rows:
        print("  staged -> nothing (no leak rows, so no empty CSV)")
        return {"read": len(bizs), "leaks": 0, "named": 0, "report": str(md), "staged": ""}
    res = common.write(rows, slug, funnel, ["Google Maps public listings and reviews"], promote=promote,
                       title=f"Review-mined leads: {trade}, {area}",
                       limits=["Phones are the listing's main line.",
                               "Owner names only from replies the business signed with a role, or (CA) the CSLB license on file."])
    print(f"  staged -> {res['staged']}" + (f"; promoted {res['promoted']} -> {res['bmw_csv']}" if res["promoted"] else ""))
    return {"read": len(bizs), "leaks": len(rows), "named": shipped, "report": str(md), "staged": res["staged"]}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--trade", help='e.g. "plumber", "hvac contractor", "auto repair", "roofing contractor"')
    ap.add_argument("--area", help='e.g. "Montclair NJ", "Irvine CA"')
    ap.add_argument("--batch", help="JSON: {\"targets\": [{\"trade\":..., \"area\":...}, ...]}")
    ap.add_argument("--from-raw", help="re-score a saved raw JSON; no browsing")
    ap.add_argument("--places", type=int, default=12, help="businesses read per search (keep it small)")
    ap.add_argument("--reviews", type=int, default=40, help="max 1-2 star reviews read per business")
    ap.add_argument("--min-reviews", type=int, default=15, help="size band floor: fewer reviews = too small to pay")
    ap.add_argument("--max-reviews", type=int, default=2500, help="size band ceiling: more = regional brand")
    ap.add_argument("--promote", type=int, default=0, help="top N named-owner rows into bmw's folder (enters the pipeline)")
    ap.add_argument("--rotate", type=int, default=0, help="with --batch: only the N targets read least recently")
    ap.add_argument("--gap", type=float, default=12.0, help="seconds between businesses (randomized +-30%%)")
    ap.add_argument("--target-gap", type=float, default=240.0, help="seconds between batch targets (randomized +-30%%)")
    ap.add_argument("--show", action="store_true", help="run the browser visibly")
    ap.add_argument("--lead", help='one named business before its call, e.g. --lead "Petra Best Realty" --area "Perth Amboy NJ"')
    a = ap.parse_args()
    if a.lead:
        if not a.area:
            ap.error("--lead needs --area (city and state)")
        RAW.mkdir(parents=True, exist_ok=True)
        print(f"reviewmine {dt.datetime.now():%Y-%m-%d %H:%M} | pre-call read: {a.lead} / {a.area}")
        raw = collect_lead(a.lead, a.area, a.reviews, headless=not a.show)
        rp = RAW / f"{raw['run']}-lead-{_slug({'trade': 'lead', 'area': a.lead + ' ' + a.area})}.json"
        rp.write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf-8")
        res = finish(raw, 0, stage=False)
        print(f"SUMMARY | {a.lead}: {res['read']} read, {res['leaks']} with leaks -> {res['report']}")
        return 3 if raw.get("gated") else 0
    if a.from_raw:
        finish(json.load(open(a.from_raw, encoding="utf-8")), a.promote)
        return 0
    targets = json.load(open(a.batch, encoding="utf-8"))["targets"] if a.batch else [{"trade": a.trade, "area": a.area}]
    if not all(t.get("trade") and t.get("area") for t in targets):
        ap.error("--trade and --area (or --batch / --from-raw) are required")
    RAW.mkdir(parents=True, exist_ok=True)
    seen = _load_rotation()
    if a.batch and a.rotate > 0:
        # Oldest first; a target never read (or last stopped by the wall) has no date and goes first.
        targets = sorted(targets, key=lambda t: seen.get(_slug(t), ""))[: a.rotate]
    print(f"reviewmine {dt.datetime.now():%Y-%m-%d %H:%M} | {len(targets)} target(s): "
          + "; ".join(f"{t['trade']} / {t['area']}" for t in targets))
    summary, code = [], 0
    for i, t in enumerate(targets):
        if i:
            wait = random.uniform(a.target_gap * 0.7, a.target_gap * 1.3)
            print(f"  (waiting {wait:.0f}s before the next target)")
            time.sleep(wait)
        print(f"== {t['trade']} / {t['area']}")
        raw = collect(t["trade"], t["area"], a.places, a.reviews, a.min_reviews, a.max_reviews,
                      headless=not a.show, gap=a.gap)
        slug = _slug(t)
        rp = RAW / f"{raw['run']}-{slug}.json"
        rp.write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  raw -> {rp}")
        res = finish(raw, a.promote)
        summary.append(f"{t['trade']} / {t['area']}: {res['read']} read, {res['leaks']} with leaks, "
                       f"{res['named']} owner named" + (" [STOPPED BY SIGN-IN WALL]" if raw.get("gated") else ""))
        if raw.get("gated"):
            code = 3
            left = [f"{x['trade']} / {x['area']}" for x in targets[i + 1:]]
            if left:
                print(f"  ! batch stopped: the wall is network-wide, so {len(left)} target(s) wait for the next run: {'; '.join(left)}")
            break
        seen[slug] = raw["run"]
        _save_rotation(seen)
    print("SUMMARY | " + " | ".join(summary))
    return code


def _slug(t: dict) -> str:
    return re.sub(r"[^a-z0-9]+", "-", f"{t['trade']} {t['area']}".lower()).strip("-")


def _load_rotation() -> dict:
    try:
        return json.loads(ROTATION.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _save_rotation(seen: dict) -> None:
    STATE.mkdir(parents=True, exist_ok=True)
    ROTATION.write_text(json.dumps(seen, indent=1, sort_keys=True), encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
