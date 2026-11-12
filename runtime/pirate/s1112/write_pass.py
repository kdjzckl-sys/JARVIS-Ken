import datetime, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "C:/Users/lionelke/Downloads/JARVIS/"
D = datetime.date
for d, want in [(D(2026, 12, 3), "Thu"), (D(2026, 12, 4), "Fri"), (D(2026, 12, 7), "Mon"), (D(2026, 12, 17), "Thu"), (D(2026, 12, 18), "Fri"), (D(2026, 12, 21), "Mon"), (D(2027, 2, 25), "Thu"), (D(2027, 1, 8), "Fri")]:
    assert d.strftime("%a") == want, (d, d.strftime("%a"), want)
print("weekdays OK")

DP = "Mr. Bauer: I'm a PM at Hall Street Fund, Seton Hall's student-run fund. Would you do 30 min on Zoom with two of our analysts, Thu Feb 25 at 6pm ET? None of us has seen concentrated-stock advice up close, and you give it. A 15-min call works too, and a no is fine. Kenneth Lionel"
DQ = "Mr. DeMarzo: I'm a PM at Hall Street Fund, Seton Hall's student-run fund. Would you do 30 min on Zoom with two of our analysts, Thu Feb 25 at 6:45pm ET? You took a Seton Hall MBA into wealth management at Merrill, the side we see least. A 15-min call works too; a no is fine. Kenneth Lionel"
DR = "Mr. Pigott: I'm a PM at Hall Street Fund, Seton Hall's student-run fund. Would you do 30 min on Zoom with two of our analysts, Thu Feb 25 at 7:30pm ET? You work with business owners on retirement strategy, a side of markets we don't see. A 15-min call works too; a no is fine. Kenneth Lionel"
n = {k: len(v) for k, v in [("DP", DP), ("DQ", DQ), ("DR", DR)]}
print("char counts", n)
assert all(v <= 300 for v in n.values())

now = datetime.datetime.now()
stamp = now.strftime("%Y-%m-%d %H:%M")

