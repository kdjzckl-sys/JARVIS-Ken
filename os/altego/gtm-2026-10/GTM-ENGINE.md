# Alt. Ego GTM engine, v2 (2026-10-22 to 2026-10-31)

PRISM, 2026-10-21. Supersedes nothing: GOLDEN-GTM-STRATEGY.md (10-07, the Origin Card / Instafest thesis) and csuite/week-2026-10-19/cmo-plan.md stay the strategy of record. This file is the **execution engine** for them, because the strategy was never the problem.

## Why a v2 at all

Three GTM plans in 14 days (10-07 golden, 10-09 slate, 10-19 CMO week). Measured result, scoreboard 10-21:

| 7 days to 10-21 | Count |
|---|---|
| Landings | 13 (down from 16) |
| Intake starts | **0** |
| Finishers | 1 |
| Reels posted (/posted) | **0, ever** |
| Tagged-channel traffic | 0 |

The plans aren't failing. They aren't being run. So v2 is built on one rule: **every step must be small enough to do in the 30 minutes Kenneth actually has.** Strategy stays upstream. This file is the operating loop, the funnel spec (wireframes), and the scoreboard.

## 1. The funnel, engineered (wireframes in the artifact)

Friction is counted in **taps and screens before the first answer**, and in **seconds before the first payoff**.

| # | Surface | Today | v2 spec | Status |
|---|---|---|---|---|
| W1 | Reel, frame 1 | 0 posted | Identity question on screen, 15+ words (showcase lab: 6.17x), Kenneth's face (founder lane 3.09x), original audio, "link in bio" | Scripts in SCRIPTS-wk43.md |
| W2 | IG profile | 1 bio link | Bio = one line + one link with `?via=`; 3 pinned reels = "start here"; one Highlight "Take the test" | Kenneth, 10 min, once |
| W3 | Reel landing | Full landing v2 | Headline echoes the hook. One button. Honest route line ("8 short answers, then 28 quick taps"). No user counts | Uses live landing; the CTA deep-links to prompt 1 (stark) |
| W3.5 | **Sign-in wall** (found 10-21 evening) | Google sign-in BEFORE the first question. 30d: 24 hit it, 15 started. Google refuses OAuth inside Instagram's in-app browser, so reel traffic can't get past it at all | **Removed for new visitors**: test first, sign in to save at "Enter your worlds"; in-app browsers get "Open in browser" on the save step | **BUILT** on feat/funnel-friction-2026-10-21, guest-flow.mjs 19/19, needs ultron gate |
| W4 | Prompt 1 | The heaviest essay, **5 of 11 quit here** | Easiest prompt first ("I feel most like myself when I'm ___"), placeholder "One honest sentence is enough", mic | **BUILT** (cff68d6 inside integ/beta-2026-10-20), not deployed |
| W5 | Mid-intake teaser | None | After prompt 4: "Early read: you lean X or Y. Four more answers decide it." Payoff before the work | Spec only; needs engine top-2 (stark) |
| W6 | Dilemma taps | 20 fixed | One tap, auto-advance. Adaptive stop when the read is locked (E-1, see TEST-LENGTH-STATUS.md) | Simulate first |
| W7 | Reveal + Origin Card | Card shipped, **0 shares ever** | Share button is the primary action (1 tap, Web Share). Second button: "Send it to a friend: guess my shadow" | Card live; friend-challenge = spec |
| W8 | Friend landing (`?c=`) | Card link exists | "Kenneth got The Sovereign. What would you get?" then Start. This is the k-factor loop | Spec on top of the live `?c=` |

