# Anthropic's Founder's Playbook, mapped to Alt. Ego (raise, GTM, deck)

bugatti (CSO), 2026-10-17. PRISM saved it. Nothing was sent, submitted or contacted.
The full scraped text is in `source/`: v3 (2026-05-06, cite this one) and v2 (2026-04-22, still served from the guide page), about 12k words each.

**VERIFY before you act on any of this**

1. **Claude for Startups is CLOSED** to new applications today. The page says "Our current cohort is now full". This overrides MEMORY 10-12.
2. **speedrun SR008** is "open now through November 1, 2026". The page calls nothing a "priority window".
3. **The keyless mentor is blocked by the /api/llm P1, not by money.** The fix is requireAuth plus a limiter keyed on `req.auth.sub`. I found no record of it being fixed.

## Headline

**The playbook is not a fundraising guide.** It's about gating each stage and using Claude at each one. Fundraising comes up in 8 passing lines, and there's nothing on investor updates, deck structure, round terms or accelerators. What it's good for is the **stage exit criteria**, because those are the tests an investor applies. The deck below is built to answer them.

## Source tags

- **[B]** claude.com/blog/the-founders-playbook
- **[G]** the guide hub: claude.com/resources/guides/the-founders-playbook-building-an-ai-native-startup
- **[C1]-[C7]** its seven web chapters:
  - C1 lifecycle
  - C2 founder role
  - C3 idea
  - C4 mvp
  - C5 launch
  - C6 scale
  - C7 same-job-new-rules
- **[P2] / [P3]** the PDF v2 / v3
- **[S]** claude.com/programs/startups

**What changed from v2 to v3.** v3:

- drops the YC "95% built by AI" quote
- removes "contracts" and the cap-table question
- requires human review for anything that touches auth, secrets or data handling
- adds "AI scans are an aid but not a substitute for qualified compliance review"

## 1. The playbook, stage by stage

**Framing [C1, C2].** The old arc of validate → raise → hire → build → raise again is replaced. "AI has erased the expectation that each new phase … requires a bigger team, a different skill set, and a fresh funding round." The founder becomes an "orchestrator of agents". The three capabilities are research, agentic coding and workflow automation. The research capability explicitly includes "pitch decks, case studies, investor memos".

### Idea [C3]

**Goal:** "assembling solid evidence that a real problem exists … before committing resources to building."

**Exit: problem-solution fit**, from "qualitative evidence, primarily from real human conversations". All three have to be yes:

1. Is the problem real and specific?
2. Does the solution address the actual problem?
3. Is there enough signal to justify building?

**Failure modes:**

- **Mistaking building for validating.** "42% of startups failed because they built something nobody wanted" (CB Insights).
- **Premature scaling.**
- **Loss of objectivity.** "Confirmation bias now comes with a research engine."
- **Competitor neglect.**

**Exercises:**

1. Turn the problem statement into a testable hypothesis.
2. Use Claude as a devil's advocate.
3. Map competitors by tier (direct, indirect, acquirer, adjacent) and argue the threat of each.
4. Mine reviews for unresolved complaints.
5. Build TAM/SAM/SOM from public data, then pressure-test it.
6. List three external trends and mark each as tailwind or headwind.
7. Interview about past behavior ("tell me about the last time…"), and have Claude flag leading questions.
8. After every 5 interviews, write a supports list and a challenges list, and check for asymmetry between them.
9. Run outreach and tracking in Cowork.
10. Name the 3 assumptions you depend on most.
11. Build only the core interaction and put it in front of 5 target users.

### MVP [C4]

**Goal:** the smallest iteration that "generates real evidence of product-market fit", with persistent context from day 1 (specs, CLAUDE.md).

**Exit:** "a specific, identifiable group of users has found the product valuable enough to return to it (retention), pay for it (revenue), or tell others about it (referral)."

**Failure modes:**

- **Agentic technical debt** ("AI technical debt … compounds").
- **False PMF.** "Your founder's friends … a Hacker News headline … none of these reliably predicts what happens at week six or week twelve."
- **Zero-friction scope creep.** Fix it with a written scope that has amendment criteria.
- **Insecure by inexperience.** A security review before any user touches the product.

**Exercises:**

1. CLAUDE.md architecture principles.
2. A scope document.
3. A session log.
4. A security brief.
5. **A measurement framework BEFORE launch.** Set "retention benchmarks, activation criteria, Day 7 and Day 30 targets". Define the false positive ("signups without activation, revenue without retention"). Then argue the adversarial case against your own traction. The playbook gives no numeric benchmarks.
6. A Cowork feedback loop.

**PMF tests:**

- Sean Ellis: more than 40% "very disappointed".
- The effort test: things start "pulling instead of pushing".
- No single data point decides it.

