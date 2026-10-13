---
name: Riley Sikorski
network: s-and-t
tier: analyst
geo: hoboken
geo_basis: "LinkedIn public location 'Hoboken, New Jersey', read from search listings for linkedin.com/in/riley-sikorski in two independent sessions on 2026-10-13. Profile NOT fetched. Search-listing provenance, so Kenneth confirms it on the profile before sending."
geo_checked: 2026-10-13
entry: sourced
role: Delta One Trader @ HSBC (Global Markets)
firm: HSBC Securities (USA) Inc.
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-10-13
first_touch: ""
planned_first_touch: 2026-10-30
last_touch: ""
next_touch: 2026-10-30
priority: high
pirate_overlap: false
email: ""
email_source: ""
email_verified: ""
email_pattern: ""
email_pattern_basis: ""
linkedin: https://www.linkedin.com/in/riley-sikorski/
phone: ""
inbox: ""
channel: linkedin
channel_source: https://www.linkedin.com/in/riley-sikorski/
channel_verified: verified
channel_checked: 2026-10-13
blocked_by: ""
run: hoboken-2026-10-13
source_urls:
  - https://api.brokercheck.finra.org/search/individual/7887374
  - https://www.linkedin.com/in/riley-sikorski/
---

# Riley Sikorski

> **Hoboken pass, 2026-10-13. Rank 1 of 4 drafted.** Analyst tier, the tier the lane is short of. Sourced cold from public surfaces; nothing sent.

## Gate fields — all five PASS

| Field | Value |
|---|---|
| Full name | Riley Sikorski (FINRA BrokerCheck CRD 7887374) |
| Current firm | HSBC Securities (USA) Inc. BrokerCheck: current registration since **8/30/2024**, New York NY branch (retrieved 2026-10-13). |
| Current seat | **"Delta One Trader at HSBC"**: the title line of his own public LinkedIn listing, read from search results with no login. BrokerCheck independently confirms a trading seat: he holds the **Securities Trader Exam (Series 57)** plus Series 7, SIE and state law. The listing describes a Delta One Trading Analyst role from August 2025, after HSBC's graduate analyst programme. |
| Why-them | He made the jump Kenneth is trying to make, a quant-leaning undergrad degree into a markets desk at a bulge-bracket bank, about two years ago. He lists Hoboken as his location. A junior on a Delta One desk sits close to campus recruiting, and a coffee costs him nothing. |
| Source URL | https://api.brokercheck.finra.org/search/individual/7887374 (retrieved 2026-10-13) |
| `tier:` | `analyst`. First registered 2024-08-30, about two years in. Derived from the registration date and the listing title, nothing inferred upward. |

**Provenance, stated plainly.** The title, the Stevens education and the Hoboken location all come from LinkedIn search listings. Search results return a summarizer's reading of the listing, not raw page text. The firm and the trader registration come from FINRA and are first-party. The degree **major** ("Quantitative Finance, 2020–2024") came from one session's summary only and is **UNVERIFIED**. It is not used anywhere in the draft.

## Why them

Stevens to HSBC Delta One in roughly two years: a summer analyst seat (2023), the graduate analyst rotation from July 2024 (FX eSales, Delta 1, electronic equity trading, per the listing), then a Delta One Trading Analyst seat from August 2025. BrokerCheck shows the Series 57 trader exam passed. That is a short, legible path from a technical undergrad programme onto a desk, and he is the most recent person in the CRM to walk it.

## Why this person matters

**The trade.** Kenneth asks one academic-path question a two-year analyst can answer from memory, and offers to buy the coffee in the town they both live in. No resume, no referral, no call scheduling. What Kenneth gives back is a sharp, specific question about how a curriculum maps onto a desk, which few students ask.

**Advocacy value.** An analyst on HSBC's markets floor is the seat that forwards a name to campus recruiting. HSBC is not a Seton Hall target, so an inside voice is the only way the name circulates.