Reel to first answer today: reel, profile, bio link, landing, **Google sign-in (a dead end inside Instagram's browser)**, entry splash, prompt 1 = **7 surfaces**. v2 target: bio link, one CTA, typing = **3**.

Live funnel, 30 days to 10-21 (`node os/altego/gtm-2026-10/gate-funnel.mjs`): 72 landings, 27 CTA taps (62% leave the landing), 24 sign-in walls, 15 starts (38% lost at the wall), 6 finishers. The two biggest leaks are the landing and the wall, both ahead of prompt 1.

## 2. Channels, ranked for a solo founder with $0 and 30 min/day

Ranked on our own measured evidence first, cross-checked against ferrari's 2026 solo-founder sweep (RESEARCH-solo-founder-gtm.md), which lands on the same top three.

1. **Founder lane, personal IG.** Identity-question hooks, Kenneth on camera, original audio. 1 per day. The lab's two strongest measured effects (identity hook 7.88x, founder face 3.09x) are both here.
2. **Direct sends to warm-not-close people.** Texts, group chats, DMs, with the reserved tags `kenneth-ep110` (texts) / `ep120` (group chats). 10 a day. Cheapest real test of whether strangers finish.
3. **The card loop.** Every finisher gets asked to share once, in person or by text. Read: shares per finisher.
4. **Campus surfaces Kenneth already stands in.** E-Club, Unity Trendsetters, the SHU Journey (Mon Nov 9): one QR card per event on a reserved `kenneth-ep1xx` tag. One mention at a meeting beats ten cold posts.
5. **@altdotego brand reels.** The 10-day identity-quiz test (marketing/2026-10-16-reel-stress-test) is ready. Post it.
6. **Founding-creator email ($0).** Already drafted (csuite/ugc-creators/OUTREACH-DRAFTS.md). Send after 10 stranger finishes, so there's something to show.
7. **Reddit / Discord self-posts.** Gated. Read each sub's rules first. Never fake a user.

8. **Gated: pay-per-view student creators** (the Jenni AI model, small): $1 per 1K views, hard cap $150-250/month, starts only after prompt-1 submits clear 70%. Paying to pour traffic into a 45% leak wastes it.

Ferrari's sweep (RESEARCH-solo-founder-gtm.md) adds one hard truth: **the consumer apps scaling in 2026 run fleets of small accounts, not one founder account.** Founder video is how you get the first few hundred users, which is exactly where we are. The fleet comes after the funnel holds water.

Not this month: retainer UGC (the Advisory Board voted 5/5 against until warm conversion is measured), paid ads, new features.

## 3. Kenneth's daily loop (30 minutes, every day through 10-31)

| Min | Action | Proof it happened |
|---|---|---|
| 10 | Film one script from SCRIPTS-wk43.md. One take, phone at eye level, window light | file in camera roll |
| 5 | Post one approved piece (alternating personal / brand), register it: `/posted --via kenneth-epNN -Platform instagram` | performance.jsonl row |
| 10 | 10 sends with the tagged link | via readout |
| 3 | Reply to every comment | |
| 2 | `node os/altego/csuite/scoreboard.mjs` | |

Agents do everything else: script drafts, hook variants, captions, cuts, readouts. Nothing posts without Kenneth.

## 4. Product, kept in the background

Kenneth's rule: the product doesn't become the objective. So the only product work this month is **friction on the funnel above**:
- Deploy integ/beta-2026-10-20 (easiest-first prompt, account deletion, LLM auth fix). One push + Render Manual Deploy. Kenneth's click.
- **Test first, sign in to save** + W3 CTA deep link (`/app?start=1`): BUILT by PRISM on Alt.-Ego- feat/funnel-friction-2026-10-21 (stacked on integ/beta-2026-10-20). Auth surface, so ultron gates it before Kenneth deploys. W7 already has share as the primary button.
- E-1 adaptive-stop simulation (PRISM, on the benchmark, no app change until it passes).
- No new features until a week hits 20 finishers (standing C-Suite rule).

## 5. Scoreboard (read daily, decide on counts)

Inputs are what Kenneth controls, so they're the commitments. Outputs are read, not promised.

| Input, by 10-31 | Commit |
|---|---|
| Reels posted (personal + brand) | 10 |
| Tagged sends | 80 |
| Event QR placements | 2 |

| Output | Baseline (7d to 10-21) | Read |
|---|---|---|
| Tagged landings | 0 | daily |
| Intake starts | 0 | daily |
| Prompt-1 submits / views | 6 of 11 (30d) | after deploy |
| Finishers | 1 | daily |
| Card shares / finishers | 0 / 0 | daily |

**Kill condition (v2 engine):** if 10 reels and 80 sends go out by 10-31 and tagged starts are still under 10, the loop isn't the problem. The hook is, and v3 changes the offer (what the test promises), not the volume.
**Kill check:** 2026-11-01. That's also when YC (11-02) and speedrun (11-01) want a traction line, so the same numbers go in the applications.

## 5b. VC Council verdict: CHANGE 6-0 -> proposed v2.1 (pending Kenneth)

Full record: vc-council/runs/2026-10-21-gtm-v2.md. Nobody voted volume or hook. Three said the promise, three said market / watching users / measurement. Proposed v2.1:
1. **Deploy first.** Guest run (wall fix) + prompt-1 fix go live before any reel counts toward conversion. Reels keep posting daily for reach (the north star); the conversion clock starts at deploy.
2. **Sends become card challenges into networks.** Seed 2-3 SHU group chats / club rosters with Kenneth's own Origin Card + `?c=<his archetype>&via=kenneth-ep120` ("guess my shadow, then see yours"). Split them into two promise arms on two tags (A: the full read, B: "one sentence, early read, send your card").
3. **One sit-along a day** (hand over the phone, watch through prompt 2, log where they hesitate) until 10 are logged.
4. **Asked vs Unasked** on the scoreboard (built 10-22, scoreboard.mjs). YC/speedrun report both separately.
5. **Kill line replaced:** by 11-01, with both fixes live, Unasked starts < 10 AND card-loop finishers < 3 -> v3 changes the offer.

## 6. Posting and A/B/C

- Kenneth's grant: "post anything, but through me first". PRISM's reading: **every piece is approved by Kenneth before it goes out, and Kenneth publishes it.** The OS hard rule (nothing auto-posts, every export is published by hand) stands. An agent-publishes-after-approval path needs a ratified decision + an IG token: drafted at proposals/2026-10-21-approved-agent-publish.md, Kenneth's call.
- **A/B/C runs on the hook, nothing else.** Same body, same CTA, three first-frame hooks. Each script carries A/B/C.
- **Instrument:** Instagram Trial Reels ([first-party](https://creators.instagram.com/blog/instagram-trial-reels)): one reel shown to non-followers first, stats in ~24h, optional auto-share to followers after 72h. **Instagram has no first-party multi-variant hook test** (the 4-variant tool is Facebook Reels). So A/B/C = three separate trial reels, each with a visibly different first frame, so they don't read as near-duplicates. Eligibility floor is unverified: Kenneth checks Settings > Account Status on both accounts once.
- **Read:** 3-second hold and link taps per 1k views, per variant. At our volume a reach-only 5v5 test is ~60% power with ~27% false positives (reel-lab, 10-08), so treat every read as directional until a variant wins twice.