**Pivot diagnostic:** after 3 or more cycles with no movement, ask:

1. Is one segment different?
2. Is it a positioning gap or a product gap?
3. What would have to be true?

### Launch [C5]

**Goal:** a repeatable growth engine plus hardened infrastructure. The founder holding every thread becomes the bottleneck.

**Exit:**

1. Growth is channel-driven, and CAC, LTV and payback are known and defensible.
2. The product handles production load.
3. There's no founder bottleneck.

**Failure modes:**

- Technical debt comes due.
- The founder becomes the bottleneck.
- Compliance can no longer be deferred.
- Expansion before you're ready ("funding opportunities … can also be where product-market fit goes to die").

**Exercises:**

1. A codebase audit.
2. An operations audit: automate / human-not-you / founder-only.
3. A compliance scan.
4. A lightweight PM operating system: sprint cadence, spec template, triage tree, weekly metrics brief.

### Scale [C6]

**Goal:** a moat from accumulated depth.

**Exit:** profitability without outside capital, IPO-readiness, or acquisition. The test: "If a well-funded incumbent copied your product today, would your users stay?"

**GTM:** "Idea, MVP, and Launch stage growth often originates from founder-led selling". The ceiling shows up as flattening curves, rising CAC, and a pipeline that only moves when the founder does.

**Exercises:**

1. A bottleneck map.
2. A stall test.
3. An enterprise gap analysis.
4. Edge-case tests as a "map of your moat".
5. A one-page moat narrative.
6. An integration audit.

## 2. Fundraising

### Every line in the playbook that touches raising

1. You don't need a fresh round at every stage. [C1]
2. Claude drafts pitch decks and investor memos. [C2]
3. A competitive landscape built "before a fundraise". [C3]
4. The prototype is "a functional sample … for customer and investor conversations". [C3]
5. Investors' portfolio buyers are a source of false PMF. [C4]
6. Funding opportunities "can also be where PMF goes to die". [C5]
7. "Investor-facing metrics narratives" come at the Scale stage. [C6]
8. The moat narrative: a competitor "couldn't replicate it in under two years". [C6]

**Not covered anywhere:** investor updates, deck structure, round sizing, SAFEs, valuation, accelerators. The linked "The AI investment firm" guide returns a 404.

### The metrics it treats as evidence

These double as investor proof:

- retention, revenue, referral
- activation
- D7 and D30 against targets set in advance
- Sean Ellis above 40%
- the effort test
- at Launch: CAC, LTV and payback by channel

### Programs (first-party pages, read 2026-10-17)

| Program | Deadline | Money / terms | Other |
|---|---|---|---|
| **speedrun SR008** | Open through **Nov 1, 2026** | Up to $1M. The 10% equity figure is not re-verified | Residency **Feb 1 to Apr 16, 2027, in SF**. Kenneth's leave-of-absence GO/NO-GO decides it |
| **YC W27** | **Nov 2, 8pm PT** | The 7% figure is not re-verified | Decision by Dec 11. Batch Jan-Mar, SF |

### 12-slide deck for Alt. Ego

The order is bugatti's synthesis, not the playbook's. Each slide answers one exit test. **Leave a MISSING cell blank. Never fill it with a guess.**

| # | Slide | The one claim | HAVE | MISSING |
|---|---|---|---|---|
| 1 | Alt. Ego | An identity platform that shows you who you are and builds your life around it | Live at www.alt-ego.org; three worlds; brand v1 | A category line tested on users |
| 2 | Problem | Self-improvement is solo, and nobody sees your streak | The thesis (email-drafts.md) | **Zero discovery interviews on record.** This is the Idea exit #1 gap |
| 3 | Why now | Identity-share loops are proven, and AI makes personal plans cheap | Wrapped personality cards, 156M+ engaged (reported, TIME); Instafest 5M+ (reported) | The three-trends analysis |
| 4 | Product | Reveal, then plan, then accountability | Astra reveal, Origin Report, Higher-Self catalogs, fit check | **Brotherhood isn't live for real users** (HOUSE_MEMBERS = [You]). **The mentor is a scripted stub.** Claim neither |
| 5 | Demo | The reveal is the moment people want to share | Launch-brag video (21s, 10-07) | **The 2-min demo** (YC and speedrun ask for it) |
| 6 | Traction | A specific group comes back | 7d to 10-07: 42 views → 15 starts → 6 completes | D1/D7/D30 by cohort, Sean Ellis, a non-friends cohort. Show it as "6 of 15", not a percentage |
| 7 | Distribution | The artifact is the ad (Origin Card → Story → friend) | GTM plan; `?via=` live 10-16 | 0 reels posted; share rate, k and reach unmeasured |
| 8 | Market | Identity and personality is a mass category | 16Personalities "nearly 100M" (company claim) | A bottom-up TAM. Any TAM figure today is UNSOURCED |
| 9 | Competition | The others are 1:1; this is the group | Tomo, Momo, Status, Co-Star; Wishew watch | The tiered map with each competitor's steelman |
| 10 | Model | (undecided) | none | Pricing, a paying user, LTV |
| 11 | Founder | A student founder who ships alone at AI-native speed | Solo build; beta in weeks; Seton Hall Math Finance | Solo-founder discount: ~14.7% of priced-round dollars (10-03 brief). Price it in |
| 12 | Ask | (undecided) | Accelerator terms set the first price | Round size, use of funds, an **entity** |

