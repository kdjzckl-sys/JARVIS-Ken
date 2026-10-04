import csv, json, sys
P = "JARVIS/wiki/raw/agents/bmw/2026-09-30-njny-accounting.csv"
rows = list(csv.DictReader(open(P, encoding="utf-8")))
H = list(rows[0].keys())
by = {r["company"]: r for r in rows}

def upd(co, **kw):
    r = by[co]
    for k, v in kw.items():
        if k == "notes_add":
            r["notes"] = (r["notes"] + " " + v).strip()
        else:
            r[k] = v

upd("RBSM LLP", linkedin_url="https://www.linkedin.com/in/peter-stefanou-43b31a11/",
    notes_add="LinkedIn 2026-10-02: /in/peter-stefanou-43b31a11/ result title 'Peter Stefanou - Partner at RBSM LLP' (name+firm match; title shows Partner not MP) - chosen over sparse duplicate /in/peter-stefanou-1bb64b6/.")
upd("Peretz, Resnick, Mitgang & Marcus, LLP", linkedin_url="https://www.linkedin.com/in/bob-mitgang-5066308/",
    notes_add="LinkedIn 2026-10-02: result title 'Bob Mitgang - Peretz, Resnick, Mitgang & Marcus, LLP.' (name+firm match; title not shown).")
upd("hfco (Haefele Flanagan & Co., PC)",
    notes_add="LinkedIn PROBABLE (not shipped): /in/jim-haefele-59203a2/ titled 'Jim Haefele - Moorestown, New Jersey' - firm not in title. /in/jameshaefele/ is a DIFFERENT person. Grubb + Smith: no profile matched. BusinessWire 2025-02-18 confirms Leading Partner.")
upd("Firley, Moran, Freer & Eassa CPA, P.C.",
    notes_add="LinkedIn PROBABLE (not shipped): /in/andrea-labarge-cpa-cgma-934a1b6/ titled 'Andrea LaBarge, CPA, CGMA - Syracuse' - firm not in title.")
upd("Lutz, Selig & Zeronda, CPAs, L.L.P.",
    notes_add="LinkedIn PROBABLE (not shipped): /in/jeff-klahr-cpa-0b417b2b/ titled 'Jeff Klahr, CPA - LCS&Z, LLP' - LCS&Z may be a rename (Cannucciari partner); confirm firm name on the call. Partner Christopher Cannucciari /in/christopher-cannucciari-4a991a30/.")
upd("Wei, Wei & Co., LLP",
    notes_add="LinkedIn 2026-10-02 re-check: title 'Liren Wei - Forbes Top 200 CPA / Managing Partner at ...' still truncated before the firm name - kept blank under name+firm rule. EIN Presswire 2025: named to Forbes 2025 Best-in-State CPAs.")
upd("DiMarco, Abiusi & Pascarella CPAs, P.C.",
    notes_add="LinkedIn: Snyder not matched; shareholder Carl Greco /in/carltgreco/ surfaced.")

NEW = []
def add(**kw):
    r = {h: "" for h in H}
    r.update(industry="Accounting", revenue_band="not found", sms_consent="no", twitter="", instagram="")
    r.update(kw); NEW.append(r)

add(company="Lutz and Carr CPAs LLP", hq_city="New York", hq_state="NY",
    headcount="~60 (firm About-page timeline: 50 staff + 10 partners as of 2024; team page lists 11 partners + 9 principals/managers)",
    decision_maker_name="Christopher Bellando", title="Partner, co-Managing Partner (per firm bio)",
    phone="212-697-2299", phone_confidence="main-line", linkedin_url="",
    email_pattern="flast@lutzandcarr.com (one real address pfinegan@lutzandcarr.com printed on NYS ESD pre-qualified CPA list 2026-02-05)",
    email_confidence="pattern-matched",
    signal="name-only (no signal)", signal_source="",
    fit="4", signal_score="1", reachability="3", signal_date="",
    notes="551 Fifth Ave Ste 400, NYC 10176. Self-declared independent: About page 'As so many accounting firms in NYC merge and consolidate, Lutz and Carr remains independent.' Bio: https://lutzandcarr.com/team/christopher-raymond-bellando/pdf/ - other co-MP not named on site. Nonprofit-audit heavy. On NYS ESD film-tax-credit pre-qualified CPA list (Feb 2026). LinkedIn not matched. Hook: 'You stayed independent while most NYC peers sold - here is how a 60-person firm runs leaner than the roll-ups through nonprofit audit season.'")

if __name__ == "__main__":
    extra = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 else []
    for e in extra: add(**e)
    out = rows + NEW
    names = [r["company"].lower() for r in out]
    assert len(names) == len(set(names)), "dup company"
    assert all(r["hq_state"] in ("NJ", "NY") for r in out)
    assert all(r["decision_maker_name"] and r["phone"] for r in out)
    with open(P, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=H); w.writeheader(); w.writerows(out)
    print(len(out), "rows;", sum(1 for r in out if r["signal_date"]), "dated;", sum(1 for r in out if "/in/" in r["linkedin_url"]), "li")
