# SHU fixed income batch, 2026-10-22 (status: for Kenneth's review)

**Nothing sends.** Emails go from the SHU mailbox only (kenneth.lionel@student.shu.edu), and Kenneth sends each one by hand.
LinkedIn notes are copy-pasted by Kenneth. No draft is queued, scheduled or wired to any auto-send path. Contact files hold
the text under `## Proposed draft (for Kenneth's review: NOT queued)` and carry no `headline:`. `first_touch` is empty on
every file.

Origin: OUTCRY dispatch on Kenneth's words, 2026-10-22: "continue the outreach emails for S&T, the small firms too ...
bond, rates, derivatives, fixed income desks for summer 2027, get 3 calls every Monday Wednesday Friday." Campaign
`small-firm-2027-fi`. The style follows Kenneth's 10-20 rule: one true detail from the person's own page or paper, one line
on Kenneth, and a call ask that names Monday, Wednesday or Friday and says he'll work around them. There are no hobby
hooks and no numbers about Kenneth.

## Result: 7 sendable (3 email, 4 LinkedIn), 2 drafted but missing a channel, 4 firms held

The target was 15-20. It was missed because of channels, not drafting. The hedge funds on the list (Element, Pharo,
Brigade, Kirkoswald, Kepos, Ellington) publish no staff email anywhere. Two broker-dealers (SWS, Paragon) publish neither
an email nor a findable profile. Pattern guesses were not used: two bounced today. `email_patterns.py` was not run, so no
pattern is held.

| # | File | Seat | Firm (size) | Channel | Verified? | Send | Score (MASS single / batch; SIGNAL) |
|---|---|---|---|---|---|---|---|
| 1 | `nikolay-stoytchev.md` | MD, Head of MBS Derivatives and Rates | Ellington (164, A) | LinkedIn, 277 ch | URL from a search match, confirm on profile | 10-23 | 4 / 9.0; 48.8 |
| 2 | `mark-carhart.md` | CIO (founder) | Kepos Capital (40, A) | LinkedIn, 261 ch | URL from a search match, confirm on profile | 10-23 | 3 / 9.3; 58.8 |
| 3 | `alan-greco.md` | Head of Municipal Institutional S&T | Samuel A. Ramirez (200, B) | email `alan.greco@ramirezco.com` | yes, mailto on ramirezco.com/FixedIncome | 10-26 | 0 / 5.5; 58.8 |
| 4 | `dan-davis.md` | MD, Head of Fixed Income | CastleOak (~75, A) | email `ddavis@castleoaklp.com` | yes, JSON-LD on his own bio page | 10-26 | 0 / 7.9; 58.8 |
| 5 | `rob-fine.md` (existing door, rewritten) | CEO and principal owner | Brean Capital (225+, B) | email `RFine@breancapital.com` | yes, newsroom contact block, re-read today | 10-27 | 0 / 2.6; 58.8 |
| 6 | `kevin-di-russa.md` | Head of taxable FI sales, trading and syndicate | Loop Capital (250, B) | LinkedIn, 281 ch | URL from a search match, confirm on profile | 10-28 | 5 / 7.9; 48.8 |
| 7 | `michael-distenfeld.md` (existing door, rewritten) | SVP, RMBS Sales & Trading | Odeon (100+, A) | LinkedIn, 253 ch | yes, URL already on file | 10-28 | 2 / 16.2; 58.8 |
| 8 | `jason-stipanov.md` | Deputy CIO and CRO | Element Capital (64, A) | LinkedIn, 267 ch | **NO URL, held** | 10-30 | 5 / 12.6; 58.8 |
| 9 | `russ-diminni.md` | Partner, Co-Head of Trading | Brigade (108, A) | LinkedIn, 280 ch | **NO URL, held** | 10-30 | 3 / 15.5; 58.8 |

All drafts were scored with `py -3 os/career/outreach/cli.py score --stdin --level <level>`. MASS, the binding number,
ran 0-5 per draft. Scored as one 9-draft batch through `score.score_batch`, which counts boilerplate across the batch,
MASS ran 2.6-16.2 against a cap of 40. No draft has a FATAL. Every verdict reads REWRITE for one reason only: ANCHOR, the
known stdin artifact. The first pass failed on the "10 min" CLICHE (MASS 25-30). Dropping the minutes took MASS to 0-5.
Distenfeld's and DiMinni's first asks went undetected, and both were reworded. Each draft words its call-ask line
differently. The one sentence the drafts share is Kenneth's identity line.

Levels: `md_small_firm` (ratified 10-15) for founders, desk heads and MDs at firms of 500 or fewer people. Distenfeld scores
as `vp`, and his call ask passed at that level. Distenfeld and Fine are not new contacts. Each was the live door at their
firm with an unsent, outdated draft. Distenfeld's named call days (10/20-10/21) have passed. Fine's draft named Wed/Thu,
which breaks Kenneth's MWF rule. Rewriting each one kept one door per firm and added no second door.

## Evidence standard

Every seat and hook was re-read on 2026-10-22, first-party wherever possible. That means the person's own bio page, the firm's
team page, an SEC Form ADV, or the person's own paper. **One exception: Greco.** His hook is his own quote in The Bond Buyer
(2022-06-09), which is third-party press. His seat and email come from Ramirez's page. Each outbox file quotes the source
text, records the title check and notes what was left out. Ages, honors and school remarks were left out on purpose.