## HSBC house — sequencing

HSBC already has five files: `matthew-mcneilly.md` (MD, DCM, 1st-degree connection, blocked on a Kenneth question), `lauren-steiner.md`, `james-cochran.md`, `bertha-gallardo.md` and `jennifer-jordan.md`. All five are blocked, none sits on the markets side, and none has been sent. **This is the only live HSBC door.** If McNeilly is unblocked before 2026-10-30, send one of the two and hold the other four weeks behind it. Recommended order: Sikorski first. The README ranks the analyst tier highest-yield, and the desks don't overlap.

## Draft — LinkedIn connection note (first touch, send 2026-10-30)

**Channel:** LinkedIn connection note to the profile URL above. No email was retrieved and none may be constructed.

**Evidence:**

- firm — Registered with HSBC Securities (USA) Inc. since 8/30/2024 and holds the Securities Trader Exam (Series 57) — https://api.brokercheck.finra.org/search/individual/7887374 (retrieved 2026-10-13)
- role — Public LinkedIn search listing title (profile not fetched) reads "Riley Sikorski - Delta One Trader at HSBC" — https://www.linkedin.com/in/riley-sikorski/ (retrieved 2026-10-13)
- tie — The same listing shows "Education: Stevens Institute of Technology" and location Hoboken, New Jersey, where Kenneth lives — https://www.linkedin.com/in/riley-sikorski/ (retrieved 2026-10-13)

> Riley - Kenneth, Seton Hall '29, Math Finance. You went from Stevens to HSBC's Delta One desk, which is the exact path I'm trying to understand, and I live in Hoboken too. Any chance I could buy you a coffee in town one morning next week? I'd ask which Stevens course the desk actually uses.

- **Length:** 291 characters, 55 words, by `len()` on the literal string above (2026-10-13). Under the 300 cap with 9 to spare, so re-count after any edit.
- **Slop:** `bin/slop/score.py` SLOP 0.0, clean. The first two wordings scored 97.7, heavy, on uniform sentence length and were restructured.
- **Outreach gate** (`os/career/outreach/cli.py score --level analyst`, file mode, 2026-10-13): MASS 6 / SIGNAL 84, boilerplate 0% across the batch of 4, **SEND**.
- **Follow-up gate** (`--level followup`): MASS 0 / SIGNAL 74, SEND. Slop 0.0.
- **"Next week"** is relative to the send date, so the note doesn't go stale if the send slips.

**Pre-send checks (each names the clause to cut if it fails):**

1. Profile still reads HSBC and Delta One. If not, **hold**. Never send on a stale seat.
2. Profile location reads Hoboken. If not, cut **"too"** and change "in town" to "near your office", then re-count.
3. Profile shows Stevens. If not, cut the Stevens clause and the last sentence and re-count.
4. Kenneth still lives in Hoboken (`memory.md`; small-firm BRIEF 2026-10-08). If not, change "I live in Hoboken too" to "I'm one NJ Transit ride away at Seton Hall".

## Follow-up trigger

Relative to the real send (`les-00020`):

- **Accepted, no reply 7 days after acceptance:** send this once, in-thread, then stop.
- **Invite still pending 21 days after sending:** withdraw it. No second note.

> Riley, thanks for connecting. Narrower version in case mornings are tight: which part of the Stevens curriculum shows up on the Delta One desk more than you expected? One line is plenty.

## Touchpoints

- 2026-10-13 — Sourced by extro, Hoboken pass (Kenneth's 2026-10-13 direction to target Hoboken for S&T). BrokerCheck retrieved first-party; title, school and location from public LinkedIn search listings, profile not fetched. Draft written, send 2026-10-30. Nothing sent.

## Notes

- Do not assert his degree major or the summer-analyst year in any message until the profile confirms them.
- Hobby hooks are not used (0/27 in this lane). The hook is the academic path.
