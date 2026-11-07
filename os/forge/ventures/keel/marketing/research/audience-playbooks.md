# Keel: audience playbooks (go-to-market research, 2026-11-06)

This lane covers brands that built a following on what they refuse to do, or on craft and trust, with small teams. The question was which of their mechanics a solo, founder-led, no-budget, trust-first product can run in a week, and what evidence says each one worked.

Inputs read first: `brand/BRAND.md` (claims table, voice), `ANGLE-2026-11-06.md`, `competitors/2026-11-06-startups.md` and `-bundled.md` (product level), `council/2026-10-29/VERDICT.md` (hoffman: no channel, no virality), `founder-test/TEST.md`.

Method: WebSearch and WebFetch, run 2026-11-06. **Every source below was read on 2026-11-06.** Tags: **[P]** primary (the company's own page, a founder's post, the company's own blog), **[I]** an interview or insider account published by a third party (First Round, Lenny's, TechCrunch quoting the founder), **[S]** secondary reporting or an aggregator. **SINGLE** means one source only. **UNSOURCED** means I could not find a source. Search-engine summaries were used to find pages. Where a figure came only from a search snippet and not from a fetched page, it is marked that way.

A caution that applies to the whole file: almost every "it worked" number here is self-reported by the company that ran the tactic, and none of it isolates the tactic's effect. A billboard went up and traffic grew, but nobody ran a control. Read the evidence column as "what happened next", not as proof of cause.

---

## 0. Bottom line

1. **"Doesn't send" is not new as a promise. "Can't send" is the only line Keel owns.** Every said it about Cora on 2024-12-17: "Cora will never send an email for you" [P, every.to]. Cora also archives mail, so it holds more than read access. Whether its grant includes send is not in any source I read. Keel's line has to be about capability, not intent: the Google grant is read-only, a token with more is refused, and the recipient comes from the thread's headers. A promise is policy. A grant is a fact anyone can check. That gap is the belief Keel should run on.
2. **The mechanics that fit a $0, one-person, trust-first product are receipts, a public refusal list, a build log, and a hand-run onboarding call.** Signal, Proton, Kagi, Linear and Superhuman each have primary evidence for one of these. None of them needs money. All four can start this week.
3. **The founder test already is the Superhuman onboarding call.** Superhuman made a 30-minute human onboarding mandatory. Attendance fell from 100% to about 15% when it became optional, and over 65% of onboarded customers moved their whole email over [I, First Round, ~2025-04]. Kenneth's 15-minute watched call is the same mechanic at n=10. Treat it as the product's front door, not just as a test.
4. **Notoriety is the wrong play for this buyer.** Cluely's "cheat on everything" launch got attention. Then its CEO retracted the $7M ARR figure he had given TechCrunch [P/I, TechCrunch 2026-03-05]. Superhuman's read-receipt backlash in 2019 forced a public apology and a feature change [S, Engadget 2019-07-03]. For a brand whose whole claim is "trust the grant", one number that can't be checked costs more than any launch gains.
5. **Paid reach belongs to the incumbents.** Fyxer went from $1M to $17M ARR in about 8 months with performance marketing, influencers and a $50 credit per invited teammate [I, Growth Unhinged 2025-09-24]. Keel can't match that spend and shouldn't try. What it can win is the small group that cares about the grant.

---

## 1. Mechanics, with evidence and a one-week Keel version

Each mechanic follows the same layout: what the brand did, evidence (sourced), what transfers, and how Keel runs it in a week. Keel's product claims below come only from the BRAND.md "What the brand claims" table.

### M1. A public refusal: name what you will not do

**DuckDuckGo, 2011.** DuckDuckGo put up a billboard reading "Google tracks you. We don't." Its own timeline dates "The Billboard" to 2011-01-11 and says it was "in their backyard" [P, duckduckgo.com/about, undated live page]. MIT Technology Review put it on the Bay Bridge approach, facing commuters [S, technologyreview.com, 2011-01-27]. Reported cost: $7,000 for four weeks (Wired, via a mirror at wirednews.pages.dev; SINGLE, and I could not fetch the original). The claim that traffic doubled afterwards appeared only in a search summary and is not on any page I fetched: **UNSOURCED**. Today DuckDuckGo states 3 billion monthly searches and 335 team members [P, duckduckgo.com/about]. That is 15 years of growth and says nothing about the billboard on its own.

**Apple, 2019.** Before CES 2019, Apple put up a Las Vegas billboard: "What happens on your iPhone, stays on your iPhone," linking to apple.com/privacy [S, 9to5mac, 2019-01-05]. Billboards in Toronto later that year carried the "Privacy. That's iPhone." line, including "We're in the business of staying out of yours" [S, AppleInsider, 2019-07-04, from search summary]. Apple has published no result for the campaign: **UNSOURCED**.

**1Password.** A 2015 post on 1Password's own blog states the principle: "We cannot lose, use, or abuse data that we never have." It backs that with design choices it can name. The app had no in-app analytics, and Watchtower downloads one shared breach file to every device so the server never learns which sites a user has [P, 1password.com/blog, 2015-12-03]. The page now carries a note that it is outdated: since summer 2023, 1Password has used privacy-preserving telemetry. That note matters too. A refusal has to be kept current or it turns into a liability. 1Password publishes its full security design as a white paper (Release 0.5.2 dated 2026-01-22, from search summary) [P, agilebits.github.io/security-design].