PIPE = f"""

## 2026-11-12: THREE VERIFIED (NET-NEW, FROM A VEIN NO RUN HAD TOUCHED: WIREHOUSE ADVISOR TEAM PAGES). DRAFTS DP (BAUER), DQ (DEMARZO), DR (PIGOTT) OPEN SPRING ZOOM 5 (WEALTH SEATS)

**Verdict on sourcing: 3 net-new verified against a 5-10 target.** That's below target, and the count is what the gate let through, not padding. Fourteen more Seton Hall ties from the same vein failed on class year and went to `unverified.md`.

**The door.** Before this pass, `advisor.morganstanley.com`, `advisor.ml.com` / `fa.ml.com`, `advisors.ubs.com`, `fa.wellsfargoadvisors.com`, `us.rbcwealthmanagement.com` and `wealthpartners.jpmorgan.com` had **0 mentions** across `pipeline.md` and `unverified.md`. Wirehouse advisor pages print education in the advisor's own words, and some print the year. Method: 9 domain-restricted searches, then direct fetches of 26 pages (Python, declared browser UA, firm pages only, never LinkedIn). **Merrill and J.P. Morgan pages fetch cleanly. Morgan Stanley closes the connection on every fetch (urllib and curl). Wells Fargo and some UBS pages return 403.** So the MS names below are search-snippet only and stay in `unverified.md` until Kenneth opens the page in a browser.

**Seat fit.** All three are tier 3 in the agent file: wealth at a large NJ shop, 20-25 minutes from South Orange. None is S&T. They're added because they clear the gate and they're local, not because they outrank the S&T rows.

| Name | Firm | Title / seat | Seton Hall tie | Source (fetched 2026-11-12) | Status |
|---|---|---|---|---|---|
| **Joseph Bauer** | Merrill Wealth Management (Bank of America), Iselin NJ (Metro Park); Bauer Dammann Palumbo & Malewski Group | **Senior Vice President, Wealth Management Advisor.** CPWA. Series 7, 9, 10, 24, 31, 63, 65. Advises on concentrated stock positions, company stock options, alternatives. In the industry since 1995, at Merrill since early 2009 | **B.S. Finance, Seton Hall University, 1995** (*"I earned my B.S. degree in Finance from Seton Hall University in 1995."*) | https://advisor.ml.com/sites/nj/metro-park-nj/joseph_bauer | drafted (DP) |
| **Joseph DeMarzo** | Merrill Wealth Management, Florham Park NJ (100 Campus Drive) | **Senior Vice President, Wealth Management Advisor** | **MBA, Seton Hall University, 2010.** B.S. Fairfield University 2005 (*"a Master of Business Administration from Seton Hall University in 2010"*) | https://advisor.ml.com/sites/nj/morristown-nj/josephdemarzo | drafted (DQ) |
| **Bernie Pigott** | Merrill Wealth Management, Westfield NJ; The BNP Group | **Financial Advisor, Senior Portfolio Advisor.** Focus: wealth management and business retirement strategies for business owners, executives and individuals | **Seton Hall graduate, 1994** (*"Bernie graduated from Seton Hall University in 1994."*). **The page doesn't print the degree type.** Don't name a degree in any draft | https://advisor.ml.com/sites/nj/westfield-nj/the-bnp-group/bernie.pigott | drafted (DR) |

**No emails are printed on any of the three pages. None was guessed.** Each draft is a LinkedIn connection note. If Kenneth can't find the profile, the same text goes in the "Get in touch" form on the Merrill page.

### DRAFTS WRITTEN: DP, DQ, DR. Three cold first touches on a new evening, Spring Zoom 5 (Thu 2027-02-25), because spring Feb 4 / 11 / 18 is fully asked

**Why new first touches, not follow-ups:** follow-up text already exists for every live send through 12-02 (DG, DH, DI2, DJ2, DK2, DL2, DM2, DO2). These three rows are new and local, and none has a seat yet. `events.md` now carries **Spring Zoom 5, Thu 2027-02-25**, three 30-minute seats at 6:00, 6:45 and 7:30pm ET, same format as Spring Zoom 2-4.

**Two rules for all three:**
1. **Feb 25 isn't confirmed with the fund.** It joins Feb 4 / 11 / 18 on the same open item: the fund confirms the spring calendar before any of these goes out. If the date moves, re-date all three together, once, and keep the text.
2. **Warm sends go first.** CV (Advancement), DE (Glory) and DF (Gaudenzi, due today, Thu 11-12) outrank all three.

### DRAFT DP: Joseph Bauer · Merrill, SVP, Wealth Management Advisor (Iselin) · COLD FIRST TOUCH · LinkedIn connection note ({n['DP']}/300) · send **Thu 2026-12-03**

- **Ask:** Spring Zoom 5, **Thu 2027-02-25, 6:00pm ET, 30 min, two Hall Street Fund analysts.** **Fallback:** a 15-min call. **Out:** "a no is fine."
- **Why him:** his page names concentrated stock positions and company stock options. The fund's analysts size positions in a book. They have never heard how a single-stock position gets unwound for a client.
- **Guardrails:** no class year in the copy, no BofA product talk, no Auctus, no Alt. Ego.
- **Follow-up trigger:** accepted and no reply by **Thu 12-17** → one nudge (not yet written). Quiet by **Fri 2027-01-08** → `quiet`, next touch fall 2027.

> {DP}

### DRAFT DQ: Joseph DeMarzo · Merrill, SVP, Wealth Management Advisor (Florham Park) · COLD FIRST TOUCH · LinkedIn connection note ({n['DQ']}/300) · send **Fri 2026-12-04**

- **Ask:** Spring Zoom 5, **Thu 2027-02-25, 6:45pm ET, 30 min, two analysts.** **Fallback:** a 15-min call. **Out:** "a no is fine."
- **Why him:** the closest thing to a near-peer in this batch. His Seton Hall MBA is printed as 2010, and he's an SVP at Merrill now. He's also the only one of the three whose tie is the graduate school.
- **Guardrails:** don't say he did the MBA while working (not printed). No class year, no Auctus, no Alt. Ego.
- **Follow-up trigger:** accepted and no reply by **Fri 12-18** → one nudge. Quiet by **Fri 2027-01-08**.

> {DQ}

### DRAFT DR: Bernie Pigott · Merrill, Financial Advisor, Senior Portfolio Advisor (Westfield) · COLD FIRST TOUCH · LinkedIn connection note ({n['DR']}/300) · send **Mon 2026-12-07**

- **Ask:** Spring Zoom 5, **Thu 2027-02-25, 7:30pm ET, 30 min, two analysts.** **Fallback:** a 15-min call. **Out:** "a no is fine."
- **Why him:** business retirement strategy for owners and executives. That's institutional money run for a business, a seat none of the spring asks covers.
- **Guardrails:** **name no degree** (the page prints only the year). No class year in the copy, no Auctus, no Alt. Ego.
- **Follow-up trigger:** accepted and no reply by **Mon 12-21** → one nudge. Quiet by **Fri 2027-01-08**.

> {DR}

**Next door from this vein:** open the Morgan Stanley pages in a real browser (Kenneth, interactive, firm pages only): McNamee (Finance '97 per the snippet), Moretti, Scavelli, DaCunha, DeMarco, the Riccas, Manuelian. Read the year off the page, and any that print one get promoted. Merrill has more NJ offices than this pass searched (Red Bank, Princeton, Paramus, Morristown). A Merrill-only sweep by office is the cheapest next pass.

**Long-horizon observation:** none. **Handoffs to extro:** none.
"""

