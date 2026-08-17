---
agent: extro
mode: campaign
date: 2026-08-10
network: mixed
people_count: 42
top_priority: chris-droussiotis — overdue since 07-29 and carrying a hard 09-08 external deadline
---

# Draft-quality backfill — 46 drafts rewritten to the research contract

**Outcome: 45 of 46 drafts clear the gate. 1 is deliberately left blocked.**

Verified twice, independently: against `lib/network-parse.mjs` directly, and
against the live cockpit (`http://127.0.0.1:3001/api/network`). Both report
`pass=45 fail=1`. Nothing was sent, queued, scheduled or automated.

## What this pass actually found

The framing going in was that the drafts "read as generic." That was true of a
few. It was not the main problem.

The main problem is that **seven drafts asserted things their own cited sources
do not say** — and in two cases contradict. The evidence block did not paper over
that; requiring a retrieved URL next to every claim is what surfaced it. Some of
these had survived four prior passes of careful self-auditing, because those
passes re-checked the *reasoning around* the drafts without re-opening the pages.

The single worst example is not a style problem at all:

- **`phil-mackintosh`** opened *"You've said the hard part of 24-hour trading is
  settlement and corporate actions processing, not the trading itself."* That
  quotation appears on no retrieved page. The Tower Research recap it came from
  explicitly carries no direct quotations from him. The draft was putting invented
  words in a Nasdaq chief economist's mouth, in the first line, under Kenneth's
  name.
- **`dean-curnutt`** opened *"You registered at Macro Risk Advisors in September
  2008, ten days before Lehman filed."* FINRA BrokerCheck CRD 2197606 — the
  file's own cited source — gives a registration begin date of **2009-04-14**.
  The file had spent two prior passes carefully quarantining an unverified
  *founder* claim while the date sitting next to it was simply untrue.
- **`christopher-stout`** dated the NJBIZ panel July 29 (the article is dated
  July 30, 2026) and put a **paraphrase inside quotation marks**, dropping "or
  wasted time" from his sentence. Misquoting a CPA back to him in the opening
  line is the fastest available way to lose him.

Also corrected: `john-ramsay` (a February 2019 article cited as if current, and
not among the file's listed sources), `gabino-roche` (a present-tense board seat
whose only source is a 2020 announcement of a three-year term that expired in
2023), `ayisha-miles` ("the whole calendar is being reintroduced" — inference
dressed as a fact about her job), `anthony-russo` (unverified monthly publication
cadence, and implying he programs a forum chaired by someone else).

## Two drafts were structurally shipping the wrong text

Neither was visible as a content problem, and both were worse than a bad draft.

- **`michele-siekerka`** — her first-touch message sat as plain prose between
  `---` rules. The only blockquote in the section was the *follow-up*. So the
  board resolved her outgoing message to **"Michele — one follow-up. I'm happy to
  share…"** — a message opening by referencing a prior contact that has never
  happened, on a contact whose status is `cold`. Her real first touch had never
  been queueable. It also introduced Kenneth as a *freshman*.
- **`vina-reddy`** — a `⚠ Repaired` editorial note was a blockquote separated
  from the message by one blank line. The parser holds a quote run open across
  blank lines, so the note and the message parsed as **one blockquote**, and the
  audit commentary was riding inside the message body.

Fixed by making the rule uniform across every file touched: **notes about a draft
are prose, superseded drafts are indented, channel instructions are not quoted.
Only the message is a blockquote.**

## The one draft left blocked, on purpose

**`hannah-figueroa:0` — insufficient public record.**

Her entire verifiable footprint is a roster line: title, city, phone, email, plus
one page placing that roster under the sell-side mandate. That is `role`, `firm`,
and a weak `tie`. No bio, no tenure, no education, no deal, no talk, no post, no
dated anything exists on any retrieved page.

A search snippet claimed a Lehigh degree and a prior Oliver James Associates
role. **No page confirming either was retrieved, so neither was used** — a
snippet is a claim that a source exists, not a source. If the Lehigh line is ever
confirmed first-party it becomes a genuinely good `tie`; Katie Kolchin holds two
Lehigh degrees.

It would have taken thirty seconds to pad her block with a `role` and a `firm`
item and clear the parser. That is exactly the generic-evidence failure the rule
exists to catch, and it would have told you nothing. The draft stays blocked and
the reason is written into the file.

