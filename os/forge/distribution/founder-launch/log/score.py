"""Score the 14-day distribution test for MUSTER and WARRANT against berkshire's FINAL gates.
Class C, stdlib only, reads the five CSVs next to this file, writes scorecard.md next to it.

  py -I os/forge/distribution/founder-launch/log/score.py            # any day; the binding read is 2026-10-28
  py -I .../log/score.py --selftest                                  # proves each outcome fires on synthetic rows

Thresholds are copied from JARVIS/wiki/raw/agents/berkshire/2026-10-13-muster-demand-backtest.md and
...-warrant-demand-backtest.md, section "The 14-day distribution test gate (FINAL, written 17:00 ET, unchanged)".
If a brief changes, change the GATES dict and the quotes in MEASURE.md together.
"""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
Y = lambda v: str(v).strip().lower() in ("y", "yes", "1", "true")

GATES = {
    "MUSTER": dict(min_impr=8000, min_views=100, kill_rate=0.20, go_qs=10, go_rate=0.75, go_payer_role=3,
                   go_payer_signal=3, go_qia=2, strong_qs=25, strong_sub=8),
    "WARRANT": dict(min_impr=8000, min_views=100, min_li_posts_10pct=3, kill_rate=0.20, go_qs=10, go_rate=0.75,
                    go_core=3, go_yes=2, go_qia=2, strong_qs=25, strong_sub=8),
}
M_QS_ROLES = {"BUY", "SELL", "ALT", "VC", "CORPDEV"}
M_PAYER_ROLES = {"BUY", "SELL", "ALT"}
M_PAYER_SIGNAL = {"TERMINAL", "FEED", "SCRAPER"}
W_QS_ROLES = {"PSIRT", "APPSEC", "CTO", "COMPLIANCE"}
W_INFLUENCER = {"ADVISOR", "VENDOR"}
W_CORE = {"50-249", "250-1000"}
W_YES = {"YES2", "YES1"}


def rows(name):
    p = os.path.join(HERE, name)
    with open(p, encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]


def num(v):
    try:
        return float(str(v).replace(",", "").strip() or 0)
    except ValueError:
        return 0.0


def clean(r):
    """The QS checks shared by both ventures (berkshire 'Classification rules, fixed before any data')."""
    return (Y(r["company_checkable"]) and not Y(r["personal_contact"]) and not Y(r["asked_by_kenneth"])
            and not Y(r["competitor"]) and not Y(r["duplicate"]) and not Y(r["test"]))


def qs_muster(r):
    role = r["role"].strip().upper()
    return clean(r) and (role in M_QS_ROLES or (role == "OTHER" and Y(r["role_other_is_icp"])))


def qs_warrant(r):
    role = r["role"].strip().upper()
    size_ok = r["company_size"].strip() not in ("", "1-9")
    return (clean(r) and size_ok and Y(r["maker_sells_in_eu"])
            and (role in W_QS_ROLES or (role == "OTHER" and Y(r["role_other_is_icp"]))))


