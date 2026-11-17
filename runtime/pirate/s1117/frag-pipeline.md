
## 2026-11-17: FOUR VERIFIED NET-NEW (ALLONE, DIMARCO, GALLAGHER, GRILLO), ALL MERRILL, ALL NY. THE NY DOOR THE 11-16 RUN LEFT OPEN IS NOW RUN. DRAFTS DU (DIMARCO) AND DV (GRILLO) OPEN A SECOND KENNETH-HOSTED RECENT-GRAD ZOOM

**Verdict on sourcing: 4 net-new verified against a 5-10 target. Under target, and not padded.** Every row is a tier-3 wealth seat at Merrill. None is S&T or buy-side PM. They're in because each clears all five gate fields from a firm page.

**The door.** Merrill NY offices, the next door the 11-16 section named. Same structured `c_education` field, same `/sites/`-only rule (robots-allowed), declared browser UA, never LinkedIn. Two fixes to the 11-16 method: (1) the crawl now also follows the JSON `"slug":"sites/<st>/..."` member links that team pages print, which the 11-16 href-only crawl never followed. That pass covered 1,152 team-member profiles across the NY and NJ seeds and found no NJ name the 11-16 run missed. (2) Office discovery by guessing slugs doesn't work: every guessed `/sites/<st>/<city>-<st>` returns 200 with a fallback page, so a probe can't tell a real office from a fake one. Running 168 guessed NY/NJ/CT slugs to depth 2 added 0 net-new. About 3,600 page fetches over five crawls, about 12 errors. Scripts: `runtime/pirate/s1117/` (`crawl3.py` is the depth crawler with slug-follow).

| Name | Firm | Title / seat | Seton Hall tie (as printed on the page) | Source (fetched 2026-11-17) | Status |
|---|---|---|---|---|---|
| **Vincent DiMarco** | Merrill Wealth Management, Melville NY (300 Broadhollow Rd) | **Financial Advisor** | **Bachelor's, Seton Hall University, 2024** (`c_education` 2020-08 to 2024-05-20) | https://advisor.ml.com/sites/ny/melville-ny/vincent.dimarco | drafted (DU) |
| **Christian Grillo** | Merrill Wealth Management, New York NY (225 Liberty St, Fl 40); The DePiero-Aidner Group (Forbes Best-in-State Wealth Management Teams 2023-2026, per the team page) | **Wealth Management Associate** (joined the team in 2018 as a Client Associate, per bio) | **Dual bachelor's, Seton Hall University, 2015; MBA in Finance, Seton Hall University, 2017** (team-page bio prose) | https://advisor.ml.com/sites/ny/world-financia/depiero-aidner | drafted (DV) |
| **Justin Allone** | Merrill Wealth Management, Melville NY (300 Broadhollow Rd) | **Financial Advisor** | **Bachelor's, Seton Hall University, 2022** (`c_education` 2018-08 to 2022-05-20) | https://advisor.ml.com/sites/ny/melville-ny/justin.allone | sourced |
| **John Gallagher** | Merrill Wealth Management, New York NY (One Bryant Park, NY 10036) | **Vice President, Senior Financial Advisor** | **Bachelor's, Seton Hall University, 1980** (`c_education` 1976-09 to 1980-05-05) | https://advisor.ml.com/sites/ny/park-ave-office/john_j_gallagher | sourced |

**Name-collision note (Gallagher).** `unverified.md` (around line 2536) carries a "John Gallagher" on a **2017** student team (PRWeb / Setonian 2017). That's a student in 2017, and this row graduated in 1980. They are **not the same record**. No merge, and nothing from the 2017 row goes into copy.

**Degree caveat for every row:** no draft names a major or a class year. Grillo's email prints on the team page (firm-published, not guessed). No other email was used.

### DRAFTS WRITTEN: DU, DV. Two cold first touches on a second Kenneth-hosted recent-grad Zoom (not a fund-calendar evening)

