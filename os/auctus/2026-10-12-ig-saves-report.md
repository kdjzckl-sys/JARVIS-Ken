# IG saves → TORQUE: what was done, what's staged, what's yours

**Brief:** `inbox/routed/2026-10-12-ig-saves-torque.md` (routed by JARVIS on Kenneth's instruction).
**Source:** `JARVIS/wiki/raw/manual/2026-10-12-instagram-saved-sweep.md`, TORQUE section. Captions only; no reel was watched.
**Rule held:** nothing sent, posted or dialed. Every outward piece is a draft.

---

## 1. Openers → maverick: BUILT

**What the tape says the opener is up against.** Of 53 connects, 29 hit a gatekeeper. **0 of those 29 were recorded as passed, and 17 ended with you leaving your number with the gatekeeper.** So the opener you need is mostly an opener for the front desk, not for the owner. (Also: at least 3 of the 21 "callback" rows say nobody picked up, so 53 connects is an overcount.)

**What the 90,380 figure is.** It matches Gong Labs' 2018 study ([gong.io](https://www.gong.io/resources/labs/cold-call-opening-lines/)): first-touch calls, success = meeting booked, 1.5% baseline. "Did I catch you at a bad time?" booked at 0.9%. Stating a reason for the call: 2.1x. "How have you been?": 6.6x. These are correlations, measured on reps reaching buyers directly. Whether @theobjectionlab's reel says the same thing is unknown.

**Built:**
- `areas/sales-trainer/library/drills/opener-round.json`: 10 pickups in the tape's mix (6 gatekeeper, 3 busy decision-makers, 1 live DM). Each pickup line is built from tape patterns, with in-character reactions keyed to what your line actually did.
- `bin/trainer/opener_round.py`: ranks your ten lines using `score.py`'s own dimensions (no new arithmetic). It also reports flags without scoring them: the Gong bad-time ask, no stated reason, pitch before permission, no ask for the DM, no named time, fold. Rounds log to `drills/`, never to `reps/`.
- `bin/trainer/test_opener_round.py` passes. So do the three existing trainer suites.
- **Run it:** `/reps drill areas/sales-trainer/library/drills/opener-round.json`
- **Yours:** paste the actual opener lines from the saved reels (@theobjectionlab, @nick_jiggy, @jeremyleeminer, @the.salesscientist) and they get run as a creator round on the same ten pickups. They were not guessed.

**Found while building it: a scrub leak, now fixed.** A gatekeeper contact's first name, typed in lowercase in a call note, had survived into `objections.json`. That file's examples are the part that gets pasted into roleplay prompts. Every scrub pattern keyed on a capital letter. Fixed in `bin/trainer/_lib.py`, pinned in `test_seam.py`, and the library was re-mined. Nothing left Anthropic: the roleplay runs on Claude, and the revolver is blocked for this OS.

**Seam check:** still 0 reps, and only 1 of 99 tape rows came through `/dial`. Nothing has been dispositioned in the console since 09-16.

## 2. llms.txt / AEO → mercedes: NOT A GAP. aston NOT dispatched.

Verdict and sources are in §8. In short: llms.txt does nothing measurable, and "AI-search visibility" as a product is a $41–99/mo self-serve tool category that drags Auctus toward marketing work. It survives only as a ~45-minute exhibit inside the Diagnostic. There's nothing for aston to write.

## 3. Competitive watch → spotter: COVERAGE CONFIRMED, TWO SLOTS QUEUED

- **Sureflow / @seanpurvis.ai:** on Standing watch and re-checked every run since 2026-06-22 (latest brief 2026-10-12). Your two June saves fall inside that coverage at the account level. Whether those two specific reels were decoded is not recorded.
- **@lvl_aiautomations (Lobo Brothers):** covered once, 2026-06-22. Their site was under construction then and pricing was opaque, so the "4 problems, 4 AI systems for RE agents" offer was never decoded. **Queued at the top of the rotation as a re-check.**
- **The labs turning into consultancies:** not covered. **Queued second** as a market-signal run with one question: does any of it reach firms under ~200 employees? If it stops at enterprise, that's the answer.
- Edited `areas/auctus/spotter/watchlist.md`. Next spotter run is Mon 10-19 06:30, which takes the Lobo line; the labs run is 10-26.

## 4. Show rate and onboarding → lambo: DRAFTED, AND A MEASUREMENT GAP FIXED

Drafts are in `os/auctus/inbound/show-rate/2026-10-12-precall-page-and-first-24h.md`:
- **Pre-call page** for `/booked` (Calendly redirects there after booking). The copy makes no client claims. Leave Calendly's "pass event details" OFF, or invitee names and emails end up in analytics logs.
- **First 24 hours after a yes:** what you say on the call (book the kickoff before hanging up), a 7-step portal setup, a one-hour hand-over email, and a single 24-hour nudge. Both emails pass `human_voice.py`.
- **Diagnostic SOW fill sheet.** None of the 10 portal templates mentions the Diagnostic, which is your front-door product. The SOW template assumes a monthly retainer.
- **Measurement fix:** the 10-07 kill check ("no-show >30% after 10") couldn't be read, because nothing recorded whether a booked call actually happened. `inbound.py` now takes `--held yes|no`, and `learn` reports booked / held / no-show / held→bought. Tested against a scratch store; the live file was not touched. `qualify.py`'s reminder text now names the flag.

## 5. Pricing: NO /decide STAGED, ON PURPOSE

Hold the $2,500. Reasons, in order:
1. **0 price objections in 53 connects, and 0 meetings.** No buyer has heard the price on a call yet. Price is a real lever, but it isn't what's binding right now.
2. **A price change now would wreck the only live price test.** The ratified free-call kill check (by 12-01) reads "<2 of 10 held calls buy the Diagnostic". Change the price mid-test and a failure can't be attributed to anything.
3. **The tiered-retainer idea is already staged** in `os/auctus/2026-10-04-offer-shape-proposal.md` (Week One $3,500, Run from $900/mo, Managed from $2.5k), still unratified, and the site already pre-commits a raise ("first three engagements priced here").

Revisit when 10 free calls have been held. One real open item belongs to you: the credit on the Diagnostic has no expiry (see the SOW fill sheet).

## 6. Positioning → aston: ALREADY SAID; A BIGGER PROBLEM FOUND

- *"Buy the part that can't be generated":* already on the site, in substance. `/insights/public-records-deal-flow` says "A list is a commodity… Nobody can buy the four months you spent learning how one county's clerk formats a name," and *The 46 Percent* covers content generation being the lowest-moat use case. It isn't a homepage headline, but nothing needs rewriting for the save.
- *Unsexy industries:* the homepage already lists "Home services, construction, trades" and "Accounting, legal, advisory firms" as verticals.
- **The real finding: the live homepage implies clients that don't exist.** Auctus has zero paying clients, and 0 of 1,303 deals came inbound.
  - "So I started building it. First for myself, then **for firms who saw it working.**"
  - "The flagship vertical, and **it exists because clients asked for it. Real estate firms kept arriving** with the same request…"
  - "**Most engagements begin** in Advisory…"

  With the free call going live, the first prospect who asks "who else have you done this for?" lands on those lines. Proposed replacements in your voice. They are NOT in the site patch yet; one word from you and TORQUE folds them into `make_patch.py`:
  - "So I built it for myself first, and I run it every day."
  - "The flagship vertical, because it's where I started. Real estate doesn't need more leads; it needs better ones. So I built the intelligence layer that produces them…"
  - "Every engagement starts in Advisory: a paid diagnostic that finds where the leverage is, then Build and Managed once the architecture is clear."

## 7. Compliance → spark: NOT COVERED BY NAME. STRUCTURALLY ABSENT TODAY.

- **The law:** FCC 22-85 (adopted 11-14-2022, effective 11-21-2022) holds that ringless voicemail to a wireless phone "requires consumer consent because it is a 'call' made using an artificial or prerecorded voice." It doesn't ban the practice; it requires consent. ([Federal Register](https://www.govinfo.gov/content/pkg/FR-2022-12-14/html/2022-26673.htm), [FCC order](https://docs.fcc.gov/public/attachments/FCC-22-85A1_Rcd.pdf))
- **spark's gate:** scoped to SMS/WhatsApp only. It never mentions ringless voicemail or prerecorded drops. No Auctus agent lists that channel, and no transport for it exists anywhere: `send_gate.py` is email-only, and `/dial` is your own handset. Your live, hand-left voicemails are not this.
- **So:** nothing is exposed today, but nothing forbids it either. The fix is one line in `.claude/agents/spark.md`, which is outside TORQUE's walls. **For you to paste** under "TCPA / compliance":

  > - **No ringless voicemail or prerecorded-voice drops, on any number, from any Auctus channel.** FCC 22-85 (2022): a ringless voicemail to a wireless phone is a TCPA "call" made with an artificial or prerecorded voice and needs consent. Kenneth's own live, hand-left voicemails from /dial are not this.

---

## 8. Mercedes verdict (llms.txt / AEO)

Full brief: `JARVIS/wiki/raw/agents/mercedes/2026-10-12-ai-search-visibility.md`. TORQUE re-read the two load-bearing sources itself.

- **llms.txt: no answer engine reads it.** Google's AI optimization guide (updated 2026-07-10): llms.txt files "will neither harm nor help your site's visibility or rankings in Google Search, as Google Search ignores them." *(TORQUE verified.)* OpenAI, Anthropic, Perplexity and Microsoft crawler docs never mention it (mercedes). Ahrefs, May 2026: of ~38,000 domains with a valid llms.txt, "97% of those files received zero traffic"; the AI search bots made 233 requests for the files in the whole month. *(TORQUE verified.)* The @kimball.ai wrap-shop story is one uncontrolled case.
- **What does get a local firm named:** being indexed, not blocking the engines' search crawlers, claimed Google Business Profile, Bing Places / IndexNow, Yelp (Yelp's SEC 8-K confirms an OpenAI agreement), and real mentions on other sites. That is ordinary local search work.
- **As a product: a distraction.** Self-serve tools cost $0–99/mo (BrightLocal $41, HubSpot AEO $50, Semrush $99). Evidence that small firms pay for done-for-you AEO is UNSOURCED. Title and RE buyers come mostly by referral (NAR 2025: 61% of buyers and 66% of sellers used a referred or repeat agent).
- **Inside the Diagnostic: fine,** as one ~45-minute "AI Answer Check" exhibit.
- **Optional test, not staged:** mortgage brokers are the one segment whose customers shop by search (CFPB: about half don't shop; 16% consider 3+ lenders). The hook would be "here's who ChatGPT names when a buyer in your county asks for a mortgage broker", sent to 15–20 brokers, killed at 0 meetings. TORQUE is NOT running it: it adds a hook test while the trainer and free-call tests are still unread. Say so if you want it.
- **Auctus's own site, in order** (all yours; the site repo is outside JARVIS):
  1. Verify in Google Search Console and Bing Webmaster Tools, submit the sitemap, turn on IndexNow.
  2. Add `sameAs` links to the existing structured data.
  3. Claim a Google Business Profile and Bing Places listing as a service-area business.
  4. Earn mentions on other sites.
  5. llms.txt last, if ever.

  Mercedes also found that Brave Search returned no pages for `site:auctussystemsops.com`, and that a search for "Auctus Systems & Ops" surfaced other Auctus companies and not this one. Treat both as one automated check each and confirm by hand before acting.

---

## What needs Kenneth (one list)

1. Paste the creator opener lines from the saved reels, if you want them drilled. Then run `/reps drill areas/sales-trainer/library/drills/opener-round.json`.
2. Say yes or no to the three homepage replacement lines (§6). On yes, TORQUE adds them to the site patch.
3. Paste the spark line (§7) into `.claude/agents/spark.md`. Optionally, also add one line to maverick's drill mode pointing at the opener card.
4. Calendly: redirect to `/booked` once the page exists, with "pass event details" OFF.
5. Portal: void or archive Stanton's live $3,000 invoice; delete the `live-check` client; fix the "twenty minutes" line in the welcome doc; decide the Diagnostic credit window.
6. After each free call: `inbound.py update --firm "<firm>" --held yes|no`.
7. Site findability (§8): Search Console + Bing Webmaster + sitemap, `sameAs`, Google Business Profile / Bing Places. Check by hand whether Brave indexes the site at all.