UNV = """

## 2026-11-12: pirate daily pass (wirehouse advisor team pages: Merrill, Morgan Stanley, UBS, Wells Fargo, RBC, J.P. Morgan). 14 near-misses

All of these print a Seton Hall tie on a firm page but no class year, unless noted. **MS** = Morgan Stanley: the page blocks automated fetch, so the line is from the search snippet only, and Kenneth reads the page in a browser to promote. **WF** = Wells Fargo, 403 on fetch.

| Name | Firm / seat | SHU tie as printed | Missing | Source |
|---|---|---|---|---|
| **Brett E. McNamee** | Morgan Stanley, The McNamee Group (NJ) | Finance degree, Seton Hall, **1997** (snippet) | Fetched page. Title | https://advisor.morganstanley.com/brett.e.mcnamee (MS) |
| Patrick Doran | Merrill, SVP, Wealth Management Advisor, Short Hills NJ. CFP, CRPC | "Bachelor's degree from Seton Hall University" | Year | https://advisor.ml.com/sites/nj/short-hillsnj/patrickdoran |
| Clint Factor | Merrill, Wealth Management Advisor, SVP, Florham Park NJ (The Factor Group, 30 yrs) | "Seton Hall University, Bachelor's Degree" | Year | https://advisor.ml.com/clinton-factor |
| Michael Campbell | Merrill, Short Hills NJ. Career covers sovereign wealth funds, mutual funds, hedge funds and pension clients. At Merrill since 1982 | MBA International Business, Seton Hall (BA Iona) | MBA year. Current title | https://advisor.ml.com/sites/nj/short-hills-nj/michael.p.campbell |
| Frederick Woods | Merrill, SVP, Senior Financial Advisor, Kingston NY (at Merrill since 1985) | BS Business Administration, Seton Hall | Year | https://fa.ml.com/new-york/kingston/fpw |
| William "Bill" Ryan | J.P. Morgan Wealth Management, Executive Director, Wealth Advisor, Morristown NJ (The Spartan Group) | "A graduate of Seton Hall University" | Year, degree | https://wealthpartners.jpmorgan.com/morristown/the-spartan-group/william-ryan |
| Carlos M. Raimundo, CFP | UBS, Wealth Strategy Associate, The Feldman Group, NYC | "Seton Hall, M.B.A." | Year | https://advisors.ubs.com/feldmangroup/meet-the-team.htm |
| Cain Stranges | RBC Wealth Management, Cornerstone Wealth Strategies Group (Long Island) | "a degree in Finance from Seton Hall University" | Year, title | https://us.rbcwealthmanagement.com/cornerstonewsg/about-us?lang=en_US |
| Nicholas Moretti | Morgan Stanley, The Bernards Group (NJ) | Undergrad + MBA, Stillman (snippet) | Year, title | https://advisor.morganstanley.com/the-bernards-group (MS) |
| Dominick R. Scavelli | Morgan Stanley, The Scavelli Kempner Group | Dual bachelor's, Finance + ITM, Stillman (snippet) | Year, title | https://advisor.morganstanley.com/the-scavelli-kempner-group (MS) |
| Jason DaCunha | Morgan Stanley, The Willowwood Group (Florham Park) | Finance + Economics, Seton Hall (snippet) | Year, title | https://advisor.morganstanley.com/the-willowwood-group (MS) |
| Peter J. DeMarco | Morgan Stanley, The D and L Group | B.S. Finance, Seton Hall (snippet) | Year, title | https://advisor.morganstanley.com/the-d-and-l-group (MS) |
| George Manuelian | Morgan Stanley, PWM East, 235 Market (NJ). **Guest-lectures at Seton Hall's business school** (snippet), which makes him the warmest name in this batch | Finance bachelor's, Seton Hall (snippet) | Year, title | https://advisor.morganstanley.com/new-york-pwm-east-235-market (MS) |
| Peter Bruno, CFP; Tom Maltese; Mark Lebida, CFA | Wells Fargo Advisors (Bridgehaven; Orca; 1776 Financial Mgmt Group, Short Hills) | B.S. Finance (Bruno, Maltese); MBA Finance (Lebida) (snippet) | Year. Bruno and Lebida each have 2 earlier mentions in these files; check them before working | WF team pages (403) |

**Re-checked, no change:** Jeffrey Gravenhorst (UBS G2G, Paramus). The page still prints "a graduate of Seton Hall University with a degree in finance" and no year.
**Excluded, logged so nobody re-derives them:** Peter Gelwarg (MS Taxation, tax seat), Gregory Shanaphy (Seton Hall Law JD), Michael Ricca / Susanne Ricca (MBA, MS, snippet only), Mike Anderson (RBC, Albuquerque NM, out of geography), Richard Cantwell (UBS, Boston), Joseph Ramondini and Michael Barna (Merrill pages 404), Alexandra Bock / Martin Walsh / Angie Pasa / Irene Warner / Trisha Napolitano / Alexandra Vanegas (non-finance degree or support seat).
"""