Two claims in her Why-them line are also inference from a job title and are now
flagged in-file so they don't migrate into a message: that MidCap runs "a
dedicated originations function separate from its deal teams," and that the
mandate is "lower-middle-market." Neither is on any page retrieved.

## One stale seat corrected

**`katherine-lombardi`** was recorded as *current* Co-President of LIBOR, sourced
to Rutgers' myRBS page. The club's own site files her under **2023–2024** alumni
and names two different current co-presidents. The seat is roughly two years
stale. `role` corrected in frontmatter.

Her draft survived only because it was already addressed to the club inbox and
never claimed she holds the office. Had it opened "as Co-President," it would
have been wrong in the first line. It must not be re-pointed at her personally.

## Claims removed rather than sourced

These were in drafts and are now gone, because nothing retrieved supports them:

| Contact | Removed claim |
|---|---|
| `leah-traub` | "Lord Abbett is the closest large fixed income shop to my campus" |
| `michael-chizmar` | "twenty minutes down Route 4" (Fort Lee address is real; the drive time was invented) |
| `michael-gormally` | the Newark-proximity angle — his PGIM bio states no office location |
| `tendai-ndoro` | "IT infrastructure" on her service list — her page says "AI integration solutions", which is better |
| `yelena-shulyatyeva` | a question assuming the three gain-driving sectors are named in her brief. They are not; the named trio is where *layoffs* concentrate |
| `carlos-merino` | NJITA as an AI-policy body. Its own mission leads with blockchain and DeFi, and every listed 2026 event is a Bitcoin/P2P meetup |

Numbers hedged rather than asserted: no tenure figure for `ken-freeman` (RBS says
3 years IB + 5 hedge fund; his own site says "20+ years" — they don't reconcile),
no episode count that counts up for `dean-curnutt`, no date for the Meadowlands
ThoughtLeaders conference (none is published), and the `phil-mackintosh`
newsletter rename stays unverified — both Nasdaq pages timed out.

## Three drafts got better, not just compliant

- **`kevin-flanagan`** led on a 30-year career summary — true, static, and it
  dropped "for Wealth Management" from his Morgan Stanley title. It now leads on
  a live named thesis from his 2026-07-31 podcast ("a return to historical
  normalcy", the Fed cycle carrying "less forward guidance"). Harder to have
  written without listening.
- **`aubrey-amatelli`** now names her actual keynote title, *From Seton Hall to
  Silicon Valley* — a better hook than "you keynoted the Feb colloquium."
- **`aman-nimse`** was routed to a generic club inbox and opened "Hi —". His own
  address is published first-party on the exec-board page and he is confirmed
  current President. Now addressed to him by name.

## Weakest of the 45 that pass

**`michele-siekerka`.** Every verified fact is institutional — NJBIA's AI issue
area, its scale, her title — and none is about her own recent activity,
statements or moves. It clears the gate honestly but it is grounded in the
organization she runs, not in her. If you want one more source before sending,
that is the one to get: a dated NJBIA statement or testimony in her name.

## Domains that cannot be verified by this pipeline

`wisdomtree.com` and `advisorperspectives.com` return 403 to fetch;
`linkedin.com` returns 999; `nasdaq.com` timed out repeatedly. Any future contact
whose only sources sit on those domains cannot clear this contract. Worth knowing
before sourcing more people there.

## Standing rules earned this pass

1. **A quotation in a draft must be verbatim from a retrieved page, or it is not
   a quotation.** Paraphrase outside the quote marks or not at all.
2. **Date every cited artifact.** An undated citation is how a 2019 article ends
   up in a 2026 cold email.
3. **Only the message is a blockquote.** Notes are prose, archives are indented,
   channel instructions are not quoted.
4. **Re-open the page, don't re-read the reasoning.** Four prior self-audits
   examined the commentary around these drafts and missed a contradicted date and
   a fabricated quotation, both of which one fetch surfaced.
5. **A blocked draft is a finished outcome.** Padding evidence to clear a parser
   converts a research gap into an invisible one.

## Not touched

`alumni/` (pirate's, in parallel), `decisions.json`, `draft-queue.jsonl`, and
everything under `jarvis-ui/` — including `lib/network-parse.mjs` and
`lib/network.ts`. The gate was not weakened, edited, or routed around anywhere.
