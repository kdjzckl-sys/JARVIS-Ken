# Auctus Reels Lab

Kenneth, 2026-11-13: "I want the marketing agents to study, reverse engineer, test, create saas videos on instragram reels its suppose to draw them in, create a workflow around this".

**What it's for.** Instagram Reels that make the owner of a small professional firm stop, watch, and book the free 20-minute call. Views alone aren't the goal; booked calls are.

**Workflow.** `os/auctus/workflows/auctus-reels-lab.js`, run with the Workflow tool, Kenneth's opt-in. It uses 6 to 8 agents. Agents can't launch below 1.5 GB free RAM.

## The loop

| Step | Who | What comes out |
|---|---|---|
| Study | spotter (competitor AI agencies) and aston twice (B2B SaaS outliers; what owners watch) | `runs/<date>/study-*.json` plus `.md`: 12-25 reels each, with hook, beats, CTA, visible numbers, URL and date |
| Reverse-engineer | aston | `patterns.json`, the pattern library (merged, never wiped), and `runs/<date>/patterns-update.md` |
| Create | aston | `runs/<date>/reels/<id>.md` (script, VO, shot list, caption, claim sheet) and `render-queue.json` |
| QA | rolls, then one fix round | `runs/<date>/qa.md`. Anything that fails twice is held. |
| Render | TORQUE, deterministic (not an agent): `py -3.14 bin/auctus/reels/reel.py specs/<id>.json` | `renders/<id>/reel.mp4` plus cover, sheet and `post.txt`. Tool and spec format: `bin/auctus/reels/README.md` |
| Post | **Kenneth, by hand** | Run `python os/auctus/inbound/inbound.py posted <reel-id>` after posting |
| Learn | aston (`args: { mode: 'learn' }`) | Updated pattern scores and `learn-<date>.md` with the next batch |

Modes:
- `full`: study, reverse-engineer, create, QA.
- `create`: reuse the library and write the next batch.
- `learn`: score the posted reels and plan the next batch.

`count`: reels per batch, default 3.

## Rules every agent follows

- **Fable 5.2 writes every reel (Kenneth 11-15).**
  - His words: "make it a rule for Fable 5.2 to be used to the reels in house generation".
  - Fable 5.2 (`claude-fable-5-2`) writes the concept, script, VO lines, captions and spec. In a session that means an Agent call with `model: "fable"`.
  - TORQUE's job is to render, run the checks, QA and fix renderer problems.
  - **Extended by Kenneth 11-15:** "use fable 5.2 for the script, reel generation, editing with a stack of open source models as well".
    - Fable 5.2 also runs a post-render **edit pass** on every batch.
    - The media layers run on open-source models where this box can run them. See `STACK.md`.
  - **Enforced in code.** `reel.py validate` fails any spec outside the pre-rule batches (b0, w1, m1, u1) that lacks `"author_model": "claude-fable-5-2"`.
  - **The named eval** that CLAUDE.md §8 requires for Fable is the 72 h `results.csv` read and the kill condition below.
  - No headless reel loop exists, so no routing-table change is needed. If one is ever added, its route pins `claude-fable-5-2`.
- **Draft-only.** Nothing posts, schedules or DMs. Kenneth posts every reel himself.
- **Study is logged-out public reading only.**
  - No Instagram login, nothing behind a login wall, no automated Instagram actions (account risk, same rule as LinkedIn).
  - A 403/429 means skip it, never route around it.
- **No invented numbers.** View counts and stats are quoted exactly as displayed, with URL and date, or marked "not visible".
- **Real product UI only (in product reels).**
  - Use only what's in `assets.md`.
  - Demo data is labeled as demo.
  - No mock screens, no made-up dashboards.
  - **Exception for non-product batches** (f1 onward, after Kenneth 11-15: "detach from the product"):
    - Generic illustration props under `screens/fde/` are allowed, but must be labeled "Illustration".
    - They carry no fake company or person names, and no number that isn't sourced or marked as an example.
    - They never pass for a client's real system.
