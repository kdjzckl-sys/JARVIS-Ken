# MEASURE: the daily numbers and the GO / KILL read

**Window:** day 1 = Wed 2026-10-14, day 14 = Tue 2026-10-27. **Kill check: 2026-10-28** (`decisions/2026-10-13-warrant-muster-distribution-first.md`).
**Gates:** berkshire's two FINAL briefs, not the decision's default. The decision says its default (fewer than 25 target-role signups = KILL) applies only "If the briefs set no threshold". Both briefs set one:
- `JARVIS/wiki/raw/agents/berkshire/2026-10-13-muster-demand-backtest.md`
- `JARVIS/wiki/raw/agents/berkshire/2026-10-13-warrant-demand-backtest.md`

Every rule below is quoted from those files, section "The 14-day distribution test gate (FINAL, written 17:00 ET, unchanged)". `log/score.py` implements them; `log/score.py --selftest` proves each outcome fires. If a brief is revised, change the quotes here and `GATES` in `score.py` together.

## 1. The daily log (3 minutes, inside the 20-minute session)

| What | File | Columns | Where the number comes from |
|---|---|---|---|
| Impressions, link clicks, engagements, saves per post per platform | `log/posts.csv` | date, day, venture, platform (`x`/`li`/`ig`), post_ref (`d01` or `pin`, `reel-R4`), impressions, link_clicks, engagements, saves, li_eu_or_target_pct, notes | X post analytics; LinkedIn post analytics; Instagram Insights. Log the previous day's posts: numbers settle after about a day. |
| Followers | `log/followers.csv` | date, x, li, ig | Profile counts, once a day |
| Form views and submissions | `log/forms.csv` | date, venture, form_views, submissions | Tally form summary. Leave `form_views` blank if the free plan shows none; the scorer then uses link clicks as the proxy and says so. |
| Every signup, classified | `log/signups.csv` | row_id, date, venture, src, p, role, role_other_is_icp, company_size, qualifier, company_checkable, maker_sells_in_eu, personal_contact, asked_by_kenneth, competitor, duplicate, test, notes | Tally Submissions tab; codes in section 4 |
| Every inbound DM, comment or email that asks for something | `log/asks.csv` | date, venture, platform, kind, qs_eligible, asked_for, notes | Your inboxes. Likes and "congrats" are not asks. |
| WARRANT LinkedIn audience | `li_eu_or_target_pct` in `posts.csv` | percent of viewers in EU locations or a target industry | LinkedIn post analytics > viewer demographics, WARRANT LinkedIn posts only |

**Privacy:** no names, emails or company names go in these files. They live in Tally under kenneth.lionel73@gmail.com. This folder is committed to git by the auto-commit hook, so the CSVs carry only codes and y/n checks. Use Tally's submission id as `row_id`.

**Signups by tagged source** and **target-role signups**, the two numbers the launch brief asked for, are both computed by `score.py` (`qs_by_src`, `qs`).

## 2. The rules, quoted

### Shared frame (both briefs, identical)

> - **Qualified signup (QS):** role and company are on the ICP list below; the company is checkable on a public page; Kenneth did not personally ask them to sign up; they are not a pre-test personal contact (classmates, family, Auctus clients, recruiting contacts he has messaged); they do not work for a competitor. Kenneth checks by looking only. He never contacts a signup to qualify them.

(The WARRANT brief adds: "and never asks for or accepts an SBOM or vulnerability data (10-04 hard stop).")

> - **Qualified inbound ask (QIA):** an unsolicited message from a QS-eligible person asking for access, history, coverage of a ticker, pricing or a call. Likes, "congrats" and "cool" do not count.

(WARRANT: "asking for access, a design-partner slot, pricing or a call.")

> - **Validity floor (the test is READABLE only if both hold):** at least **8,000** MUSTER impressions and at least **100** form views. Below either, the result is **NO-READ**: the test measured distribution, not demand. NO-READ means no build. A second window needs a `/decide` entry that names what changes in the channel. It is not an automatic extension.

WARRANT's floor has a third leg:

> 3. on at least 3 WARRANT LinkedIn posts, at least **10%** of viewers in EU locations or in a target industry (computer hardware, software development, industrial machinery, electrical or electronic manufacturing, IT security), per LinkedIn's post demographics.

> - **Why not the decision's default (KILL below 25 target-role signups).** At 10,000 impressions, 25 QS is 2.5 per 1,000, about 15x the benchmark-implied rate. As a KILL line it would kill a venture with real demand most of the time, because the founder account's reach, not demand, would bind. I keep 25 as the **strong-GO** marker instead.

### MUSTER

> - **QS-eligible roles:** buy-side analyst, PM or research at a hedge fund, long-only, family office or multi-manager; sell-side equity research or S&T covering A&D, industrials or government services; defense-tech VC, PE or growth investor; corporate development or strategy at a defense contractor; alt-data or data-sourcing role at a fund.
> - **Payer roles (subset):** buy-side, sell-side research and alt-data sourcing. These are the seats with a data budget.
> - **Not QS (logged separately):** students (finance clubs included), retail investors (logged as RETAIL), journalists, and staff at HighGround, ForcedAlpha, Govini or Quiver.

