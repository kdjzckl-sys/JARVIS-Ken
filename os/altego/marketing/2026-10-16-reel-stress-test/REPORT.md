# Reel stress test: which format can drive bio-link traffic

ferrari for PRISM, 2026-10-16 (saved by PRISM: the subagent harness refused the file write; text is ferrari's, verified spot checks noted at the end). Kenneth's ask: "stress-test the Alt. Ego reels we have to see which format can generate traffic to the web app for testing."

**Every score below is a PRE-POST PREDICTION.** Alt. Ego has posted 0 reels. Scores come from rules borrowed from other accounts plus a judgment rubric. The posting test in section 5 turns them into real numbers. Data: `scores.json`. Preflight: `os/altego/preflight/runs/2026-10-16.txt|.json`. Frames: `frames/`. Caption drafts: `captions/`. Nothing was re-rendered, uploaded or posted.

## 1. Format ranking (predicted)

| Rank | Format | Cuts | Predicted traffic index 0-10 (median / best) | Gate that drives it | Test first? | Representative cut |
|---|---|---|---|---|---|---|
| 1 | **A. Identity quiz** ("which one are you") | which-one, gym-split, shadow-pairs | **7.5 / 7.5** | Gate d (intent): all three leave "which one am I" open and only the read answers it. Held back by which-one's 18s (H04b) and gym-split's illegible question at feed scale. | **Yes** | **which-one** |
| 2 | **C. Identity + product angle** | angle-b-magician, angle-a-sage, creator-unfinished | **5.0 / 10.0** | Gate a: all 15.0s with a 15+ word identity hook (clean 4/4 reach prior). Spread comes from gate d: only Magician leaves its question open. | **Yes** | **angle-b-magician** (top cut overall) |
| 3 | D. D2C proof | receipts | 5.0 / 5.0 | Clean preflight; intent 1 | No: n=1 and held (4.3) | receipts |
| 4 | **B. Identity meme card** ("you're an X if") | caregiver, jester, sage-research, sovereign, rebel-texts, explorer-stay, sage-and-innocent | **3.75 / 5.0** | Gate d: the hook names the archetype, so the reel answers its own question. 4 of 7 run past 15s. | **Yes**, as baseline (half the inventory) | **angle-c-caregiver** |
| 5 | E. Product showcase | launch-interactive-v4, launch-brag | 1.25 / 2.5 | Gate a: 7 levers missed on v4 (4-word logo frame 1, dark, 39.6s, product cold open, 4.47s shots) | No | launch-interactive-v4 (reserve) |
| 6 | F. Brand anthem | chasing-greatness-v5 | 0.0 | No question; lifestyle b-roll; rights | No (held for rights) | n/a |
| - | G. Founder on camera | scripts 01, 02, 03, 06, 11 | UNMEASURED | No media. Specs pass preflight with 0 flags. Posts on personal IG, not comparable on @altdotego | No | n/a |

Each tested format runs on 3-4 cuts, so the format is measured, not one reel.

## 2. Per-cut gates

a = preflight on discriminating levers (H05, H12, S02, format=screen_demo hit every faceless brand cut equally, excluded). b = muted scroll test, frames at 0.0/1.0/3.0s judged at 360px. c = IG-proxy SSIM on frame-1 text at 1.0s. d = traffic intent.

| Cut | Format | Length | Grade | a. Levers missed | b. Scroll 0-2 | c. SSIM | d. Intent 0-2 | Index | Status |
|---|---|---|---|---|---|---|---|---|---|
| angle-b-magician | C | 15.0s | dark | none | 2 | 0.9992 | 2: "what would I get hired for" answered only by the read | **10.0** | TEST |
| which-one | A | 18.0s | light | H04b | 2 | 0.9993 | 2: "which one are you? pick before the last card" | **7.5** | TEST |
| gym-split | A | 15.0s | dark | none | 1 (question ~8px grey at feed scale) | 0.9995 | 2 | 7.5 | TEST |
| shadow-pairs | A | 15.0s | dark | list hook | UNMEASURED | UNMEASURED | 2 | 2.5-7.5 | TEST (eyeball frame 1) |
| angle-a-sage | C | 15.0s | light | none | 2 | UNMEASURED | 1: closes its own loop | 5.0 | TEST |
| creator-unfinished | C | 15.0s | dark | none | 2 | 0.9970 | 1 | 5.0 | TEST |
| angle-c-caregiver | B | 15.0s | light | none | 2 | 0.9993 | 1: "Agree or not?" invites comments, not taps | 5.0 | TEST |
| jester-quiet-car | B | 15.0s | dark | none | 2 | 0.9983 | 1 | 5.0 | TEST |
| receipts | D | 15.0s | light | none | 2 | 0.9992 | 1 | 5.0 | HOLD (4.3) |
| sage-research | B | 16.8s | light | H04b | 2 | UNMEASURED | 1 | 3.75 | TEST |
| sovereign-plan-changes | B | 15.0s | dark | none | UNMEASURED | UNMEASURED | 1 | 2.5-5.0 | TEST (eyeball frame 1) |
| rebel-texts | B | 17.0s | light | H04b | 2 | UNMEASURED | 1 | 3.75 | RESERVE |
| explorer-stay | B | 22.0s | dark | H04b | 2 | UNMEASURED | 1 | 3.75 | RESERVE |
| sage-and-innocent | B | 17.0s | light | H04b | 2 | 0.9993 | 1 | 3.75 | RESERVE |
| launch-interactive-v4 | E | 39.6s | dark | 7 levers | 1 | 0.9979 | 2 | 2.5 | RESERVE |
| launch-brag | E | 21.1s | dark | 6 levers + 2 house flags | 1 | 0.9980 | 0 (URL end card) | 0.0 | DO NOT POST |
| chasing-greatness-v5 | F | 12.0s | natural | b-roll, hook type, rights | 1 | 0.9681 | 0 | 0.0 | HELD (rights) |

## 3. How the index is built, and what doesn't discriminate

- Reach prior (0-4) = preflight (2 if no discriminating lever missed, 1 if one, 0 if two+) + scroll score. Index = reach prior x intent / 8 x 10. Multiplicative because traffic = reach x tap rate. UNMEASURED scroll is shown as a range, never guessed.
- **Gate d is ferrari's judgment and decides most of the ranking.** If "you're a Sage if..." does leave a reason to tap, B rises to A. The test settles it.
- **Gate c separates nothing:** text cards hold SSIM 0.997-0.9995 after the 3.5 Mbps proxy encode. Compression is not this inventory's risk.
- **Gate b separates almost nothing** among text cards: every hook is on screen at 0.0s and legible at 360px, except gym-split's tiny question and the launch cuts' logo-first frame 1.
- **Preflight is mostly a length check here** (H04b) plus shadow-pairs' list hook. The three shared flags (face, founder on camera) come from the account being faceless, not from any format.

## 4. Decide or fix before posting

1. **launch-interactive-v4 shows "Get your read in about 10 minutes." at ~3.0s.** Same claim POST-PACK holds launch-brag for (intake measured ~25 min). The app and landing say "About 10 minutes" too (Kenneth's edit). Kenneth's call; holding brag while posting v4 is inconsistent either way.
2. **gym-split's traffic question is nearly invisible muted** (~8px). If format A wins, enlarge that line first.
3. **receipts stays out:** it points at Brotherhood House cards, and "47 active members" appears in alt-ego-app.html. PRISM verified 10-16: the string is in the LIVE /app HTML (2 hits). Check what real users see before receipts posts.
4. **Instagram demotes "reels that are majority text"** (Mosseri 2023, in `2026-10-12-matching-audit.md`). Formats A-D are all text-led on frame 1. If all three show very low reach, suspect this first.

## 5. The 10-day posting test (@altdotego, by hand)

One post a day, days 1-10; 72h read of day 10 closes the test on day 13. Formats rotate A C B / C B A / B A C / B; grade split roughly evenly inside each format. Day 1 assumed 2026-10-17; if it slips, order and tags stay, dates move.

**Re-dated 2026-10-22 (PRISM): nothing has posted yet** (areas/content/altego/performance.jsonl is empty, the IG connector has no token). The original 10-17..10-26 dates are void, not missed. **D1 = the day Kenneth posts ep1 and registers it**; every later slot is D1+N at 12:00 ET, the 72h read of day 10 lands on D1+12. Order, cuts, captions and tags are unchanged. If a day is skipped mid-test, the rest slide one day; the test is ten consecutive posts, not ten calendar dates.

| Day | Date | Format | Cut (under os/altego/reels/) | Bio link | /posted line |
|---|---|---|---|---|---|
| 1 | D1 | A | `2026-10-08b-which-one/which-one_1080x1920.mp4` | `?via=altdotego-ep1` | `/posted altego --draft os/altego/marketing/2026-10-16-reel-stress-test/captions/d01-which-one.md --platform instagram --via altdotego-ep1` |
| 2 | D1+1 | C | `2026-10-14-angle-b-magician/angle-b-magician_1080x1920.mp4` | `?via=altdotego-ep2` | `... captions/d02-angle-b-magician.md --platform instagram --via altdotego-ep2` |
| 3 | D1+2 | B | `2026-10-14-angle-c-caregiver/angle-c-caregiver_1080x1920.mp4` | `?via=altdotego-ep3` | `... captions/d03-angle-c-caregiver.md --platform instagram --via altdotego-ep3` |
| 4 | D1+3 | C | `2026-10-14-angle-a-sage/angle-a-sage_1080x1920.mp4` | `?via=altdotego-ep4` | `... captions/d04-angle-a-sage.md --platform instagram --via altdotego-ep4` |
| 5 | D1+4 | B | `2026-10-08-jester-quiet-car/jester-quiet-car_1080x1920.mp4` | `?via=altdotego-ep5` | `... captions/d05-jester-quiet-car.md --platform instagram --via altdotego-ep5` |
| 6 | D1+5 | A | `2026-10-07-gym-split/out/altego-gym-split_1080x1920.mp4` | `?via=altdotego-ep6` | `... captions/d06-gym-split.md --platform instagram --via altdotego-ep6` |
| 7 | D1+6 | B | `2026-10-08b-sage-research/sage-research_1080x1920.mp4` | `?via=altdotego-ep7` | `... captions/d07-sage-research.md --platform instagram --via altdotego-ep7` |
| 8 | D1+7 | A | `2026-10-08-shadow-pairs/shadow-pairs_1080x1920.mp4` | `?via=altdotego-ep8` | `... captions/d08-shadow-pairs.md --platform instagram --via altdotego-ep8` |
| 9 | D1+8 | C | `2026-10-08-creator-unfinished/creator-unfinished_1080x1920.mp4` | `?via=altdotego-ep9` | `... captions/d09-creator-unfinished.md --platform instagram --via altdotego-ep9` |
| 10 | D1+9 | B | `2026-10-08-sovereign-plan-changes/sovereign-plan-changes_1080x1920.mp4` | `?via=altdotego-ep10` | `... captions/d10-sovereign-plan-changes.md --platform instagram --via altdotego-ep10` |

Full bio link: `https://www.alt-ego.org/?via=altdotego-epN`. Reserves, in order: rebel-texts, sage-and-innocent (B), launch-interactive-v4 (E, after 4.1). A and C have no spare cut.

Raw equivalent of the /posted line (slot 1): `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/log-post.ps1 register -Draft os/altego/marketing/2026-10-16-reel-stress-test/captions/d01-which-one.md -Store areas/content/altego/performance.jsonl -ArchiveDir areas/content/altego/archive -Platform instagram -Via altdotego-ep1`

**Each day:**
1. Post at **12:00 ET** (fixed time; matches `daily.py metrics`' 12:00 assumption). Paste the caption (and first comment where present) from `captions/`.
2. Swap the bio link to that day's tag the moment the reel is live.
3. Run that slot's /posted line. Register through ONE path only: don't also run `daily.py post` (double-counts).
4. For the 10 days: no Story link stickers, no boosting, no pinning a test reel, no other @altdotego posts (or give them their own tag and exclude them). Founder posts on the personal IG keep `kenneth-epN` tags.
5. Before day 1: eyeball frame 1 of shadow-pairs and sovereign at phone size, and run `node os/altego/beta-launch/live-ig-funnel.mjs test-ep<N> quit chromium` (via-e2e.mjs predates the guest run and clicks a gate that no longer exists; live-ig-funnel passed 2026-10-22 on test-ep995: IG in-app UA, land -> start -> finish credited 1/1/1/1).

## 6. What to read

At 72h per post, from IG insights: reach, views, shares, saves, follows; 3s hold (100 minus skip rate); **profile visits per 1k reach** and **external link taps per 1k reach**. If IG doesn't break out link taps per reel, use account-level taps for the day the tag was in the bio, and say so. First six via `python -I os/altego/cadence/daily.py metrics --id <id> --age 72h ...`; the rest in the table below or `scores.json` `test_calendar[].observed_72h`.

Day 13, from the site: `ALTEGO_ADMIN_TOKEN=... node os/altego/attribution/via-readout.mjs --days 14 --json` (landed, cta, intake_start, intake_complete per tag). Fill `os/altego/attribution/views.json` first for starts per 1k views.

| Day | Tag | Reach | 3s hold % | Profile visits /1k | Link taps /1k | Landed | Start | Complete |
|---|---|---|---|---|---|---|---|---|
| 1-10 | altdotego-ep1..ep10 | UNMEASURED | | | | | | |

**Bio-swap leak:** older reels keep getting views after the bio moves on, and their taps land on the newest tag. A via tag measures "traffic while this tag was in the bio". IG's per-reel link taps are the cross-check; where they disagree, decide on IG's number and note it.

## 7. Keep / kill rules, and the power note

**Reach can't rank these formats.** Within-account sd of ln(reach) ~1.48; with 3 posts per format, SE of the difference = 1.48 x sqrt(2/3) = 1.21, so the 95% interval on a reach ratio spans ~x/÷10.7 and 80% power needs a ~30x true gap. Decide on pooled per-format rates: total link taps / total reach.

**Valid read:** each format has 3+ posts with a 72h snapshot AND 10+ external link taps across the three formats. Below that: **NO CALL**; extend with reserves or new cuts in the leader.

**Split test (exact binomial, no model):** with equal reach, X beats Y at one-sided p < 0.10 only with at least:

| Total taps (a+b) | 6 | 8 | 10 | 12 | 15 | 20 | 30 |
|---|---|---|---|---|---|---|---|
| X needs | 6 | 7 | 8 | 9 | 11 | 14 | 20 |

At 10 taps the winner needs 8 (a 4:1 split). This test finds a 3-4x tap-rate gap, not 1.5x.

- **KEEP:** highest pooled taps per 1k reach that also wins the split test against each other format. Becomes the default @altdotego format for 14 days; production moves to it (A and C need new cuts).
- **LEAN:** highest rate without passing. Run it 2:1 against the next best, re-read at 20 taps.
- **KILL (for traffic):** 0 via landings across all its posts while the leader has 5+, or loses the split test at p < 0.10. It can still run for reach/shares if it leads on shares per 1k.
- **First frame, not format:** if a format's median 3s hold is 15+ points below the best on all its posts, fix the hook before killing it.
- **App-side rates** (start/landing, complete/start) measure the intake, not the reel; don't rank formats on them under 20 landings per format.
- When this reports, the [GT] seam outranks every borrowed [MKT] rule in the ferrari ledger.

## 8. What couldn't be measured

- C: dropped from 5.4 GB to 1.91 GB during the run (ferrari's files < 20 MB; something else on the box). Per the < 2 GB rule ffmpeg stopped: no scroll frames for shadow-pairs and sovereign; IG-proxy failed on malloc (~450 MB free RAM) for explorer-stay, rebel-texts, sage-research, angle-a-sage. Those cells are UNMEASURED; siblings in the same template pass, which is inference, not measurement.
- Full reel-lab `measure.py` skipped (low C:/RAM; hard-wired to chasing-greatness sections).
- Founder scripts have no media.
- Every audience number is UNMEASURED until Kenneth posts.
- Whether IG shows per-reel external link taps on @altdotego is unverified (both readings covered in section 6).

## Connect to Alt. Ego

Funnel stage top-to-mid (cold reach -> bio tap). Loop: acquisition (reel -> profile -> bio link -> landing -> intake). Metric: external link taps per 1k reach, pooled per format, and via landings per tag. No target yet; the day-13 read sets the first. Only prior: 7d landing funnel on 10-07 (39 viewers -> 5 completes), pre-reel.

---
PRISM spot checks 2026-10-16: scores.json and 10 caption drafts exist; "47 active members" is in live /app HTML (2 hits); C: at 1.8 GB free after the run; ?via= capture live (regex served, /api/events/via 403 admin-gated).