def score(v, posts, forms, signups, asks):
    g = GATES[v]
    P = [p for p in posts if p["venture"].strip().upper() == v]
    impr = sum(num(p["impressions"]) for p in P)
    clicks = sum(num(p["link_clicks"]) for p in P)
    F = [f for f in forms if f["venture"].strip().upper() == v]
    have_views = any(str(f["form_views"]).strip() for f in F)
    views = sum(num(f["form_views"]) for f in F) if have_views else clicks
    S = [s for s in signups if s["venture"].strip().upper() == v]
    qs = [s for s in S if (qs_muster(s) if v == "MUSTER" else qs_warrant(s))]
    rate = (len(qs) / impr * 1000) if impr else 0.0
    qia = sum(1 for a in asks if a["venture"].strip().upper() == v and Y(a["qs_eligible"]))
    by_src = {}
    for s in qs:
        k = (s["src"].strip() or "direct")
        by_src[k] = by_src.get(k, 0) + 1
    out = dict(venture=v, impressions=int(impr), link_clicks=int(clicks), form_views=int(views),
               views_are_click_proxy=not have_views, signups=len(S), qs=len(qs), qs_per_1k=round(rate, 3),
               qia=qia, qs_by_src=by_src)
    reasons = []
    if v == "MUSTER":
        payer_role = sum(1 for s in qs if s["role"].strip().upper() in M_PAYER_ROLES)
        payer_sig = sum(1 for s in qs if s["qualifier"].strip().upper() in M_PAYER_SIGNAL)
        retail = sum(1 for s in S if s["role"].strip().upper() == "RETAIL")
        out.update(payer_role_qs=payer_role, payer_signal_qs=payer_sig, retail=retail)
        floor_ok = impr >= g["min_impr"] and views >= g["min_views"]
        kill = [x for x, c in (("QS rate < 0.20 per 1,000", rate < g["kill_rate"]), ("<= 2 QS", len(qs) <= 2),
                               ("0 payer-role QS", payer_role == 0)) if c]
        go = (len(qs) >= g["go_qs"] and rate >= g["go_rate"] and payer_role >= g["go_payer_role"]
              and payer_sig >= g["go_payer_signal"] and qia >= g["go_qia"])
        strong = len(qs) >= g["strong_qs"] and payer_role >= g["strong_sub"]
    else:
        core = sum(1 for s in qs if s["company_size"].strip() in W_CORE)
        yes = sum(1 for s in qs if s["qualifier"].strip().upper() in W_YES)
        infl = sum(1 for s in S if s["role"].strip().upper() in W_INFLUENCER)
        li10 = sum(1 for p in P if p["platform"].strip().lower() == "li" and num(p["li_eu_or_target_pct"]) >= 10)
        out.update(core_qs=core, yes_qs=yes, influencers=infl, li_posts_10pct_eu_or_target=li10)
        floor_ok = impr >= g["min_impr"] and views >= g["min_views"] and li10 >= g["min_li_posts_10pct"]
        kill = [x for x, c in (("QS rate < 0.20 per 1,000", rate < g["kill_rate"]),
                               ("<= 2 maker-side QS", len(qs) <= 2)) if c]
        go = (len(qs) >= g["go_qs"] and rate >= g["go_rate"] and core >= g["go_core"] and yes >= g["go_yes"]
              and qia >= g["go_qia"])
        strong = len(qs) >= g["strong_qs"] and core >= g["strong_sub"]
    if not floor_ok:
        outcome = "NO-READ"
        reasons.append("validity floor not met")
    elif kill:
        outcome = "KILL"
        reasons += kill
    elif go and strong:
        outcome = "STRONG GO"
    elif go:
        outcome = "GO"
    else:
        outcome = "HOLD"
    out.update(outcome=outcome, reasons=reasons)
    return out


ACTION = {
    "GO": "Send to /greenlight with this scorecard. No product code until the council votes.",
    "STRONG GO": "Send to /greenlight with this scorecard. No product code until the council votes.",
    "KILL": "Stop distribution for this venture. No build. ANVIL updates its registry entry with the date and this file.",
    "HOLD": "No build. A second window only by a /decide entry.",
    "NO-READ": "No build. A second window needs a /decide entry naming what changes in the channel.",
}