| Outcome | Rule (READABLE test only), verbatim |
|---|---|
| **GO** (all must hold) | ≥ **10 QS**; ≥ **0.75 QS per 1,000** MUSTER impressions; ≥ **3 QS from payer roles**; ≥ **3 QS** answering terminal / paid feed / own scraper; ≥ **2 QIA** |
| **Strong GO** | ≥ 25 QS with ≥ 8 from payer roles |
| **KILL** (any one) | QS rate **< 0.20 per 1,000** impressions; OR **≤ 2 QS** in total; OR **0 payer-role QS** |
| **HOLD** | Anything between GO and KILL. No build. A second window only by `/decide` |
| **NO-READ** | < 8,000 impressions or < 100 form views. No build |

> - **Retail lane:** RETAIL signups never count toward GO. If RETAIL reaches **≥150** and ≥10% of them ask for alerts or history, that is evidence for a different, prosumer business priced like a retail data app. Flag it to `/greenlight` as a variant. Do not build MUSTER-pro on it.
> - **What a GO does and does not do:** GO sends MUSTER to `/greenlight` with this evidence. It does not override `TEST-PLAN.md`: the pre-registered signal test (consensus-revision IC) and the 2026-12-15 five-buyer-conversation kill still stand.

### WARRANT

> - **QS-eligible (maker side):** product security or PSIRT lead; AppSec or vulnerability-management lead; CTO, VP or head of engineering; product compliance or regulatory lead. The company must make hardware or software products sold in the EU (a manufacturer, not a SaaS-only or services firm) and have 10+ staff. **Core segment:** 50-1,000 staff, where 22-cra-sizing-exit.md puts the ACV.
> - **INFLUENCER (logged, never QS):** CRA counsel, consultants, notified bodies, auditors, security vendors. Staff of CVD Portal, Finite State, ArmorCode, Drata or any other CRA tool are excluded entirely.

| Outcome | Rule (READABLE test only), verbatim |
|---|---|
| **GO** (all must hold) | ≥ **10 maker-side QS**; ≥ **0.75 QS per 1,000** WARRANT impressions; ≥ **3 QS in the 50-1,000-staff core segment**; ≥ **2 QS answering "yes"**; ≥ **2 QIA** |
| **Strong GO** | ≥ 25 maker-side QS with ≥ 8 in the core segment |
| **KILL** (any one) | QS rate **< 0.20 per 1,000** impressions; OR **≤ 2 maker-side QS** in total |
| **HOLD** | Anything between GO and KILL. No build. A second window only by `/decide` |
| **NO-READ** | Fails the validity floor (reach, form views or EU/target-industry share). No build |

> - **What a GO does and does not do (binding):** GO sends WARRANT to `/greenlight` with this evidence and gives Kenneth a co-founder recruiting pitch.
>   - It does **not** count toward the ratified 2026-12-15 kill condition (a signed full-time co-founder plus 2 of 5 priced LOIs).
>   - It lifts **no** hard stop. Before co-founder, entity and E&O all exist: no review, no SLA or on-call promise, no customer SBOM or vulnerability data (`decisions/2026-10-04-warrant-kill-condition.md`; the 10-13 decision keeps all of these).
>   - The 2026-11-15 co-founder tripwire is unchanged.

## 3. One shared caveat the scorer can't fix

Both ventures run on one founder account, and every post names one venture. Impressions are counted per venture (the sum over that venture's posts), exactly as the briefs define "venture impressions". The pinned thread and profile-link clicks name both: log the pinned thread's impressions under `post_ref = pin` with `venture = BOTH`. The scorer ignores BOTH rows for the rate, which slightly favors both ventures' signups-per-1k; signups through `p=pin` and `p=bio` still count. Say so on the 10-28 scorecard.

## 4. Codes for `log/signups.csv`

| Column | MUSTER codes | WARRANT codes |
|---|---|---|
| `role` (the form's Role choice) | `BUY`, `SELL`, `ALT` (payer roles); `VC`, `CORPDEV` (QS); `STUDENT`, `RETAIL`, `JOURNO` (not QS); `OTHER` | `PSIRT`, `APPSEC`, `CTO`, `COMPLIANCE` (QS); `ADVISOR`, `VENDOR` (INFLUENCER); `STUDENT`; `OTHER` |
| `role_other_is_icp` | `y` only if an `OTHER` free-text role is on the QS list | same |
| `company_size` | blank | `1-9`, `10-49`, `50-249`, `250-1000`, `1000+` |
| `qualifier` | `NONE`, `HAND`, `TERMINAL`, `FEED`, `SCRAPER` (the last three are the payer signal) | `YES2` (more than once), `YES1` (once), `NOTYET`, `NOTSURE` |
| `company_checkable` | `y` if the firm has a public page you could find | same |
| `maker_sells_in_eu` | blank | `y` if the firm makes hardware or software products sold in the EU (not SaaS-only, not services) |
| `personal_contact`, `asked_by_kenneth`, `competitor`, `duplicate`, `test` | `y`/`n`, by looking only | same; `competitor` includes staff of any CRA tool vendor |

## 5. Running the read

- Any day: `py -I C:/Users/lionelke/Downloads/JARVIS/os/forge/distribution/founder-launch/log/score.py` writes `log/scorecard.md`.
- **2026-10-28:** run it once on the full window, paste the two outcome lines into the 10-28 daily note, and hand the scorecard to ANVIL. ANVIL records the outcome in `os/forge/ventures/registry.json` with the date and this file as the source. GO goes to `/greenlight`. KILL stops that venture's distribution. HOLD and NO-READ build nothing; a second window takes a `/decide` entry.
- Career value of the posts (MUSTER is proof-of-work for S&T recruiting) is real and is **never** counted toward GO, per the MUSTER brief.
