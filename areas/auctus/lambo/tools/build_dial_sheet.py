#!/usr/bin/env python3
"""Weekly dial sheet for the Auctus pipeline -- Class C, deterministic, no model.

lambo (CRO seat, Auctus C-Suite, 2026-10-17). Reads deals.json + the bosch
enrichment sidecar + dyno's routing snapshot, and writes ONE ranked CSV of the
leads Kenneth should dial/contact Mon-Thu, with the reason each one ranks, the
phone's verification status and the best channel.

READ-ONLY on every store. It never writes deals.json or log.csv: the /pipeline
board co-writes deals.json and a second writer here would clobber its edits.

Usage
  python areas/auctus/lambo/tools/build_dial_sheet.py --week 2026-10-19 [--n 200] [--per-day 50]

Exclusions (each is a real failure mode, mirrored from jarvis-ui lib/dialer.ts):
  stage not sourced/contacted (replied+ is a human conversation, won/lost is out)
  source enterprise:*  (the Fortune PropSignal/WSOS pipeline, a different motion)
  source *wow-*        (WOW Brand internship leads, not Auctus prospects)
  disqualified, do-not-contact language, phone marked bad (phone_verified false)
  a logged hard no ("not interested", hung up, wrong number, not in service, not a fit)
  no dialable number, toll-free only

Rank = qual.score (fit+intent, 0-100)
     + touch bonus  (DM conversation +30, warm hand-off +25, asked-to-call-back +15,
                     contacted-but-no-call-on-record +12, dialed-never-reached-DM +8, fresh 0)
     + phone bonus  (dyno-verified direct +8, main line 0, unverified -3, guessed -15)
     + market       (Tri-State area code +10, any other -10)
     + Kenneth's R/Y/G (green +20, yellow +5, red -20)
Industry is NOT scored. qual.fit was set under the old real-estate-first ICP, so
the fresh half of the sheet is capped at --industry-cap of one industry, or the
old priority comes straight back in through the fit number.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
DEALS = ROOT / "areas/auctus/lambo/deals.json"
SIDECAR = ROOT / "areas/auctus/enrich/channels.json"
OUTBOUND = ROOT / "areas/auctus/bmw/outbound.json"
CODES = json.loads((ROOT / "bin/enrich/us_area_codes.json").read_text(encoding="utf-8"))["codes"]
TRI = {c for c, s in CODES.items() if s in ("NJ", "NY", "CT")}
TOLL = {"800", "833", "844", "855", "866", "877", "888"}

DNC = re.compile(r"\b(do not (contact|call)|dnc|opt(ed)?[- ]out|unsubscribe|remove me|no soliciting|litigat)", re.I)
HARD_NO = re.compile(r"(not interested|hung up|one man army|closed me off|not a fit|won'?t be interested|"
                     r"wrong number|not in service|disconnected)", re.I)
DM_CONVO = re.compile(r"(chatgpt|claude|perplexity|uses it manually|automated through|who told me to talk to)", re.I)
WARM = re.compile(r"(passing (my )?(info|message)|passing info|took down|gave info|left info|will call back|"
                  r"call (him|her) tmr|in the office|email (him|her|them)|is his email|got an email|"
                  r"he'?ll call back|left phone number for the owners|\bgk\b.*(info|email|message))", re.I)
# Someone answered and said "call back" -- a softer signal than a hand-off.
CALLBACK = re.compile(r"(call back (later|monday|tomorrow|in an hour|at a later)|call later|call another time|"
                      r"busy, call)", re.I)
DIALED = re.compile(r"(voicemail|no one picked|no answer|didn'?t (pick|go)|couldn'?t get|busy|ringing|"
                    r"unavailable|left a message|dialed|double dialed|no response)", re.I)
MAIN_LINE = re.compile(r"main[- ]line|switchboard|main office line|firm main", re.I)
GUESSED = re.compile(r"\bguessed\b", re.I)
PATTERN_LOCAL = re.compile(r"(firstname|first\.last|lastname|\{|\[)", re.I)
ROLE_LOCAL = re.compile(r"^(info|contact|hello|hi|admin|office|sales|support|team|inquiries|general|"
                        r"reception|frontdesk|mail|email)$", re.I)


def digits(raw: str) -> str:
    d = re.sub(r"\D", "", (raw or "").split("x")[0].split("ext")[0])
    if len(d) == 11 and d.startswith("1"):
        d = d[1:]
    return d if len(d) == 10 else ""


def fmt(d: str) -> str:
    return f"({d[:3]}) {d[3:6]}-{d[6:]}" if d else ""


def email_status(e: str) -> str:
    e = (e or "").strip()
    if not e or "@" not in e:
        return "none"
    local = e.split("@")[0]
    if PATTERN_LOCAL.search(local):
        return "pattern (unverified)"
    if ROLE_LOCAL.match(local):
        return "role inbox"
    return "named"


def industry(x: dict) -> str:
    s = (x.get("source") or "").lower()
    t = (x.get("title") or "").lower()
    role = (x.get("subtitle") or "").lower()
    if re.search(r"mortgage|loans?\b|funding|lending|financial resources", t):
        return "mortgage"
    if re.search(r"\b(title|abstract|settlement)\b", t) or "title" in s:
        return "title & settlement"
    if re.search(r"health|medical|clinic|dental", t) or "healthcare" in s:
        return "healthcare"
    if re.search(r"realt|real estate|realtors|properties|property group|homes|residential|brokerage|sotheby|"
                 r"keller|coldwell|century 21|re/max|exit|engel|kislak|gebroe", t) \
            or re.search(r"\bbroker\b|broker of rec|realtor", role):
        if re.search(r"management|property services|keyrenter", t):
            return "property management"
        return "real estate brokerage"
    if "insurance" in s or re.search(r"insurance|levitt-fuirst", t):
        return "insurance"
    if "accounting" in s or re.search(r"\bcpas?\b|accountants", t):
        return "accounting"
    if re.search(r"\b(llp|p\.?c\.?)$", t) or re.search(r"\bllp\b", t):
        return "legal"
    if "vc-startups" in s:
        return "VC-backed company"
    if any(k in s for k in ("ib-pe", "hedgefund", "financial-services")) or re.search(
            r"capital|partners|advisors|wealth|equity|investment|\bbank\b|valuation|credit union", t):
        return "finance (IB/PE/wealth)"
    if "hospitality" in s or re.search(r"hospitality|restaurant|steak|piers|resort", t):
        return "hospitality"
    if re.search(r"management|-pm|property-management|residential-pm", s) or re.search(r"management|property services", t):
        return "property management"
    if "real-estate" in s or "brokerage" in s or "re-expansion" in s:
        return "real estate brokerage"
    if re.search(r"excavat|contracting|industries|construction|logistics|energy|atlantic westchester", t):
        return "construction & trades"
    return "other"


def touch(x: dict) -> tuple[str, str]:
    """-> (touch class, the note fragment that set it)."""
    if x["stage"] == "sourced":
        return "fresh", ""
    n = x.get("notes") or ""
    frags = [f.strip() for f in re.split(r"\s·\s|\n|\|\|", n)]
    for rx, cls in ((DM_CONVO, "dm_conversation"), (WARM, "warm_handoff"), (CALLBACK, "callback_asked"),
                    (DIALED, "dialed_no_dm")):
        for f in frags:
            if rx.search(f) and len(f) < 260:
                return cls, f[:160]
    return "contacted_no_call_logged", ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", default="2026-10-19", help="Monday of the dial week")
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--per-day", type=int, default=50)
    ap.add_argument("--retouch-max", type=int, default=100, help="cap on already-contacted leads")
    ap.add_argument("--industry-cap", type=float, default=0.40, help="max share of FRESH slots for one industry")
    ap.add_argument("--out")
    a = ap.parse_args()
    monday = dt.date.fromisoformat(a.week)
    days = [monday + dt.timedelta(days=i) for i in range(4)]

    deals = json.loads(DEALS.read_text(encoding="utf-8-sig"))["deals"]
    side = json.loads(SIDECAR.read_text(encoding="utf-8-sig")).get("leads", {})
    ob = json.loads(OUTBOUND.read_text(encoding="utf-8-sig"))
    dyno = {p["lead_id"]: p for p in ob.get("per_lead", [])}

    excluded = Counter()
    rows = []
    cohort = defaultdict(Counter)
    for x in deals:
        ind = industry(x)
        tc, frag = touch(x) if x["stage"] in ("sourced", "contacted") else ("", "")
        n = (x.get("notes") or "") + " " + (x.get("next_action") or "")
        if x["stage"] == "contacted":
            cohort[ind]["contacted"] += 1
            cohort[ind][tc] += 1
            if HARD_NO.search(n):
                cohort[ind]["hard_no"] += 1
        if x["stage"] not in ("sourced", "contacted"):
            excluded["stage " + x["stage"]] += 1; continue
        src = x.get("source") or ""
        if src.startswith("enterprise:"):
            excluded["enterprise pipeline"] += 1; continue
        if "wow-" in src:
            excluded["WOW internship leads"] += 1; continue
        q = x.get("qual") or {}
        if q.get("disqualified"):
            excluded["disqualified"] += 1; continue
        if DNC.search(n):
            excluded["do-not-contact"] += 1; continue
        ch = x.get("channels") or {}
        if ch.get("phone_verified") is False:
            excluded["phone marked bad"] += 1; continue
        if HARD_NO.search(n):
            excluded["logged hard no / bad number"] += 1; continue
        own = digits(ch.get("phone", ""))
        sc = ((side.get(x["id"]) or {}).get("channels") or {})
        sp = sc.get("phone") or {}
        enr = digits(sp.get("value", "")) if sp.get("confidence") in ("verified", "main-line") else ""
        phone = own or enr
        if not phone:
            excluded["no dialable phone"] += 1; continue
        if phone[:3] in TOLL:
            excluded["toll-free only"] += 1; continue

        hay = (x.get("notes") or "") + " " + (x.get("subtitle") or "")
        if not own:
            pconf, psrc = ("direct" if sp.get("confidence") == "verified" else "main-line"), "bosch sidecar"
        elif GUESSED.search(hay):
            pconf, psrc = "guessed", "deals.json"
        elif ch.get("phone_verified") is True:
            pconf, psrc = "direct (dyno-verified)", "deals.json"
        elif MAIN_LINE.search(hay):
            pconf, psrc = "main-line", "deals.json"
        else:
            pconf, psrc = "unverified", "deals.json"
        tri = phone[:3] in TRI

        email = ch.get("email", "") or ""
        es = email_status(email)
        se = sc.get("email") or {}
        if se.get("confidence") == "verified":
            email, es = se.get("value", ""), "verified (bosch)"
        li = ch.get("linkedin", "") or ""
        sl = sc.get("linkedin") or {}
        if not li and sl.get("confidence") == "verified":
            li = sl.get("value", "")

        bonus_touch = {"dm_conversation": 30, "warm_handoff": 25, "callback_asked": 15,
                       "contacted_no_call_logged": 12, "dialed_no_dm": 8, "fresh": 0}[tc]
        bonus_phone = {"direct (dyno-verified)": 8, "direct": 8, "main-line": 0, "unverified": -3, "guessed": -15}[pconf]
        bonus_mkt = 10 if tri else -10
        pri = x.get("priority")
        bonus_pri = {"green": 20, "yellow": 5, "red": -20}.get(pri or "", 0)
        score = int(q.get("score") or 0)
        rank = score + bonus_touch + bonus_phone + bonus_mkt + bonus_pri

        why = [f"qual {score} ({q.get('band','?')} · fit {q.get('fit',0)} / intent {q.get('intent',0)})"]
        if tc == "dm_conversation":
            why.append("already talked to a DM: " + frag)
        elif tc == "warm_handoff":
            why.append("warm hand-off never closed: " + frag)
        elif tc == "callback_asked":
            why.append("asked to call back, never called back: " + frag)
        elif tc == "contacted_no_call_logged":
            why.append(f"marked contacted {x.get('updated','')} (email/route wave), no call outcome on record")
        elif tc == "dialed_no_dm":
            why.append("dialed, never reached the DM: " + frag)
        else:
            why.append("fresh: never touched")
        sig = re.search(r"Signal:\s*([^·]{10,140})", x.get("notes") or "")
        if sig:
            why.append("signal: " + sig.group(1).strip())
        if pri:
            why.append(f"Kenneth flagged {pri}")
        if not tri:
            why.append("area code outside NY/NJ/CT")

        # Best channel: the thread that is already open beats a new one.
        named_email = es in ("named", "verified (bosch)")
        given = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", frag or "")
        if given and tc == "warm_handoff":
            email, es, named_email = given.group(0).rstrip("."), "given by GK on a call", True
        if tc == "warm_handoff" and re.search(r"email", frag, re.I) and named_email:
            best, backup = "email reply to the hand-off (draft), then call same day", "phone"
        elif tc in ("dm_conversation", "warm_handoff", "callback_asked"):
            best = "phone: ask for the DM by name, reference the last call"
            backup = "email (draft)" if named_email else ("LinkedIn DM (draft, manual)" if li else "re-dial PM block")
        elif pconf.startswith("direct"):
            best = "phone: direct line"
            backup = "email (draft)" if named_email else ("LinkedIn DM (draft, manual)" if li else "voicemail + re-dial")
        else:
            best = "phone: main line, ask for the DM by name"
            backup = "email (draft)" if named_email else ("LinkedIn DM (draft, manual)" if li else "voicemail + re-dial")

        contact = (x.get("subtitle") or "").split("·")[0].strip()
        role = "·".join((x.get("subtitle") or "").split("·")[1:]).strip()
        rows.append({
            "id": x["id"], "company": x["title"], "contact": contact, "role": role[:80], "industry": ind,
            "market": "Tri-State" if tri else f"outside ({CODES.get(phone[:3], '?')})",
            "phone": fmt(phone), "phone_status": pconf, "phone_source": psrc,
            "stage": x["stage"], "touch": "re-touch" if tc != "fresh" else "fresh", "touch_class": tc,
            "last_touch": x.get("updated", "") if tc != "fresh" else "",
            "qual_score": score, "band": q.get("band", ""), "priority": pri or "",
            "rank_score": rank, "why": " | ".join(why)[:420],
            "best_channel": best, "backup_channel": backup,
            "email": email if es != "none" else "", "email_status": es, "linkedin": li,
            "dyno_channels": ",".join((dyno.get(x["id"]) or {}).get("channels") or []),
            "_phone": phone,
        })

    rows.sort(key=lambda r: (-r["rank_score"], r["company"].lower()))
    # One switchboard = one dial. Keep the best-ranked lead, carry the rest along.
    seen, dedup = {}, []
    for r in rows:
        if r["_phone"] in seen:
            seen[r["_phone"]]["shares_number_with"] += ("; " if seen[r["_phone"]]["shares_number_with"] else "") + r["company"]
            excluded["shared switchboard (merged)"] += 1
            continue
        r["shares_number_with"] = ""
        seen[r["_phone"]] = r
        dedup.append(r)

    retouch = [r for r in dedup if r["touch"] == "re-touch"][: a.retouch_max]
    fresh_pool = [r for r in dedup if r["touch"] == "fresh"]
    n_fresh = a.n - len(retouch)
    cap = int(n_fresh * a.industry_cap)
    fresh, by_ind, spill = [], Counter(), []
    for r in fresh_pool:
        if len(fresh) >= n_fresh:
            break
        if by_ind[r["industry"]] >= cap:
            spill.append(r); continue
        fresh.append(r); by_ind[r["industry"]] += 1
    pick = sorted(retouch + fresh, key=lambda r: (-r["rank_score"], r["company"].lower()))[: a.n]

    # Day plan. Every warm thread (a human already spoke to us) goes Monday: they are
    # the likeliest bookings and need the most days of follow-up before Fri/Sat.
    # Everything else is split evenly so every day carries both re-touches and fresh
    # dials -- a fresh lead first dialed Thursday gets one attempt before the call days.
    warm_cls = ("dm_conversation", "warm_handoff", "callback_asked")
    for i, r in enumerate(pick):
        r["rank"] = i + 1
    warm = [r for r in pick if r["touch_class"] in warm_cls]
    rest_re = [r for r in pick if r["touch"] == "re-touch" and r["touch_class"] not in warm_cls]
    rest_fr = [r for r in pick if r["touch"] == "fresh"]
    plan = {0: list(warm)}
    free0 = max(a.per_day - len(warm), 0)
    share_re = round(len(rest_re) * free0 / max(len(rest_re) + len(rest_fr), 1))
    plan[0] += rest_re[:share_re] + rest_fr[:free0 - share_re]
    rest_re, rest_fr = rest_re[share_re:], rest_fr[free0 - share_re:]
    for k in (1, 2, 3):
        left = 4 - k
        nr, nf = -(-len(rest_re) // left), -(-len(rest_fr) // left)
        plan[k] = rest_re[:nr] + rest_fr[:nf]
        rest_re, rest_fr = rest_re[nr:], rest_fr[nf:]
    for k, rs in plan.items():
        for r in rs:
            r["day"] = days[k].strftime("%a %m-%d")
    pick.sort(key=lambda r: (r["day"][4:], r["rank"]))
    for i, r in enumerate(pick):
        # Warm threads in the morning block; cold dials split AM/PM so a no-answer gets a PM re-dial.
        r["block"] = "AM 9:30-11:30 ET" if (r["touch_class"] in ("dm_conversation", "warm_handoff", "callback_asked") or i % 2 == 0) else "PM 1:30-4:00 ET"

    cols = ["rank", "day", "block", "company", "contact", "role", "industry", "market", "phone", "phone_status",
            "phone_source", "best_channel", "backup_channel", "email", "email_status", "linkedin", "stage", "touch",
            "touch_class", "last_touch", "qual_score", "band", "priority", "rank_score", "why",
            "shares_number_with", "dyno_channels", "id"]
    out = Path(a.out) if a.out else ROOT / f"areas/auctus/lambo/dial-sheet-{a.week}.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(pick)

    # Report (stdout) -- every number below is a count from the files read.
    print(f"wrote {out} ({len(pick)} rows)")
    print("eligible after exclusions:", len(dedup), "| re-touch eligible:",
          sum(1 for r in dedup if r['touch'] == 're-touch'), "| fresh eligible:", len(fresh_pool))
    print("excluded:", dict(excluded))
    print("picked by touch_class:", dict(Counter(r["touch_class"] for r in pick)))
    print("picked by industry:", dict(Counter(r["industry"] for r in pick)))
    print("picked by phone_status:", dict(Counter(r["phone_status"] for r in pick)))
    print("picked by market:", dict(Counter(r["market"] for r in pick)))
    print("picked by best_channel:", dict(Counter(r["best_channel"] for r in pick)))
    print("picked with named/verified email:", sum(1 for r in pick if r["email_status"] in ("named", "verified (bosch)")),
          "| with linkedin:", sum(1 for r in pick if r["linkedin"]))
    print("per day:", dict(Counter(r["day"] for r in pick)))
    print("fresh industry cap:", cap, "spilled:", len(spill))
    print("\ncohort tape (contacted only, from notes):")
    for ind, c in sorted(cohort.items(), key=lambda kv: -kv[1]["contacted"]):
        print(f"  {ind:28s} contacted {c['contacted']:3d} | DM convo {c['dm_conversation']:2d} | warm hand-off "
              f"{c['warm_handoff']:2d} | dialed no DM {c['dialed_no_dm']:3d} | callback asked {c['callback_asked']:2d} | no call logged {c['contacted_no_call_logged']:3d} | hard no/bad # {c['hard_no']:2d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
