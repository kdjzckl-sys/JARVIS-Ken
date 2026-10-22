# SHU fixed income batch 2, 2026-10-22 (status: for Kenneth's review)

**Nothing sends.** Emails go from the SHU mailbox only (kenneth.lionel@student.shu.edu), and Kenneth sends each one by hand.
LinkedIn notes are copy-pasted by Kenneth. No draft is queued, scheduled or wired to any auto-send path. Contact files hold
the text under `## Proposed draft (for Kenneth's review: NOT queued)` and carry no `headline:`. `first_touch` is empty on
every file.

Origin: OUTCRY dispatch 2026-10-22, batch 2 of campaign `small-firm-2027-fi`. Targets are the decision-makers hunter named in
`os/career/small-firm-2027/fi-desks.md` (top-15 table plus Sound Point's head trader, rank 28). Every firm is in
`firms-ranked.json`, so `md_small_firm` applies and the call ask is allowed. Same rules as batch 1: one sourced detail about
them, one line on Kenneth, a call ask naming Monday, Wednesday or Friday plus a works-around-you line and an easy out. There are
no hobby hooks and no numbers about Kenneth.

## Result: 14 sendable (1 email, 13 LinkedIn), 1 email held for an address, 1 staged blocked, 2 AmeriVet files re-verified and held

Channel is the constraint again. Only one decision-maker in this batch has a first-party personal email (Philip Day, Sound
Point). The other 13 publish nothing but firm inboxes (careers@, info@, resumes@, hr@, intro@), which are recorded in the
contact files and not drafted to. No address was pattern-guessed. Kenneth's best door, Timothy Barbera, has no printed address
anywhere, and the SHU directory is the fix (see HELD).

| # | File | Seat | Firm (size, tier) | Channel | Verified? | Send | Score (MASS single / batch; SIGNAL) |
|---|---|---|---|---|---|---|---|
| 1 | `timothy-barbera.md` | MD, Head of FI Sales & Trading; SHU BS+MBA, SHU adjunct | Rice Financial (FINRA Small, A) | email, SHU (alumni opener) | **NO address, HELD** (LinkedIn fallback in file) | 10-26 once resolved | 5.0 / 12.3; 63.8 |
| 2 | `kevin-beneventine.md` (existing, now the door) | Assistant PM, taxable; SHU econ | Belle Haven (45, A) | LinkedIn, 259 ch (alumni opener) | yes, URL on file since 09-10 | 10-26 | 6.0 / 9.6; 53.8 |
| 3 | `philip-day.md` | Head Trader, Performing Credit & CLO | Sound Point (200, B) | email `pday@soundpointcap.com` | yes, mailto on his own bio page (inside an HTML comment, see file) | 10-28 | 0.0 / 8.5; 63.8 |
| 4 | `kevin-ng.md` | Head of US Structured Credit | Tilden Park (37, A) | LinkedIn, 271 ch | search match, confirm on profile | 10-29 | 3.3 / 9.9; 63.8 |
| 5 | `clayton-degiacinto.md` | Managing Partner, Co-CIO | Axonic (74, A) | LinkedIn, 273 ch | search match, confirm on profile | 10-29 | 3.3 / 9.6; 53.8 |
| 6 | `frank-sinatra-jr.md` | MD, Head of Taxable FI | Cabrera (FINRA Small, A) | LinkedIn, 283 ch | search match; a Sinatra Sr. is also at Cabrera | 10-30 | 5.0 / 7.1; 53.8 |
| 7 | `philip-weingord.md` | Founder, Managing Principal, CEO | Seer (23, A) | LinkedIn, 279 ch | search match, confirm on profile | 10-30 | 4.0 / 5.6; 53.8 |
| 8 | `jack-carlisle.md` | Director of Trading | Hildene (33, A; Stamford CT = ASK) | LinkedIn, 286 ch | **yes, linked from the firm's own team page** | 11-02 | 5.0 / 12.9; 53.8 |
| 9 | `lester-brafman.md` | CEO | Cohen & Company (126, A) | LinkedIn, 290 ch | search match, confirm on profile | 11-02 | 0.0 / 1.5; 53.8 |
| 10 | `david-sherr.md` | CEO, CIO, Managing Partner | One William Street (124, A) | LinkedIn, 291 ch | search match; many namesakes | 11-03 | 5.0 / 11.9; 63.8 |
| 11 | `tracy-maitland.md` | President and CIO | Advent (58, A) | LinkedIn, 274 ch | search match; not Advent International | 11-03 | 6.7 / 8.3; 63.8 |
| 12 | `eric-levine.md` | Head of Trading | OpenYield (FINRA Small, A) | LinkedIn, 286 ch | search match; firm-level hook (no bio exists) | 11-04 | 3.3 / 9.6; 63.8 |
| 13 | `greg-lippmann.md` | CIO, Managing Founding Partner | LibreMax (74, A) | LinkedIn, 293 ch | search match | 11-04 | 3.3 / 6.9; 63.8 |
| 14 | `boaz-weinstein.md` | Founder & CIO | Saba (67, A) | LinkedIn, 285 ch | search match | 11-05 | 5.0 / 13.1; 63.8 |
| 15 | `john-tolar.md` | Head of FI & Institutional Sales | InspereX (180, A; he appears to sit in FL) | LinkedIn, 279 ch | search match | 11-05 | 5.0 / 11.2; 53.8 |

Scoring: each draft through `py -3 os/career/outreach/cli.py score --stdin --level md_small_firm` (Beneventine at `alumni`,
his tier), then all 15 as one batch through `score.score_batch` so boilerplate is counted across the cohort. MASS (binding) ran
0.0-6.7 single and 1.5-13.1 in the batch, against a cap of 40. No FATAL anywhere. Every remaining REWRITE verdict comes only from
ANCHOR, the known stdin artifact (OUTCRY MEMORY 61). What the gate caught on the way: both emails were over the 100-word hard cap
with the signature counted (cut), five asks had no "you/would" in the question and scored as "no ask" (reworded), Lippmann's
"at your convenience" hit the ask-unbounded cliche (cut), and the first batch pass put the shared identity line at 26-43%
boilerplate (now each note words Kenneth's line differently, batch boilerplate 4-25%). Every draft carries an exit-ramp phrase
the scorer recognizes. Emails also pass `send_day.lint` (call ask, Monday/Wednesday/Friday, no hard dates).

Union check against batch 1 (`2026-10-22-shu-fi/`): no firm appears in both batches, so no door conflict. The only sentence
shared with batch 1 is Day's identity line ("I'm a sophomore at Seton Hall studying Mathematical Finance."), the one line the
rules allow to repeat. No draft in this batch uses the Fed-model fact Davis's email uses; this batch states no fact about Kenneth
beyond school, year and major.

## Door decisions (reversible)

- **Belle Haven: Kevin Beneventine is the door.** Three people were in play: Andres Falcon Gimenez (the open door since 09-02,
  never sent, and his note names Thu 10/29 / Wed 11/4, which break the MWF rule), Beneventine (Seton Hall econ, blocked behind
  Andres), and Matt Thomas (Co-CIO, sourced today). Beneventine wins because the SHU alumni opener is Kenneth's best record
  (29 of 94 replied), he works on Thomas's taxable book and can refer up, and he is the middle of the three on seniority.
  `andres-falcon-gimenez.md` and the new `matt-thomas.md` carry `blocked_by: kevin-beneventine.md`. Reverse by swapping the
  blocked_by lines. Kenneth's call if he would rather go straight to Thomas (no channel found for him today).
- **Axonic:** DeGiacinto only. The other co-CIO (Matthew Weinstein) is not entered and is no relation to Saba's Weinstein.
- **Cabrera, Seer, Tilden, OpenYield, LibreMax, Advent, OWS, Hildene, Cohen, InspereX, Sound Point, Saba:** one person each, the
  one hunter named.

## HELD, and why

| File | Why held | What releases it |
|---|---|---|
| `timothy-barbera.md` | No address printed anywhere first-party. Checked: Rice leadership, careers and contact pages; Rice's Oct 2026 and 2021 deal flyers (phone only); shu.edu finance faculty page and the adjunct list (he is not on it); M365 `search_people` (FORBIDDEN: the connector lacks People.Read); SHU mailbox search (0 hits). | Kenneth types "Barbera" in the To: line in SHU Outlook. The Global Address List is SHU's own directory, so whatever it resolves counts as first-party. Then set `to:` and `email_status: verified`. Better still: find his course and go to office hours. LinkedIn fallback (profile looks dormant) only if both fail. |
| `anselmo-reyes.md` | Re-verify FAILED. His AmeriVet bio and the whole team page now 301 to the homepage, which carries Mischler's 2026-09-24 asset-purchase release. Only the exiting co-CEOs are named as joining Mischler, and Reyes is on neither site. | His LinkedIn or a Mischler page showing his current seat. `next_touch` cleared; `email_dead` set as a HOLD (not a bounce), so send_day now drops the three queued copies of his 10-13 note, which also names Tue/Thu dates and an expired FOMC call. |
| `jason-wong.md` | Same AmeriVet redirect; not on Mischler's site. Was already blocked with no verified channel. | Same. `headline:` retired so st_line can't sweep the 09-28 text. |
| `matt-thomas.md` | One door per house: blocked_by kevin-beneventine.md. No channel searched. | The Beneventine thread resolves. |

## Weaker hooks, flagged

- **Eric Levine (OpenYield)** and **Jack Carlisle (Hildene):** neither firm prints a personal bio, so each hook is a first-party
  firm fact tied to their seat (OpenYield's firm quotes and algorithmic venue; Hildene's "One P&L"). True, but less personal.
- **Lippmann and Weinstein** are famous names with the most crowded inboxes in the batch. Neither note mentions the fame.
  Expect the lowest reply odds here.
- **Tolar** appears to sit in Florida (LinkedIn snippet: Fort Lauderdale; InspereX's open sales roles are in Delray Beach). A
  call is fine; a seat under him may not be NY.

## Send dates (proposals only)

Per-date `next_touch:` sweep across all 573 contact files, run 2026-10-22 before dating
(`grep -hoE "^next_touch: *\"?2026-1[01]-[0-9]{2}" contacts/*.md | sort | uniq -c`): 10-23 15, 10-26 18, **10-27 67**, 10-28 14,
10-29 13, 10-30 11, 11-02 10, 11-03 8, 11-04 7, 11-05 6. Every day already holds unsent drafts. Two sends a day go after
batch 1's last date, and 10-27 stays clear. Barbera and Beneventine take 10-26, the slot Andres held. The asks name days, not
dates, so a slipped send never needs re-dating.

## Before sending

- Confirm every search-matched LinkedIn URL on the profile (firm and name) before pasting. Carlisle's URL came from Hildene's own
  page; Beneventine's was verified 09-10.
- Delete two stale personal-Gmail drafts to pattern addresses: Beneventine (`gmail_draft_at 2026-10-08`, beneventinek@) and
  Falcon Gimenez (`gmail_draft_at 2026-09-28`, gimeneza@). S&T mail goes through SHU only.
- Day's address sits in a commented-out block on his bio page. If it is gone on send day, don't send and don't guess.
- After each send, tell OUTCRY so it can log it with `mark_sent --mailbox outlook` (email) or by hand (LinkedIn).

## Contact files

New (15): `timothy-barbera`, `philip-day`, `kevin-ng`, `clayton-degiacinto`, `frank-sinatra-jr`, `philip-weingord`,
`jack-carlisle`, `lester-brafman`, `david-sherr`, `tracy-maitland`, `eric-levine`, `greg-lippmann`, `boaz-weinstein`,
`john-tolar` (14 drafted) and `matt-thomas` (staged, blocked, no draft). All are `crm: st`, `campaign: small-firm-2027-fi`, `entry: sourced`.
Updated (4): `kevin-beneventine` (now the door), `andres-falcon-gimenez` (blocked), `anselmo-reyes` (held), `jason-wong`
(re-verified, still blocked). `crm-overrides.json` was checked first and has no entry for any of them. Contacts: 573 before,
588 after (`ls contacts | grep -v -i readme | wc -l`, at write time). Dedupe: grep for every target surname and firm across
`contacts/` and `alumni/` found no existing file. Near-hits were all unrelated: "Sherry Burik" in `laurence-saul.md`,
`gabe-levine.md`, "Sabah Shaikh" in `mark-heron.md`, and alumni pipeline mentions of Advent International, Saba Software and
Sound Point as a blocked sitemap.

`py -3 bin/career/send_day.py --gate` after this batch: `GREEN: 45 ready first touches (floor 40), 9 follow-ups drafted`.
Philip Day is in the ready set. Barbera is skipped as not verified, as intended, and Reyes is dropped as a held address.