**HEY.** HEY's spy-tracker page states that HEY strips tracking pixels, names which sender added one, proxies images to hide the reader's IP, and adds no trackers to mail its users send. It claims to catch about 98% of tracking [P, hey.com/spy-trackers, undated].

**What transfers.** The refusal works when it is (a) short, (b) checkable, and (c) backed by a design choice someone could verify. DuckDuckGo and Apple aimed at a named rival. 1Password and HEY aimed at a practice. Keel should take the second route: its enemy is a practice, giving software the right to send as you, not a company.

**Keel in a week.** Publish one page, "What Keel will not do", using only BRAND.md claims. Link it from every outreach message and every build-log post. Draft (Keel's voice, BRAND §3):

> What Keel will not do
> Keel cannot send, forward, label or delete. Its Google grant is read-only mail and calendar, and a token with any other permission is refused.
> Keel never picks who a reply goes to. The address comes from the thread's own headers.
> Keel shows everything it learned about you, with the source of each fact, and you can delete any of it.
> Mail bodies are gone within 24 hours.
> Keel drafts. You press send, in Gmail.

Slop score: **0.0, clean** (78 words, short-document floor applied). The fill-in gate ("won't make up a date, a number or a promise") is left out on purpose. BRAND.md says to confirm its test coverage before copy leans on it.

### M2. Receipts: publish what you hand over, what you can't, and what it costs

**Signal.** signal.org/bigbrother lists every government request Signal has published, from 2016-10-04 to 2026-11-03 (8 entries read). The 2016 entry says "the only information we can produce in response to a request like this is the date and time a user registered with Signal" plus the date of last connection [P, signal.org/bigbrother, newest entry 2026-11-03]. In 2023 Signal published its costs line by line: about $14M a year for infrastructure, with $50M a year projected by 2025. It said it wanted to show "what a privacy-preserving alternative actually requires", and it asked for small donations [P, signal.org/blog/signal-is-expensive, 2023-11-16]. In 2021 it published the targeted Instagram ads it had tried to run, which would have shown viewers the data used to target them, along with the screenshot of Facebook disabling the ad account. The post's line: "Companies like Facebook aren't building technology for you, they're building technology for your data" [P, signal.org/blog, 2021-05-04]. A refused ad turned into a receipt.

**Proton.** Proton's transparency report shows the receipt is honest, not flattering. In 2025 Proton Mail received 9,301 legal orders and complied with 8,313, contesting 988. Proton VPN received 59 and complied with none, because "we are unable to comply with requests for user activity logs, even if they are legally binding" [P, proton.me/legal/transparency, modified 2026-01-06]. A receipt that admits compliance where compliance happens is believable on the rows where it says no.

**Kagi.** kagi.com/stats is a public live counter. On the day I read it, it showed 75,941 members, 10,216 families, 397 teams, 3,231 Orion+ members and 999,300 queries in the past day. The page's own date read "Nov 7", presumably a UTC rollover [P, kagi.com/stats]. Its blog reported early unit economics in the open: about $26,500 MRR, about $100K a month in costs paid by the founders, and about $0.0125 a search [P, blog.kagi.com/status-update-first-three-months, 2022-09-01].

**Evidence it worked.** Signal and Proton publish no conversion data for their receipts: **UNSOURCED**. Kagi grew from about 2,600 paid customers (2022-09-01) to 20,000 (2024-01-24) to about 50,000 (2025-06-09) to 75,941 on the stats page today, with "zero marketing" in the early period [P, Kagi blog posts below]. The link between the stats page and that growth is not measured.

**Keel in a week.** Keel's receipts are its test counts and its own test results, published as numbers:
- Scope: a token with any scope beyond `openid email gmail.readonly calendar.readonly` is revoked and refused. `tests/crypto-oauth.test.ts` passed 13/13 on 2026-11-01 (ANGLE §0).
- Recipient: `to` comes only from the thread's headers. `tests/handoff.test.ts` passed 14/14 (ANGLE §0).
- The founder test count, 0/10 today, published as it moves, including if it ends below 3.
- What Keel keeps, next to what it purges. This is Proton's lesson: say plainly that drafts and profile facts are stored (with sources, deletable) while bodies are purged within 24 hours. Before publishing, confirm the exact list of stored fields against v1. I did not read v1 for this.
- Cost to serve: musk's falsifier (at or under $10/user/mo) has no measured number yet. Every's Cora post gives a public precedent for publishing cost: $25-35 per user per month at first, cut to under $5 [P, every.to, 2025-02-04]. Keel should publish its number once three real inboxes have run, and not before.

Draft build-log post (Kenneth's voice; the `[[fill]]` stays until the number exists):

> Keel build log, week of Nov 9.
> Scope test: 13 of 13 pass. A token with any scope beyond read-only mail and calendar is revoked and refused.
> Recipient test: 14 of 14 pass. The to-address can only come from the thread's own headers.
> Founder calls this week: [[fill: number]] of 10.
> Not built yet: the permissions panel, the weekly receipt, open loops by role.
> Nothing was sent by Keel. It can't send.

Slop score: **0.0, clean** (66 words, short floor). The "Not built yet" line is deliberate. The Permissions panel, the weekly receipt and the open-loops tabs are ANGLE product changes 1 to 3, and none of them is built. Saying so is part of the receipt.

### M3. A public fight with a giant

**HEY vs Apple, June 2020.** Basecamp launched HEY, invite-only, after two years of development. Apple rejected its app updates unless HEY used in-app purchase. DHH answered in public: "There is no chance in bloody hell that we're going to pay Apple's ransom" [P, hey.com/apple, content dated 2020-06-16, page undated]. Apple approved a revised version around 2020-06-22, and DHH said on 2020-06-25 that approval was definitive [S, 9to5mac 2020-06-22; iPhone in Canada, via search]. DHH said more than 100,000 people had signed up for invites [S, June 2020 report via search summary; SINGLE]. 37signals later ran the same pattern with numbers attached: it published its cloud exit, a bill falling from $3.2M to $1.3M a year and projected savings of more than $10M over five years [P, world.hey.com/dhh, 2024-10-17].

**What transfers.** The fight worked because it was real, it was about a principle HEY's audience already held, and the founder had a following that could carry it. Keel has none of the three. Apple handed HEY its fight; manufacturing one is how you end up in M9.

**Keel in a week.** Don't pick a fight. One real candidate is coming: Google's verification and CASA requirements for the `gmail.readonly` restricted scope (ANGLE §2). If it turns out to cost a read-only tool as much as it costs one that can send, that is a true, specific, publishable story about what it costs to stay small and read-only. Write it when the facts exist. Not this week.

### M4. Build in public on a fixed cadence

**Linear.** Karri Saarinen, 2020-05-18: Linear published "over 50 changelogs" in the previous 12 months, "over 1,000 people" followed and interacted with them, and "most angel investors and VCs" he met had already been following the changelog. He recommends a weekly or biweekly cadence, with one to three larger changes and the small fixes grouped. His line: "Having a changelog reminds you each week that the way forward is to keep making something people want" [P, linear.app/now/startups-write-changelogs, 2020-05-18]. The Linear Method page "Build in public" says: "It might feel dangerous to show what you're building but often it's more useful" [P, linear.app/method/build-in-public, undated]. The current cadence is about every two weeks: 8 entries between 2026-08-13 and 2026-11-05 [P, linear.app/changelog]. Saarinen's 2025 Config talk frames quality as the brand: "Quality is a choice we can make every day" [P, linear.app/now/why-is-quality-so-rare, 2025-05-27].

**The Browser Company.** It ran a weekly podcast with "real-time updates on what's working, what's not, and our biggest questions". In one episode Josh Miller asked how to reach the "99% of Arc members who aren't listening" [S, podcast feed via search; transistor.fm/chartable]. That is an admission that build-in-public reaches a small core, not the base. Its 2025 letter to members published usage numbers against itself: 5.52% of DAUs regularly used more than one Space, and 0.4% used a feature the team loved. Of the Arc decision it said, "We knew. We were just in denial" [P, browsercompany.substack.com, 2025-05-26].

**What transfers.** A fixed day, a fixed format, numbers, and the failures alongside the wins. Linear's evidence is the most direct in this file: a named count of followers and investors who came in through the changelog. It is self-reported.

**Keel in a week.** Every Friday, a build log in the M2 format, posted by Kenneth on LinkedIn (his only measured channel) and sent to the owned list (§3). It covers the week's test counts, what shipped, what didn't, and the founder count. If the 11-28 kill check fails, the last post says so in the Browser Company letter's register: what was learned, with the numbers.

### M5. A waitlist with a filter, and a mandatory human onboarding

**Superhuman.**
- Waitlist: "more than 275,000 people on the waitlist" while invite-only at $30/mo. Rahul Vohra's reason: "I want everyone who uses Superhuman to be deliriously happy with their experience". Applicants filled in a survey so the company knew "when to reach out to you" [I, TechCrunch, 2020-06-18].
- Segment: the first product-market-fit score was 22% "very disappointed". Narrowing to the people who loved it (founders, managers, executives, business development) raised it to 33%, and about three quarters of product work took it to 58%. The post's line: "it's better to make something that a small number of people want a large amount" [P, blog.superhuman.com, 2018-11-27; first in First Round Review 2018-11-13].
- Onboarding: early sessions ran up to 90 minutes and later 30. Each call produced about 10 pages of notes, 5 to 10 feature requests and 5 to 10 bugs. When the call was made optional, attendance fell from 100% to about 15%. "Over 65% of new customers fully transitioned their email to Superhuman after their human-led onboarding", more than double the rate without it. Referrals per customer were about 2x, and activation nearly 2x, a figure the author flags for selection bias [I, review.firstround.com/superhuman-onboarding-playbook, by Gaurav Vohra; undated page, image paths suggest 2025-04].
- Lenny's Newsletter: 20 people onboarding by hand at peak, and true virality comes from users recommending what they love, not from viral mechanics [I, lennysnewsletter.com, 2025-03-23].

**Linear** launched a private alpha with a sign-up (2019) and, per podcast summaries, a survey to choose which teams to onboard first [S, search summaries of Lenny's Podcast; SINGLE]. A claimed 10,000-person waitlist is from a secondary profile only: SINGLE, unverified.

**What transfers.** Scarcity that follows from a real constraint (Superhuman needed to onboard by hand) reads as care, not as a trick. Vohra rejected the FOMO reading in the same interview. Keel has a real constraint: Google Testing mode allows 100 named testers and ends refresh tokens after 7 days (ANGLE §0, DEPLOY-PLAN).

**Keel in a week.**
- Make the constraint the policy, in public. Draft (Keel's voice):
  > Seats are limited. Keel's real-inbox test will run in Google's Testing mode, which allows 100 named people and ends each connection after 7 days, so every seat goes to someone Kenneth has already talked to. The first step is short. You use the prototype for 15 minutes and he watches.

  Slop score: **0.0, clean** (47 words, short floor). First draft scored 95.2 (heavy) on low sentence-length variance alone and was rewritten. "Will run" is deliberate: the hosted build is not live (ANGLE §7 Q1).
- Keep the call as written in TEST.md and ANGLE §5. Do not add the Sean Ellis question inside the call, because it would change the council's instrument. If Kenneth wants it, it goes in a follow-up note after the call is logged, only to people who used the prototype. That is his call.
- Keep Superhuman's notes discipline: after every call, log a feature request count and a bug count beside the TEST.md row.

### M6. Founding members, member funding, and a structure that keeps the promise

**Kagi.**
- Launch: "210 people became customers on that very first day" of the Hacker News launch, and 121 were still customers three years later. Break-even profitable since about mid-2024 [P, blog.kagi.com/first-three-years, 2025-06-02].
- Early growth: "this is with zero marketing and fully relying on word of mouth". 30 to 50 signups a day, about 20% converting to paid, 77% of payers paying in their first week, zero marketing emails since the beta [P, blog.kagi.com/status-update-first-three-months, 2022-09-01].
- Members as investors: a $670K SAFE from 42 accredited investors, "most of whom are actual Kagi users" [P, blog.kagi.com/safe-round, 2023-06-28]. Later, 93 member-investors across two rounds [P, via search of blog.kagi.com]. The company page puts the external round at about $2.5M from about 93 angels, mostly community, and the founder's own money at about $3M from 2018 to 2023 [P, help.kagi.com/kagi/company, undated]. The two Kagi pages differ on the totals; both are primary.
- Rituals: at 20,000 paying members Kagi gave the first 20,000 a free t-shirt, spending "nearly a third" of its investor-raised funds, and set 50,000 as the next milestone [P, blog.kagi.com/celebrating-20k, 2024-01-24]. At 50,000 it ran a free search portal and Kagi for Libraries, and the CEO kept a promise to dye his hair turquoise. The Discord had over 7,400 members [P, blog.kagi.com/50k, 2025-06-09].

**Proton.** The 2014 Indiegogo campaign raised over $550,000 from over 10,000 people [P, proton.me/blog, 2018-05-16]. Wikipedia gives $550,377 from 10,576 donors against a $100,000 goal [S]. Signups were paused within days of the 2014 beta because the first server hit capacity [P, same post]. In 2024 the founders donated shares to a Swiss non-profit foundation, which became the largest voting shareholder and can block a change of control: "Because Proton has no venture capital investors, we can take this additional step to secure the future" [P, proton.me/blog/proton-non-profit-foundation, 2024-06-17].

**What transfers.** Members who paid early were treated as owners. They were thanked by number, told the plan, and given rituals with a date on them. Proton went one step further and turned the promise into structure, so it outlives the founders. For Keel the read-only grant already is that structure. The scope pin and the revoke-on-excess check are in code.

**Keel in a week.** No price, no investment ask, and no promise about future pricing. ANGLE §2 says not to lead with $20, and an offer would leak into the founder test's pay signal. The founding cohort is the first people who chose to hear from Keel: everyone who joins the list in §3 before the 11-28 kill check. Number them in the build log ("list: 23 people") the way Kagi numbers members. Leave the ritual unnamed until the founder test passes; inventing one before anyone cares is the Cluely error in miniature.

### M7. A writing-led audience, and the bundle

**Every.** Cora launched as a private beta with a waitlist, with paid Every subscribers moved to the front [P, every.to/p/introducing-cora-manage-your-inbox-with-ai, Dan Shipper, 2024-12-17]. By 2025-02-04 more than 10,000 people had joined the waitlist, and Cora went into the $20/mo bundle with Spiral, Sparkle and Lex [P, every.to/on-every/the-every-bundle-now-includes-cora, 2025-02-04]. The writing built the audience, and the audience was the launch list. A June 2025 podcast transcript cites over 1,000 daily active users [P, every.to podcast transcript, via search; SINGLE]. Every's total paying subscriber count: **UNSOURCED**. Only a secondary profile claims 70,000+ subscribers.

**Keel overlap.** Cora is the closest positioning on record: an inbox tool from a writing brand, drafting in your voice, "will never send an email for you". A secondary review says Cora is Google-verified and CASA Tier 2, and left beta in 2026 [S, tooldirectory.ai, reviewed 2026-06-16; SINGLE]. If that is true, Cora already paid the verification cost that ANGLE §2 names as Keel's ceiling.

**Keel in a week.** Kenneth has no writing audience among founders. His measured LinkedIn yield is S&T recruiting, not founders. The writing-led version that fits is one short essay a week, on LinkedIn and to the list, about one belief: the right to send. Draft (Kenneth's voice):

> Several inbox agents that shipped this year can send as you, with an approval step in front of it.
> Keel doesn't ask for that permission. Its Google grant is read-only, so nothing needs approving: it drafts, and you press send in Gmail yourself.
> That has a cost. No draft appears in Gmail on its own, and a long one becomes a Copy button. My bet is that a founder whose inbox holds a raise or a board thread will take that trade, and I'm testing it with 10 founders this month. I'll post the count either way.

Corrected 2026-11-07 (REVIEW M10): "before Nov 15" became "this month", because the calls now run to 11-24 and a dated public promise that misses breaks the numbers-from-a-log rule. Re-scored in the kit as LI-02: 0.0 clean.

Slop score: **0.0, clean** (96 words, short floor). First draft scored 87.7 (heavy) on sentence-length variance and was rewritten. Source for "several inbox agents can send behind approval": ANGLE §1 item 1, which cites Duet (claude.com, 2026-10-21), Gemini Spark (blog.google, 2026-05-19) and Claude's Gmail connector ([S], 2026-08-19). "A long one becomes a Copy button" is the ~1,800-character limit in ANGLE §0. It is a cost, stated as one.

### M8. Insider language, community-built pieces, rituals

**Raycast.** At its Series A, Raycast's community had built over 100 extensions, the Store was open to all, and the team shipped weekly updates: "All of this wouldn't be possible without our amazing community" [P, raycast.com/blog/series-a, 2021-11-30]. Community managers pick 3 extensions to feature each month, in the app and online [P, manual.raycast.com/store, undated, via search]. Later counts of 500+ and 1,500+ extensions come from a Product Hunt page and a preview-domain jobs page [S; dates unclear]. Slack community size: **UNSOURCED**.

**The Browser Company.** Users were "members", and the most loyal were called "fanatics". Most members didn't notice that feature work had stopped, which the company read as members valuing stability. Arc members were first in line for Dia [P, browsercompany.substack.com, 2025-05-26]. Coverage of the Dia pivot reports that many Arc fans were unhappy [S, tidbits.com, 2025-06-20]. Insider identity raises the cost of a pivot.

**What transfers.** Shared nouns make people feel like insiders, and the cost is near zero. Keel already has them in BRAND §4: decision, fill-in, Approve / Hold / Kill, "Still open in your head", the weekly receipt, "Sent by Keel: 0". Community-built pieces (Raycast) need a platform Keel doesn't have.

**Keel in a week.** Use the BRAND §4 nouns, unchanged, in every build log, so readers learn them before they use the product. One caution: "weekly receipt" and "Still open in your head" name features that are not built. In public copy, call them planned until they ship.

### M9. Cautionary: notoriety, and one number that wasn't true

**Cluely.** In April 2025 Cluely launched with a manifesto comparing itself to the calculator and spellcheck, plus a video captioned "cheat on everything". It raised a $5.3M seed, and Roy Lee told TechCrunch it had passed $3M ARR [I, TechCrunch, 2025-04-21]. In July 2025 he told TechCrunch ARR had doubled to $7M in a week [I, TechCrunch, 2025-07-03]. In November 2025 he said, "maybe we launched too early", declined to share retention, and narrowed to an AI note-taker [I, TechCrunch, 2025-11-05]. On 2026-03-05 he retracted the $7M figure on X, calling it "the only blatantly dishonest thing i've said publicly online". He posted Stripe figures of $2.7M consumer ARR and $2.5M enterprise ARR, and TechCrunch says his account of how the interview came about doesn't match the record [I, TechCrunch, 2026-03-05]. A reported $15M round led by a16z appears only in secondary sources [S; SINGLE].

**Superhuman, 2019.** A widely shared blog post, "Superhuman is Spying on You", criticized read receipts that showed when and where a recipient opened a mail. Vohra apologized, said "we did not imagine the potential for misuse", and turned off location tracking [S, Engadget, 2019-07-03]. Whether read receipts became opt-in: **UNSOURCED**.

**Lesson for Keel.** The trust brand fails on its first unverifiable claim, and the failure comes years after the attention. Two rules follow. Publish only counts that come from a test or a log. Never round up a founder-test result, a list size or a cost. Notoriety is also the opposite of BRAND §2 ("calm, exact, discreet").

### M10. In-category contrast: how the leader actually grew

**Fyxer.** Fyxer went from $1M to $17M ARR in about eight months. Its onboarding pushes team invites, with a $50 credit per invited teammate. The free trial needs a credit card and defaults to Pro, and four growth engineers run one or two experiments a day [I, growthunhinged.com/p/fyxer-ai-growth, Kyle Poyar, 2025-09-24]. Per search snippets of the paywalled part of the same post, performance marketing drives about half of new growth, with 200+ ads live at a time across Meta, YouTube and Google. That part was not visible on fetch: SINGLE, unverified.

**What transfers.** Nothing Keel can afford. The team-invite loop also runs against Keel's segment: hoffman's point is that Keel's drafts go out under the user's name, with no built-in virality (VERDICT §4). This section is here to show the size of the gap, not as a mechanic to copy.

---

## 2. Fit filter

Cost is cash. Time is Kenneth's hours in the first week. The verdict is for the week of 2026-11-07.

| # | Mechanic | Cash | Kenneth's time, week 1 | Primary evidence it moved anything | Main risk for Keel | Verdict |
|---|---|---|---|---|---|---|
| M1 | Refusal page | $0 | 1 h | Weak: no brand published a result | Claiming beyond the grant | **Run** |
| M2 | Receipts (tests, founder count, kept vs purged) | $0 | 1 h/wk | Kagi growth alongside open stats (correlation only) | Publishing an unmeasured number | **Run** |
| M3 | Public fight | $0 | n/a | HEY: 100k+ invite signups (SINGLE) | Manufactured conflict | **Don't**, until a real one exists |
| M4 | Friday build log | $0 | 1 h/wk | Linear: 1,000+ followers, most investors followed (self-reported) | Cadence slips | **Run** |
| M5 | Constraint as policy + watched call | $0 | 15 min/call | Superhuman: 65%+ full switch, ~2x referrals (insider, selection bias flagged) | Leaking a pitch into the test | **Run** (it's the founder test) |
| M6 | Founding cohort, numbered | $0 | 0 | Kagi: 210 day-one, 121 retained; member SAFE | Price or perks promised too early | **Run, numbers only** |
| M7 | Weekly belief essay | $0 | 1 h/wk | Every: 10,000+ Cora waitlist off a writing audience | No founder audience yet | **Run, small** |
| M8 | Insider nouns | $0 | 0 | No direct evidence | Naming unbuilt features | **Run** (BRAND §4 nouns) |
| M9 | Notoriety | $0 | n/a | Cluely: attention, then a retraction | Brand death | **Don't** |
| M10 | Paid and invite loops | $$$ | n/a | Fyxer $1M to $17M | Can't fund it | **Don't** |

---

## 3. What this implies for 2026-11-07 (inputs for the plan, not the plan)

Targets in this section are **PROPOSALS**. They are not evidence. The only measured inputs are Kenneth's: LinkedIn-opened conversations 89 of 213 (41.8%), cold email 0 of 66, and Auctus cold calls 53 connects to 0 booked. All three come from other lanes and other buyers.

**(a) Ten named, in-segment, non-friend founders by 2026-11-15.**

Corrected 2026-11-07 (REVIEW M1): the funnel below skips LinkedIn's acceptance step. A free account can attach a note to only 3 connection requests a month, 200 characters each (https://www.linkedin.com/help/linkedin/answer/46662, "Last updated: 6 months ago", read 2026-11-07 by the review, primary, SINGLE), so "openers" to strangers are blank requests first, and the ask follows acceptance. STRATEGY §4 now runs warm rungs first (first-degree founders, intro asks), then strangers in two steps, and the target is 10 calls done by 2026-11-24, test closed by 2026-11-28. The arithmetic below is kept as the lane wrote it on 2026-11-06.
- Channel: LinkedIn-opened conversations, the only measured channel. Cold email and calls measured zero. Rate in this segment: unknown.
- Funnel arithmetic. ASSUMPTION: the 41.8% open rate carries over to founders, and 1 in 4 opened conversations becomes a call. Ten calls then need about 40 opened conversations, which is about 96 openers. Compute the real rate after the first 20 openers.
- The ask is TEST.md's draft, plus one link to the M1 refusal page. A second version (M7 draft above) names the segment: "If you've ever turned off an AI tool's access to send, I want your reaction most." Kenneth decides which to send.

> I'm building Keel, an inbox tool for founders who don't have an assistant.
> It reads Gmail and Calendar and drafts replies. It can't send. The Google grant is read-only, and Keel refuses any token that carries more than that. You press send in Gmail.
> I'm looking for 10 founders with no EA to try the prototype for 15 minutes while I watch. No pitch. If you've ever turned off an AI tool's access to send, I want your reaction most.
> Reply here if that's you.

  Slop score: **0.0, clean** (83 words, short floor). Watch the ANGLE §5 rule: Q4 and Q5 come after the scoring window. This post names the read-only angle before the call, which tilts who answers. That's acceptable for recruiting the segment (ANGLE §5 asks for 2+ askers in it), but log the version each founder saw in a new column so the effect can be read.
- Stop rule (proposal): if 30 openers to founders produce fewer than 3 booked calls by 2026-11-10, change the ask, not the volume.

**(b) An owned audience: people who chose to hear from Keel.**
- The asset: an email list Kenneth controls, fed by the Friday build log (M4) and the belief essay (M7). Someone joins by asking. Nobody is added from outreach lists or past contacts.
- Proposed targets: **30 days (2026-12-07): 50 opted-in people. 60 days (2027-01-06): 150. 90 days (2027-02-05): 300.** These are guesses scaled from nothing Keel has measured. For reference only, Kagi's post-launch rate was 30 to 50 signups a day with zero marketing [P, 2022-09-01], for a different product with an HN launch.
- Quality gate (proposal): at least 10% of the list replies to a build log at least once in each 30-day window. A list that never writes back is a count, not an audience. Superhuman's test applies later: once 40+ people have used the hosted build, ask the "very disappointed" question and expect at least 40% [P, blog.superhuman.com, 2018-11-27].
- Stop rules (proposal): fewer than 25 opt-ins by day 30 means the format or channel is wrong, so change one and re-measure for 30 days. If the founder test fails on 2026-11-28, send one final build log with the numbers and stop. Keep the list; don't sell it and don't repurpose it.

**(c) Claim only what is true in code today.** Every draft above uses only the BRAND.md claims table, minus the fill-in gate until its test coverage is checked. Unbuilt features are named as unbuilt. No competitor is named in Keel's own voice. The M7 essay names no company. Its claim that "several inbox agents can send behind approval" rests on ANGLE §1's sources.

**Draft scores (bin/slop/score.py, run 2026-11-06, `--no-limits`; all short-document floored):**

| Draft | Voice | Words | Score | Band | Notes |
|---|---|---|---|---|---|
| M1 "What Keel will not do" | Keel | 78 | 0.0 | clean | |
| M2 build log, week of Nov 9 | Kenneth | 66 | 0.0 | clean | `[[fill]]` left in on purpose |
| M5 seats / Testing mode | Keel | 47 | 0.0 | clean | v1 draft scored 95.2 heavy (sentence-length variance only); rewritten |
| M7 belief essay | Kenneth | 96 | 0.0 | clean | v1 draft scored 87.7 heavy (sentence-length variance); rewritten |
| §3(a) founder ask | Kenneth | 83 | 0.0 | clean | |

A clean score is not a human pass (the slop scorer's own note, and the AI founder's "slop" read of hook-heavy invites). Kenneth reads each one aloud before it goes anywhere. Nothing here was posted, sent, scheduled or submitted.

---

## 4. Gaps: what I could not source

1. **Effect of any refusal campaign.** No traffic or signup result for DuckDuckGo's 2011 billboard (the "traffic doubled" claim appeared only in a search summary) or Apple's 2019 privacy campaign.
2. **Signal's and Proton's receipts as acquisition.** Neither publishes whether transparency pages bring in users.
3. **Superhuman waitlist mechanics.** No primary source on how invites and referrals worked or on the waitlist's later size. 275,000 (2020) is the only well-sourced figure; 450,000 and 550,000 appear only on weak secondary blogs.
4. **HEY's signup count.** 100,000+ invite signups is one report quoting DHH (SINGLE). No count after the Apple fight.
5. **Every's paying subscriber total, and Cora's OAuth scopes.** Whether Cora's grant can send is unknown, and it decides how much of "can't, by grant" is actually unique.
6. **Cora's verification status.** Google-verified and CASA Tier 2 comes from one secondary review (SINGLE).
7. **The Browser Company's video and community numbers.** No count of followers, Discord or members found. Videos are described only in secondary coverage.
8. **Raycast's community size.** No Slack member count. Extension counts after 2021 are secondary.
9. **Linear's early waitlist.** 10,000 is a secondary profile claim (SINGLE). The 2019 announcement on Medium returned 403.
10. **1Password's marketing campaigns.** Only the design-principle post and the white paper were covered. Bug bounty and ad campaigns weren't.
11. **Fyxer's channel mix.** "About half from performance marketing" and "200+ ads live" come from snippets of a paywalled section (SINGLE, not visible on fetch).
12. **Cluely's a16z round.** $15M is secondary only.
13. **Proton's exact 2014 total.** $550,377 and 10,576 are Wikipedia's. Proton's own post says "over $550,000" and "over 10,000".
14. **Founder-segment channel yield.** Nothing public measures how founders who refuse send access can be reached. Kenneth's 41.8% LinkedIn rate is from S&T recruiting. The founder test is the first measurement.
15. **Undated primary pages:** hey.com/apple, hey.com/spy-trackers, linear.app/method, help.kagi.com/kagi/company, duckduckgo.com/about, manual.raycast.com/store, and the First Round onboarding article. Each is cited with its read date (2026-11-06) and any date in its content.

## 5. Sources

[P] = primary, [I] = interview or insider account in a third-party outlet, [S] = secondary. Read date for all: 2026-11-06.

- [P] https://www.hey.com/apple/ (content 2020-06-16; page undated)
- [P] https://www.hey.com/spy-trackers/ (undated)
- [S] https://9to5mac.com/2020/06/22/hey-email-app-approved/ (2020-06-22, via search)
- [P] https://world.hey.com/dhh/our-cloud-exit-savings-will-now-top-ten-million-over-five-years-c7d9b5bd (2024-10-17)
- [P] https://signal.org/bigbrother/ (newest entry 2026-11-03)
- [P] https://signal.org/blog/signal-is-expensive/ (2023-11-16)
- [P] https://signal.org/blog/the-instagram-ads-you-will-never-see/ (2021-05-04)
- [P] https://proton.me/legal/transparency (modified 2026-01-06)
- [P] https://proton.me/blog/indiegogo-anniversary-four-years (2018-05-16)
- [P] https://proton.me/blog/proton-non-profit-foundation (2024-06-17)
- [S] https://en.wikipedia.org/wiki/Proton_Mail (via search)
- [P] https://duckduckgo.com/about (live, undated; billboard entry 2011-01-11)
- [S] https://www.technologyreview.com/2011/01/27/260460/new-search-engine-tries-billboard-advertising/ (2011-01-27)
- [S] https://wirednews.pages.dev/2011/01/duckduckgo-google-privacy (Wired mirror, 2011-01; via search; SINGLE for the $7,000 cost)
- [P] https://kagi.com/stats (live; page date "Nov 7")
- [P] https://help.kagi.com/kagi/company/ (undated)
- [P] https://blog.kagi.com/status-update-first-three-months (2022-09-01)
- [P] https://blog.kagi.com/safe-round (2023-06-28, via search)
- [P] https://blog.kagi.com/celebrating-20k (2024-01-24)
- [P] https://blog.kagi.com/first-three-years (2025-06-02)
- [P] https://blog.kagi.com/50k (2025-06-09)
- [P] https://1password.com/blog/1password-and-your-browsing-habits-what-we-dont-know-cant-hurt-you (2015-12-03; marked outdated by 1Password)
- [P] https://agilebits.github.io/security-design/1Password_Security_Design.pdf (Release 0.5.2, 2026-01-22, via search)
- [S] https://9to5mac.com/2019/01/05/apple-privacy-billboard-vegas-ces/ (2019-01-05)
- [S] https://appleinsider.com/articles/19/07/04/apples-iphone-privacy-ad-campaign-continues-with-new-billboards (2019-07-04, via search)
- [P] https://linear.app/method and https://linear.app/method/build-in-public (undated)
- [P] https://linear.app/now/startups-write-changelogs (2020-05-18)
- [P] https://linear.app/now/why-is-quality-so-rare (2025-05-27)
- [P] https://linear.app/changelog (entries 2026-08-13 to 2026-11-05)
- [P] https://browsercompany.substack.com/p/letter-to-arc-members-2025 (2025-05-26)
- [S] https://tidbits.com/2025/06/20/dia-browser-debuts-with-contextual-ai-chat-but-arc-users-feel-left-behind/ (2025-06-20, via search)
- [S] https://share.transistor.fm/s/ac7169f1 and https://chartable.com/podcasts/imagining-arc-by-the-browser-company/episodes (podcast feed, via search)
- [P] https://raycast.com/blog/series-a (2021-11-30)
- [P] https://manual.raycast.com/store (undated, via search)
- [P] https://every.to/p/introducing-cora-manage-your-inbox-with-ai (2024-12-17)
- [P] https://every.to/on-every/the-every-bundle-now-includes-cora (2025-02-04)
- [S] https://tooldirectory.ai/tools/cora (reviewed 2026-06-16, via search; SINGLE)
- [P] https://blog.superhuman.com/how-superhuman-built-an-engine-to-find-product-market-fit/ (2018-11-27)
- [I] https://techcrunch.com/?p=2004990 (2020-06-18)
- [I] https://review.firstround.com/superhuman-onboarding-playbook/ (undated; ~2025-04)
- [I] https://www.lennysnewsletter.com/p/superhumans-secret-to-success-rahul-vohra (2025-03-23)
- [S] https://www.engadget.com/2019/07/03/superhuman-email-pixel-tracking/ (2019-07-03, via search)
- [I] https://techcrunch.com/2025/04/21/columbia-student-suspended-over-interview-cheating-tool-raises-5-3m-to-cheat-on-everything/ (2025-04-21)
- [I] https://techcrunch.com/2025/07/03/cluelys-arr-doubled-in-a-week-to-7m-founder-roy-lee-says-but-rivals-are-coming/ (2025-07-03, via search)
- [I] https://techcrunch.com/2025/11/05/cluelys-roy-lee-hints-that-viral-hype-is-not-enough/ (2025-11-05)
- [I] https://techcrunch.com/2026/03/05/cluely-ceo-roy-lee-admits-to-publicly-lying-about-revenue-numbers-last-year/ (2026-03-05)
- [I] https://www.growthunhinged.com/p/fyxer-ai-growth (2025-09-24)

Repo inputs: `os/forge/ventures/keel/brand/BRAND.md`, `ANGLE-2026-11-06.md`, `council/2026-10-29/VERDICT.md`, `founder-test/TEST.md`, `competitors/2026-11-06-startups.md`, `competitors/2026-11-06-bundled.md`.

Written only to `os/forge/ventures/keel/marketing/research/`. Draft text was scored from the session scratchpad, not the repo. No browser render, so the heavy lock and preflight were not needed. Nothing was posted, sent, DM'd, scheduled or submitted. No account was signed into, and no connector was used.