EVT = """## 2026-11-12: THE BINDING CONSTRAINT, IN ONE LINE

**Still the send verb, then the spring calendar.** DF (Gaudenzi) is due **today, Thu 11-12**. No dated event is short on asks. This pass opened one new spring evening for the three new verified wealth rows, so they don't crowd Feb 4 / 11 / 18.

```
### Spring Zoom 5 (wealth seats) — 2027-02-25 (Thu), 6pm ET   [NEW 2026-11-12]
format: 30-min Zoom per alum · two Hall Street Fund analysts each · 3 sequential seats
6:00pm ET: Bauer '95, Merrill SVP (Iselin)    DP, LinkedIn, send Thu 12-03
6:45pm ET: DeMarzo MBA '10, Merrill SVP (Florham Park)    DQ, LinkedIn, send Fri 12-04
7:30pm ET: Pigott '94, Merrill (Westfield)    DR, LinkedIn, send Mon 12-07
fallback named in all three: a 15-min call
at risk: (1) the send verb; (2) Feb 25 isn't confirmed with the fund (same open item as 1-28, 2-04, 2-11, 2-18)

### Every other evening   [UNCHANGED]
```

Weekdays checked with Python datetime: Thu 12-03, Fri 12-04, Mon 12-07, Thu 12-17, Fri 12-18, Mon 12-21, Fri 2027-01-08, Thu 2027-02-25.

"""

with open(ROOT + "areas/network/alumni/pipeline.md", "a", encoding="utf-8") as f:
    f.write(PIPE)
with open(ROOT + "areas/network/alumni/unverified.md", "a", encoding="utf-8") as f:
    f.write(UNV)
p = ROOT + "areas/network/alumni/events.md"
s = open(p, encoding="utf-8").read()
anchor = "## Events\n\n"
assert s.count(anchor) >= 1
s = s.replace(anchor, anchor + EVT, 1)
open(p, "w", encoding="utf-8").write(s)
with open(ROOT + "areas/network/pirate/state.md", "a", encoding="utf-8") as f:
    f.write(f"- {stamp} | sourced 3 / drafted 3 (DP Bauer LinkedIn {n['DP']}/300 Thu 12-03; DQ DeMarzo LinkedIn {n['DQ']}/300 Fri 12-04; DR Pigott LinkedIn {n['DR']}/300 Mon 12-07; all Spring Zoom 5 Thu 2027-02-25, gated on fund calendar); door = wirehouse advisor team pages (Merrill/MS/UBS/WF/RBC/JPM), 9 searches + 26 fetches, 14 near-misses to unverified (MS blocks fetch, WF 403) | slug: pirate-alumni\n<!-- draft-count: 3 -->\n")
print("wrote", stamp)