- **Voice.**
  - Real people talking: the house "host" AI voice in talk style, contractions, short lines (Kenneth 11-07).
  - Nothing reads like AI.
  - Faceless by default; Kenneth on camera is his call.
- **CTA.**
  - Product reels push the free 20-minute call, "link's in the bio". Traction reels (f1) may use follow, series or save instead. The bio is the only clickable link on Instagram (caption and comment links don't click).
  - One bio link for every reel: `utm_source=instagram&utm_medium=reel&utm_campaign=ig-reels`. Per-reel attribution comes from Insights (profile activity, link taps) and the booking date.
  - No pricing in reels.
  - Call hours, if said: weekday afternoons and Saturdays.

## How a reel is tested

1. **One change at a time.** Each batch is the champion pattern plus challengers that each change one thing, usually the hook. That way a difference has a cause.
2. **Read at 72 hours.** Kenneth copies the numbers from Instagram Insights into `results.csv`, one row per reel. When the Instagram connector gets an access token (it has none as of 11-13), the learn step can read them itself.
3. **Measure per 1,000 reach, down the funnel:**
   - 3-second holds or average watch time
   - shares
   - saves
   - profile visits
   - link taps
   - DMs
   - **calls booked**
4. **No winner on one reel.** A challenger takes over only if it beats the champion on its target metric in two batches.

## Kill condition

**Kill condition:** if 12 posted reels (about 4 weekly batches of 3) produce **0 booked calls and fewer than 20 profile visits in total**, stop the lab. Move the hours back to outbound and calls.

This also answers the open question from TORQUE's 11-08 Instagram board: does Instagram reach this buyer at all? Nobody could show that it does.

**Kill check:** 2026-12-18

## Batch b0 (2026-11-13, rendered, not posted)

Kenneth, 11-13: "turn scripts into reels". The lab hadn't run yet, so b0 is cut from the one script that was already claim-checked: the 11-12 product video (`os/auctus/content/saas-video/2026-11-12-script.md`). It went into three vertical reels, one per product.

b0 is the **baseline**. Each reel is a different product, so b0 is not a controlled test. The first lab batch tests hooks against it.

| Reel | Length | Hook (first 1.5 s) | Target metric |
|---|---|---|---|
| `b0-keel-cant-send` | 38.5 s | "This assistant can't send a single email. That's the whole point." | 3-second holds |
| `b0-lead-engine-blank` | 22.0 s | "This lead list hides the phone number. On purpose." | profile visits |
| `b0-diagnostic-cycle` | 30.2 s | "How long does a deal really take at your firm? Your CRM already knows." | average watch time |

- **Checks.** All three pass: 0 decode errors, 1080x1920, -14 LUFS.
- **Voice.** Every voice line passed the on-box speech check. Four takes were re-voiced first: "Free" was heard as "Three", "Keel's" as "Keys", "drafted" as "draft it", and "A new office, an acquisition" as "The new office and acquisition".
- **Files.** Specs are in `specs/` and renders in `renders/<id>/`. Each render has a `post.txt` with the caption.

**Before posting:** the bio link must reach the free-call Calendly event. On 10-23 the IG bio pointed to a Linktree whose Calendly tile was a deleted event.

## Batch m1 (2026-11-14, rendered, not posted): book-now reels for $10M+ companies

Kenneth, 11-14: "create reels that will bring in more appointments where people will be able to sign immediately ICP: business with 10MM+ and with a lot of cash flow".

There are five reels, 26-29 s each:
- three new ones: `m1-calc-upside`, `m1-ai-zero-return` and `m1-builder-on-call`;
- the two w1 reels, `w1-diagnostic-best-deals` and `w1-keel-inbox-decisions`, re-cut with the booking CTA and rendered on renderer v2.

Every reel now ends on "Book the free twenty-minute call. First button in our bio". The comment-keyword CTA is retired, and each reel has a `linkedin.txt` with a direct booking link.

Batch sheet, posting order and sources: `runs/2026-11-14-m1/README.md`.

## Batch u1 (2026-11-14, rendered, not posted): reels where someone is using it

Kenneth, 11-14, after m1: "redo the reels ... it should feel like someone is using it and create me reels that reach to the icp".

The batch has three reels: `u1-calc-live`, `u2-diagnostic-live` and `u3-cycle-live`.
- **Live recordings.** Each is a recording of the real page at phone size, driven by a visible finger on the spoken words (`bin/auctus/reels/use.py`).
- **Replacements.** They replace m1's calculator, MIT and cycle reels.
- **Keel and builder.** These still have only the m1/w1 versions, because there's no live surface to record yet.

Batch sheet: `runs/2026-11-14-u1/README.md`. Review page: `renders/review-u1.html`.

## Batch f1 (2026-11-15, rendered, not posted): "Forward deployed", no product

Kenneth: "detach from the product for a sec and create reels on your own where we can gain traction because I'm essentially an FDE".

This is the first batch written under the Fable 5.2 rule. The thinking is in `runs/2026-11-15-f1/strategy.md`.

| # | Reel | Length | CTA |
|---|---|---|---|
| 1 | `f1-labs-send-people` | 29.3 s | Follow |
| 2 | `f1-fde-plain-english` | 29.1 s | Save |
| 3 | `f1-ninety-minutes` | 22.3 s | Save |
| 4 | `f1-three-questions` | 27.2 s | Save |
| 5 | `f1-back-office` | 26.4 s | Follow |

- **Props:** labeled illustrations in `screens/fde/`.
- **Review page:** `renders/review-f1.html`.
- **Owner check before posting:** reel 4's three questions are Fable's wording. Kenneth confirms he owns them.

## Batch f2 (2026-11-15, rendered, not posted): "First questions", aimed at the lead-list niches

Kenneth: "create reels for Auctus on /loop".

Fable 5.2 wrote these, and Fable 5.2 ran the edit pass. The edit pass moved the finger off the spoken text and re-voiced one slow scene. Notes and the edit log are in `runs/2026-11-15-f2/notes.md`.

| # | Reel | Length | Who it's for |
|---|---|---|---|
| 1 | `f2-ria-new-client` | 22.2 s | RIA COO or ops lead (onboarding; 72%, F2 Strategy via InvestmentNews) |
| 2 | `f2-ae-proposal-pile` | 26.1 s | A/E principal (proposals; win rates near 50%, Unanet) |
| 3 | `f2-cpa-before-january` | 25.2 s | CPA managing partner (about 80% say AI replaced under 15% of tasks, Oliver Wyman) |

Before posting:
- Kenneth OKs the 9 questions; they are Fable's wording, not a study.
- Post #3 by about 12-20, because it says "before January".

## Loop backlog gate

The /loop makes no new batch if that batch would push the rendered-but-unposted backlog (u1, f1, f2 and later) past 15. That backlog is 14 as of 11-15.

## Not built yet (honest list)

- **The Instagram connector token.** Until it's set, results come in by hand through `results.csv`.
- **Which Instagram account.** Kenneth's founder account or a new Auctus account. That's Kenneth's call.
- **New screens.** Keel's phone screens are 390 px at 1x and are upscaled about 2.3 times (legible, slightly soft). A 3x capture from a Keel run would be sharper. Capture needs the app running, so it's ANVIL's to schedule.

## Files

- `patterns.json`: the pattern library. It starts empty, and the first `full` run fills it.
- `assets.md`: the only visuals reels may use.
- `screens/`: copies of those screens that reels render from (Keel phone screens, lead-engine captures, the two report pages).
- `specs/<id>.json`: one render spec per reel. The create step writes them, and `reel.py ... validate` checks them.
- `renders/<id>/`: the built reel, cover, sheet, `post.txt` and `report.json`. Gitignored; rebuild it from the spec.
- `results.csv`: the 72-hour numbers per posted reel, which Kenneth fills.
- `runs/<date>/`: each run's study, update, reel scripts, render queue and QA.