**Why these two, why this slot.** No dated event is short on asks. Tue 1-26 holds Spina and Ulrich, with O'Reilly and Krculic queued for any seat that opens there. Spring Feb 4 / 11 / 18 is fully asked and Feb 25 is HELD. So the new recent grads get their own evening: **Tue 2027-02-02, 6:00 and 6:45pm ET, 30 min each, two Hall Street Fund analysts.** It's the 10-06 rolling-Zoom format, with no room and no fund sign-off, so the "no fifth unconfirmed Thursday" rule doesn't bite. **One gate:** Kenneth confirms two analysts for Feb 2 by **Fri 12-11**. Unconfirmed → hold DU/DV and re-date once. DiMarco is the most recent Seton Hall grad in the file. Grillo did both degrees at Seton Hall, then joined a Merrill team as a client associate, a route the analysts can take straight from the fund. Cold temperature, cheapest format.
**Warm sends still go first:** CV (Advancement), DE (Glory), DF (Gaudenzi). Queue position: after DT (Fri 12-11).

### DRAFT DU: Vincent DiMarco · Merrill, Financial Advisor (Melville NY) · COLD FIRST TOUCH · LinkedIn connection note (295/300) · send **Mon 2026-12-14**

- **Ask:** Recent-grad Zoom 2, **Tue 2027-02-02, 6:00pm ET, 30 min, two Hall Street Fund analysts.** **Fallback:** a 15-min call. **Out:** "a no is fine."
- **Why him:** the most recent Seton Hall grad in the file in a client-facing markets seat. The analysts are one step behind him.
- **Guardrails:** no class year, no major, no "fellow Pirate," no Auctus, no Alt. Ego. If the LinkedIn profile can't be found, the same text goes in the "Get in touch" form on his Merrill page.
- **Follow-up trigger:** accepted, no reply by **Mon 12-28** → one nudge (not yet written). Quiet by **Fri 2027-01-22** → `quiet`, next touch fall 2027.

> Vincent: I'm a PM at Hall Street Fund, Seton Hall's student-run fund. Would you do 30 min on Zoom with two of our analysts, Tue Feb 2 at 6pm ET? You went from Seton Hall to a Merrill advisor seat in Melville, the step our analysts want next. A 15-min call works too; a no is fine. Kenneth Lionel

### DRAFT DV: Christian Grillo · Merrill, Wealth Management Associate, The DePiero-Aidner Group (225 Liberty St, NY) · COLD FIRST TOUCH · email to christian.grillo@ml.com (printed on the team page) · send **Tue 2026-12-15**

- **Ask:** Recent-grad Zoom 2, **Tue 2027-02-02, 6:45pm ET, 30 min, two analysts.** **Fallback:** a 15-min call that week. **Out:** one line back.
- **Why him:** both degrees from Seton Hall, then into a client seat on a named Merrill team. The analysts can walk that route from the fund, and no row in the file has walked it as cleanly.
- **Guardrails:** no class year, no major named, no team AUM or client claims, no Forbes-ranking flattery in copy, no Auctus, no Alt. Ego.
- **Follow-up trigger:** no reply by **Tue 12-29** → one in-thread follow-up (not yet written). Quiet by **Fri 2027-01-22** → `quiet`, next touch fall 2027.

> **Subject:** Hall Street Fund: 30 min on Zoom, Tue Feb 2?
>
> Christian,
>
> I'm a portfolio manager at Hall Street Fund, the student-managed investment fund at Seton Hall's Stillman School. I'm asking for 30 minutes on Zoom with two of our analysts on Tuesday, February 2 at 6:45pm ET.
>
> Why you: you did both your undergrad and your MBA at Seton Hall, then joined a Merrill team downtown as a client associate. That route starts right where our analysts sit, and we'd like to hear what the first years inside a team-based practice actually look like.
>
> Nothing to prepare. The analysts bring the questions, and we stop at 30 minutes.
>
> If that's too much, a 15-minute call any day that week works. If it's a no, one line back is plenty.
>
> Kenneth Lionel
> Portfolio Manager, Hall Street Fund
> Seton Hall University, Stillman School of Business

**Undrafted on purpose:** Allone is the next name for Feb 2 if DU or DV declines. Gallagher (VP, Senior FA, One Bryant Park) is the next senior Manhattan wealth name once a `sent` exists. With 0 sends, a third cold first touch only deepens the backlog.

**Next door from this vein:** a real Merrill office list. The guessed-slug probe is dead (fallback 200s). The office slugs that actually exist are the ones printed in pages already fetched (`world-financia`, `ny-intl-ii`, `rockflr-ctrny`, `park-ave-off`, `sd-financial`). Harvest every `/sites/ny|nj|ct/<office>` slug printed in the stored hits and team pages, then crawl only those. CT produced 0 from guessed slugs, which says nothing about real CT offices.

**Long-horizon observation:** none. **Handoffs to extro:** none.