**Hard rule:** "47 active members" is hardcoded in the live /app and is fabricated traction. It never appears in the deck, in an email or in a reel.

## 3. GTM: what transfers from the playbook

1. **One channel, measured.** That's Instagram (the Origin Card → Story loop and reels). Organic CAC is founder time: track hours per 100 completes, card k, and `?via=` taps per 1k by episode.
2. **Founder-led growth is legitimate through Launch.** Kenneth on camera on his personal account comes before any faceless brand content.
3. **Interview language becomes the hook.** Past-behavior interviews with completers and quitters supply the frame-1 words for reels.
4. **The effort test is the kill signal.** If every complete still takes a 1:1 text by Nov 6, the card isn't pulling. That matches the existing kill condition (share rate under 15% or k under 0.1).
5. **A weekly metrics brief, automated** (readout.mjs + via-readout.mjs, Class C).
6. **No expansion before you're ready.** Hold the 25-40 career-changer cohort until the student cohort has a D7 read.
7. **Don't import the B2B cold-outreach exercise.** IG DMs never cold-open, and Kenneth sends everything.
8. **Skip Product Hunt.** It's low fit for this audience.

## 4. Which stage Alt. Ego is in

**On paper it's in the MVP stage. On the evidence it has never cleared the Idea exit:** there's no record of a single discovery conversation. That's the playbook's first failure mode almost word for word: idea, then prototype, then treating the prototype as the validation.

**Gaps to the MVP exit:**

1. No D7/D30 targets or false-positive definition was set before launch.
2. The cohort is friends, which the playbook calls "ephemeral".
3. Retention is unmeasured.
4. Referral is only just measurable.
5. No revenue model.
6. No Sean Ellis test.

**Already done:** the security gate (ultron) and persistent context.
**Missing:** a scope document with amendment criteria.

## 5. Claude for Startups

- **Status: closed.** The cohort is full, and the only option is a newsletter for the next one. [S]
- **Credits:**
  - Up to $100K in API credits "claimed through your VC", only for partner-network VCs, and the list isn't published.
  - Up to $45K in partner discounts.
  - Credits work on the first-party Claude API only.
- **Entity required?** Not stated on the first-party page. Third-party sites say yes, but they're unverified and they conflict.
- **Does it unblock the mentor? No.** The program is closed, and the gate is the /api/llm P1, not money.
- **Class A path that works today:** fix the P1, then a separate capped key on paid first-party Anthropic. That keeps the privacy.html promise. Cost at beta volume is likely trivial, but there's no token profile yet, so that's UNSOURCED.

## 6. Top 5 moves, Oct 17-31, ranked

1. **Measurement framework plus closing the Idea gap.**
   - Write the D7/D30 targets, the activation definition and the false-positive definition into os/altego.
   - Run Sean Ellis on everyone who completed.
   - Do 10 past-behavior interviews with completers and quitters.

   This is the source for deck slides 2 and 6 and for the reel hooks.
2. **Turn the channel on.** First reels plus the Ring 0 Story, every post carrying a `?via=` tag.
3. **The program package.** A 2-min demo plus the 12-slide deck, blanks left blank. speedrun goes in around Oct 26-30 (closes Nov 1), YC by Oct 30 (Nov 2). Strip "47 active members" from the live app first.
4. **Unblock the mentor on the Anthropic lane.** Route the /api/llm P1 to ANVIL, then the capped key. Don't wait for startup credits.
5. **Entity, ready but not formed.** Take `os/altego/entity/formation-questions.md` to a CPA or attorney this week. Check whether each application form needs an entity.

## Where bugatti is uncertain

- Alt. Ego's numbers are 10-07 snapshots. The live readout wasn't pulled.
- Whether the card share button and the /api/llm fix have shipped was read from MEMORY, not code. ferrari confirmed on 10-17 that the card share is live.
- CB Insights 42%, Sean Ellis 40% and the YC 95% quote are each single-source as the playbook cites them.
- Claude for Startups eligibility beyond [S] comes only from third parties, and they conflict.

**Re-pull [S] on Nov 2** to see whether a new cohort opened. Read the YC SAFE page and the speedrun FAQ before Kenneth decides the first price.
