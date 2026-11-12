# -*- coding: utf-8 -*-
"""Confirm common-ground leads' CURRENT firm and seat type on FINRA BrokerCheck (public API, read-only). Class C.

    py -3 bin/career/brokercheck_confirm.py            # all confirm_seat leads -> store upsert
    py -3 bin/career/brokercheck_confirm.py --dry      # print only

Verdicts (written to the store's status/seat/note):
  confirmed     an exact-name BrokerCheck record is currently registered at the stored firm (seat = registration type)
  held          confirmed at the firm, but the registration is IB (Series 79) or research only, or carries a wealth
                signal (active investment-adviser registration or Series 65/66): not an S&T seat until a bio says so
  confirm_seat  no record (quants and tech staff often aren't registered: absence is NOT evidence of a move),
                or the name is ambiguous. A possible move is written to `note`, never applied automatically.
"""
import io, json, os, re, subprocess, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common_ground as CG

API = "https://api.brokercheck.finra.org/search/individual"
ALIAS = {"jpmorgan": r"J\.?\s?P\.?\s?MORGAN|JPMORGAN", "goldman": r"GOLDMAN", "morgan": r"MORGAN STANLEY", "jane": r"JANE STREET",
         "drw": r"\bDRW\b", "sig": r"SUSQUEHANNA", "susquehanna": r"SUSQUEHANNA", "jump": r"JUMP TRADING", "blackrock": r"BLACKROCK",
         "deutsche": r"DEUTSCHE|DB SECURITIES", "bmo": r"\bBMO\b", "bny": r"\bBNY\b|PERSHING", "bank": r"BOFA|MERRILL|BANC OF AMERICA|BANK OF AMERICA",
         "hsbc": r"HSBC", "rbc": r"\bRBC\b", "smbc": r"SMBC|NIKKO", "ubs": r"\bUBS\b", "bnp": r"\bBNP\b", "btig": r"\bBTIG\b",
         "barclays": r"BARCLAYS", "two": r"TWO SIGMA", "citadel": r"CITADEL", "icap": r"ICAP", "trillium": r"TRILLIUM", "bbva": r"BBVA",
         "redburn": r"REDBURN|ROTHSCHILD", "balyasny": r"BALYASNY", "merrill": r"MERRILL|BOFA", "wells": r"WELLS FARGO",
         "citi": r"CITIGROUP|CITIBANK", "jefferies": r"JEFFERIES", "mizuho": r"MIZUHO", "nomura": r"NOMURA", "optiver": r"OPTIVER",
         "imc": r"\bIMC\b", "virtu": r"VIRTU", "scotiabank": r"SCOTIA", "td": r"\bTD SECURITIES\b"}
SEAT = [("57", "trader (Series 57)"), ("7", "registered rep / sales (Series 7)"), ("79", "investment banking (Series 79)"),
        ("86", "research analyst (Series 86)"), ("87", "research analyst (Series 87)"), ("99", "operations (Series 99)"),
        ("3", "futures (Series 3)")]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def firm_re(firm):
    words = re.sub(r"\(.*?\)|\*", "", firm).lower().replace(".", "").split()
    w = words[0] if words else ""
    return ALIAS.get(w, re.escape(w.upper()))


def name_parts(name):
    n = re.sub(r"'\d+|,.*$", "", name).strip().split()
    return n[0].lower().strip("."), n[-1].lower()


def exams(crd):
    try:
        d = get("%s/%s?hl=true&nrows=12&start=0&r=25&wt=json" % (API, crd))
        content = json.loads(d["hits"]["hits"][0]["_source"]["content"])
    except Exception:
        return []
    out = []
    for cat in ("stateExamCategory", "principalExamCategory", "productExamCategory"):
        for e in content.get(cat, []) or []:
            m = re.search(r"\d+", e.get("examCategory", ""))
            if m:
                out.append(m.group(0))
    return sorted(set(out), key=lambda x: int(x))