## Send dates (proposals only, and sending is the bottleneck)

Per-date sweep of `next_touch:` across all contact files, run 2026-10-22 before dating:
`grep -hoE "^next_touch: *\"?2026-1[01]-[0-9]{2}" contacts/*.md | sort | uniq -c`. Result: 10-22 16, 10-23 13, 10-26 16,
**10-27 67**, 10-28 12, 10-29 13, 10-30 9, 11-02 10, then single digits through 11-30. Every day through mid-November
already holds unsent drafts, so no date is clean. Two sends a day were placed on the days that hold Kenneth's priority ask,
and 10-27 was kept clear except for Fine, whose date was already on file. The call ask says "a Monday, Wednesday or Friday"
without a date, so a send that slips never needs re-dating.

**What "3 calls every M/W/F" means in practice.** Nine calls a week will not come from 7 cold notes. Per OUTCRY memory, the ledger shows 84 sends
on record and 2 calls held (10-07 and 10-09). These drafts are the highest-hiring-say, verified-channel FI seats left in
`firms-ranked.json`. The number that moves calls is sends per day.

## Door changes made this pass (reversible)

- **CastleOak:** the door moves from `robert-bacon.md` (EVP, capital markets and syndicate, with a bank-funding hook) to
  `dan-davis.md` (Head of Fixed Income, who still trades agencies, supras and money markets). Bacon now carries
  `blocked_by: dan-davis.md`. His draft was stale anyway, because its call days have passed. To reverse, swap the
  blocked_by lines. CastleOak's careers page says "Please do not contact employees ... regarding open positions", and the
  Davis draft never mentions a seat.
- **Ramirez, Loop, SWS:** each already has an org-inbox draft from the 10-16 batch (internships@, hr@ and recruiting@).
  An org inbox is a different kind of door, but don't send the person and the inbox in the same week. Greco and Di Russa
  go first, and the inbox notes wait a week or get cut.

## HELD, and why

| Firm | Best seat found | Why held | What would release it |
|---|---|---|---|
| Element Capital | Jason Stipanov (Deputy CIO/CRO) | Draft written. No LinkedIn URL resolved, no email published | Kenneth finds the profile in LinkedIn by hand |
| Brigade | Russ DiMinni (Co-Head of Trading) | Draft written. No LinkedIn URL resolved, only privacy@ published | Same |
| Siebert Williams Shank | Claude Seide (Head of Rates and Securitized Products); Matthew Fijko (Head of Syndicate & Corporate Trading) | Leadership page prints a name and title only: no bio, no email, no profile found. A title alone is not a hook | A bio or a quoted talk plus a channel. a search summary says an SWS 2024 release quotes Fijko (not retrieved); it could serve as the hook once retrieved and a channel turns up |
| Pharo Management | Guillaume Fonkenell (founder, from ADV Schedule A; a search summary says he ran Bankers Trust's rate options desk, NOT retrieved first-party) | pharomanagement.com did not respond. No email, no profile. Founder is London-weighted | A channel |
| Kirkoswald | Gregory Coffey (Chairman/CIO), Joseph Mauro (President), both from ADV Schedule A | The site lists no people, and no first-party bio exists for a hook | A first-party bio or talk |
| Paragon Global Markets | none | Site returns 403 to curl and WebFetch. firms-ranked notes say it is an agency futures broker that "does not participate in proprietary trading", which makes it a weak fit | Kenneth says it is worth a Playwright read |

**Not reopened. Each already has a live door:** Academy (`peter-tchir.md`, LinkedIn; carries `headline:` and a 09-28 Gmail
draft, so it was left alone), Penserra (`kevin-mclaverty.md`, equity trading not FI, and his office isn't printed as NY),
Alphadyne (`philippe-khuong-huu.md`, no channel on file), Mischler (`ryan-moran.md`, equities), Odeon CEO
`evan-schwartzberg.md` (blocked_by Distenfeld, no channel), Brean (`rob-fine.md`, rewritten above).

**Looked at and skipped:** GTS (the team page prints names without titles, and the business is mainly equities DMM), Tudor
(runs an annual intern program whose recruiting starts in Q4, so it's an application for hunter, not an outreach door),
Caxton (London program), Sculptor (no server-rendered team page).

## Contact files

New (7): `alan-greco`, `dan-davis`, `nikolay-stoytchev`, `mark-carhart`, `kevin-di-russa`, `jason-stipanov`, `russ-diminni`,
all `crm: st`, `campaign: small-firm-2027-fi`, `entry: sourced`. Updated (3): `rob-fine` (touchpoint), `michael-distenfeld`
(touchpoint, next_touch 10-28), `robert-bacon` (blocked_by dan-davis, touchpoint). Dedupe: grep for every new surname over
`contacts/` and `alumni/` returned no existing file. The only hit was Dan Davis named inside `robert-bacon.md` as "verified
but NOT entered" on 10-09.

## Before sending

- LinkedIn URLs for Stoytchev, Carhart and Di Russa come from search-index matches (name + firm). Open each profile and
  confirm the firm before pasting.
- `rob-fine.md` still has `headline: "Descap, 1991"` from the old pipeline, so `st_line.py queue` could load the OLD body.
  Send this folder's file by hand.
- No SEND.html was built (the sendpage.py builder was session-only). The emails are three, so paste from the files.
- After each send, tell OUTCRY so it can log it with `mark_sent --mailbox outlook` (emails) or by hand (LinkedIn).