def main(base=HERE):
    global HERE
    HERE = base
    posts, forms, signups, asks = rows("posts.csv"), rows("forms.csv"), rows("signups.csv"), rows("asks.csv")
    res = [score(v, posts, forms, signups, asks) for v in ("MUSTER", "WARRANT")]
    L = ["# Scorecard (log/score.py)", "",
         "Gates: berkshire 2026-10-13 demand-backtest briefs, FINAL. Window 2026-10-14 to 10-27; binding read 2026-10-28.", ""]
    for r in res:
        L.append("## %s: **%s**" % (r["venture"], r["outcome"]))
        L.append("")
        for k, val in r.items():
            if k not in ("venture", "outcome"):
                L.append("- %s: %s" % (k, val))
        if r["views_are_click_proxy"]:
            L.append("- NOTE: no form-view count logged, so form_views = summed link clicks (proxy).")
        L.append("- Action: " + ACTION[r["outcome"]])
        L.append("")
    open(os.path.join(HERE, "scorecard.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))
    return res


def selftest():
    import tempfile
    d = tempfile.mkdtemp(prefix="score-selftest-")
    hdr = {"posts.csv": "date,day,venture,platform,post_ref,impressions,link_clicks,engagements,saves,li_eu_or_target_pct,notes",
           "forms.csv": "date,venture,form_views,submissions",
           "asks.csv": "date,venture,platform,kind,qs_eligible,asked_for,notes",
           "signups.csv": "row_id,date,venture,src,p,role,role_other_is_icp,company_size,qualifier,company_checkable,"
                          "maker_sells_in_eu,personal_contact,asked_by_kenneth,competitor,duplicate,test,notes"}

    def write(posts, forms, sign, asks):
        for fn, body in (("posts.csv", posts), ("forms.csv", forms), ("signups.csv", sign), ("asks.csv", asks)):
            open(os.path.join(d, fn), "w", encoding="utf-8").write(hdr[fn] + "\n" + "\n".join(body) + "\n")

    def m(i, role, q):
        return "%d,2026-10-15,MUSTER,li,d01,%s,,,%s,y,,n,n,n,n,n," % (i, role, q)

    def w(i, role, size, q):
        return "%d,2026-10-15,WARRANT,li,d02,%s,,%s,%s,y,y,n,n,n,n,n," % (i, role, size, q)

    li10 = ["2026-10-1%d,0%d,WARRANT,li,d0%d,0,0,0,0,12," % (i, i, i) for i in (2, 4, 6)]
    cases = []
    # MUSTER GO: 12 QS on 10,000 impressions (1.2/1k), 4 payer roles with terminal, 2 asks
    write(["2026-10-14,01,MUSTER,li,d01,10000,150,0,0,,"], ["2026-10-14,MUSTER,150,12"],
          [m(i, "BUY", "TERMINAL") for i in range(4)] + [m(10 + i, "VC", "NONE") for i in range(8)],
          ["2026-10-16,MUSTER,li,DM,y,history,", "2026-10-17,MUSTER,x,DM,y,pricing,"])
    cases.append(("MUSTER", "GO"))
    r = main(d)
    assert r[0]["outcome"] == "GO", r[0]
    # MUSTER KILL: 0 payer-role QS
    write(["2026-10-14,01,MUSTER,li,d01,10000,150,0,0,,"], ["2026-10-14,MUSTER,150,5"],
          [m(i, "VC", "NONE") for i in range(5)], [])
    assert main(d)[0]["outcome"] == "KILL"
    # MUSTER NO-READ: 5,000 impressions
    write(["2026-10-14,01,MUSTER,li,d01,5000,150,0,0,,"], ["2026-10-14,MUSTER,150,5"],
          [m(i, "BUY", "TERMINAL") for i in range(5)], [])
    assert main(d)[0]["outcome"] == "NO-READ"
    # MUSTER HOLD: 6 QS, 3 payer, rate 0.6
    write(["2026-10-14,01,MUSTER,li,d01,10000,150,0,0,,"], ["2026-10-14,MUSTER,150,6"],
          [m(i, "SELL", "SCRAPER") for i in range(3)] + [m(9 + i, "VC", "NONE") for i in range(3)], [])
    assert main(d)[0]["outcome"] == "HOLD"
    # WARRANT GO with LI geography floor met; then NO-READ when floor fails; then a test row and a duplicate never count
    wp = ["2026-10-15,02,WARRANT,x,d02,4000,60,0,0,,"] + [x.replace(",0,0,0,0,12,", ",2000,30,0,0,12,") for x in li10]
    write(wp, ["2026-10-15,WARRANT,150,12"],
          [w(i, "PSIRT", "50-249", "YES1") for i in range(4)] + [w(10 + i, "CTO", "10-49", "NOTYET") for i in range(7)],
          ["2026-10-16,WARRANT,li,DM,y,design-partner slot,", "2026-10-18,WARRANT,li,email,y,call,"])
    assert main(d)[1]["outcome"] == "GO", main(d)[1]
    write(wp[:2], ["2026-10-15,WARRANT,150,12"], [w(i, "PSIRT", "50-249", "YES1") for i in range(11)], [])
    assert main(d)[1]["outcome"] == "NO-READ"
    write(wp, ["2026-10-15,WARRANT,150,3"],
          [w(1, "PSIRT", "50-249", "YES1"), w(2, "ADVISOR", "50-249", "YES1"),
           w(3, "PSIRT", "50-249", "YES1").replace(",n,n,n,n,n,", ",n,n,n,n,y,"),
           w(4, "PSIRT", "1-9", "YES1")], [])
    rr = main(d)[1]
    assert rr["qs"] == 1 and rr["outcome"] == "KILL", rr
    print("\nSELFTEST PASS: GO, KILL, NO-READ, HOLD (MUSTER); GO, NO-READ, KILL with test/influencer/size exclusions (WARRANT)")
    import shutil
    shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