def check(lead):
    first, last = name_parts(lead["name"])
    q = urllib.parse.quote(lead["name"].replace(".", " "))
    try:
        hits = get("%s?query=%s&hl=true&nrows=12&start=0&r=25&sort=score+desc&wt=json" % (API, q))["hits"]["hits"]
    except Exception as e:
        return {"verdict": "confirm_seat", "note": "brokercheck error %s" % str(e)[:40]}
    exact = [h["_source"] for h in hits if h["_source"].get("ind_lastname", "").lower() == last
             and h["_source"].get("ind_firstname", "").lower().startswith(first[:1])]
    fr = firm_re(lead["firm"])
    at = [s for s in exact if any(re.search(fr, e.get("firm_name", ""), re.I) for e in s.get("ind_current_employments", []))]
    if len(at) == 1:
        s = at[0]
        emp = next(e for e in s["ind_current_employments"] if re.search(fr, e.get("firm_name", ""), re.I))
        ex = exams(s["ind_source_id"])
        seat = next((label for code, label in SEAT if code in ex), "registered (no product exam listed)")
        st = "held" if (("79" in ex or "86" in ex or "87" in ex) and "57" not in ex and "7" not in ex) else "confirmed"
        # Wealth signal (2026-11-12, Sheng + O'Brien slipped through as "confirmed"): an active investment-adviser
        # registration or a Series 65/66 means a wealth/advisory seat at a wirehouse branch, whatever 7/57 history
        # sits beside it. Held until a dated public bio shows a markets desk.
        wealth = s.get("ind_ia_scope") == "Active" or "65" in ex or "66" in ex
        if wealth:
            st, seat = "held", "investment-adviser rep / wealth (IA %s, exams %s)" % (s.get("ind_ia_scope", "?"), "+".join(e for e in ex if e in ("65", "66")) or "none")
        return {"verdict": st, "seat": "%s at %s, %s (BrokerCheck, in industry since %s)" % (
                    seat, emp.get("firm_name", "").title(), (emp.get("branch_city") or "").title(), s.get("ind_industry_cal_date", "")[:4]),
                "note": "BrokerCheck CRD %s; exams %s%s" % (s["ind_source_id"], ",".join(ex) or "none",
                        "; WEALTH SIGNAL: IA-registered or Series 65/66, a markets seat needs a dated public bio" if wealth else ""),
                "source_url": None, "crd": s["ind_source_id"]}
    if len(at) > 1:
        return {"verdict": "confirm_seat", "note": "BrokerCheck: %d people with this name at the firm, ambiguous" % len(at)}
    if len(exact) == 1 and exact[0].get("ind_current_employments"):
        f = exact[0]["ind_current_employments"][0].get("firm_name", "")
        return {"verdict": "confirm_seat", "note": "BrokerCheck: one %s registered at %s, not the stored firm: possible move, confirm" % (lead["name"], f.title())}
    return {"verdict": "confirm_seat", "note": "not on BrokerCheck (common for quant/tech seats)" if not exact else "BrokerCheck: name match not at firm"}


def main(dry):
    rows = [CG.crm_status(r) for r in CG.load()]
    todo = [r for r in rows if r.get("status") == "confirm_seat"]
    updates, tally = [], {}
    for r in todo:
        res = check(r)
        tally[res["verdict"]] = tally.get(res["verdict"], 0) + 1
        print("%-12s %-22s %-24s %s" % (res["verdict"], r["name"][:22], r["firm"][:24], (res.get("seat") or res.get("note", ""))[:90]))
        u = {"name": r["name"], "firm": r["firm"], "status": res["verdict"], "note": res.get("note", "")}
        if res.get("seat"):
            u["seat"] = res["seat"]
            u["evidence"] = (r.get("evidence", "") + " | firm confirmed on BrokerCheck CRD %s" % res["crd"]).strip(" |")
        updates.append(u)
        time.sleep(0.4)
    print(json.dumps(tally))
    if not dry and updates:
        tmp = os.path.join(os.path.dirname(CG.STORE), ".bc-upsert.json")
        io.open(tmp, "w", encoding="utf-8").write(json.dumps(updates, ensure_ascii=False))
        CG.upsert(tmp)
        os.remove(tmp)


if __name__ == "__main__":
    main("--dry" in sys.argv)
