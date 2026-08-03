---
agent: ferrari
query: IG handle confirmed (@altdotego) — live-ingest the owned account, set the baseline, reconcile ig-format-spec.md against it, propose reference accounts from the fleet's own decodes, and run the format-violation pass on Midas's two unrendered batches.
date: 2026-07-30
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: "@altdotego — Alt. Ego's OWN Instagram account (first fleet verification), reconciled against areas/alt-ego/ig-format-spec.md + the 2026-07-15 and 2026-07-28 Midas batches"
top_finding: "@altdotego IS REAL and I verified it live — page title returns \"Alt. Ego (@altdotego) • Instagram photos and videos\", bio matches the three worlds verbatim, link-in-bio resolves to the live alt-ego.org waitlist. The baseline is 0 POSTS / 7 followers / 5 following, grid renders \"No Posts Yet\". CONDITION 1 is CLOSED. But the live ingest surfaced a harder blocker nobody had named: the YouTube channel @altdotego returns a hard 404 — it does not exist — and TikTok/X/Reddit could not be verified at all, which means 6 of the 13 queued cuts are held on account existence rather than on format. Separately, ig-format-spec.md is STALE in exactly the two rules (save-first outro, flat hashtag set) that already killed the 07-14 batch and have now killed all four IG cuts in the 07-15 batch — the same failure, twice, from the same unedited file."
ingest_diagnostic:
  successful_live: [instagram, youtube_shorts]
  blocked_with_workaround: []
  fully_blocked: [tiktok, x, reddit]
  notes: "Instagram native WebFetch returned usable content on 4 separate calls (bio, follower/following counts, page <title> tag, grid state, link-in-bio) — the platform wall did NOT bite on this profile, almost certainly because a 0-post public account renders no gated media. YouTube returned a definitive HTTP 404 (channel absent — a real result, not a block). TikTok returned 'Make Your Day' chrome only; X returned HTTP 402; Reddit was refused at the tool layer. Socialblade 403'd. FOUR separate WebSearch queries returned ZERO results for 'altdotego' on any platform — the account is not indexed by Google at all, which is consistent with 0 posts and is itself corroborating evidence for the baseline. alt-ego.org fetched live as an independent corroborating primary."
---

# @altdotego — The Owned-Account Baseline (First Fleet Verification)

## TL;DR

The handle is real. I verified it live and independently of Kenneth's word for the first time in the fleet's history: `@altdotego` resolves, is public, is named "Alt. Ego", and its bio is the three worlds verbatim. **The baseline is zero — 0 posts, 7 followers, 5 following, no highlights.** That is a complete answer and it should stop the escalation loop permanently.

The unblock is real but smaller than the fleet assumed. Confirming the handle clears Instagram and nothing else: **YouTube `@altdotego` returns a hard 404 and does not exist**, and TikTok, X and Reddit could not be verified. Both queued batches were built five-platform. Only the IG cuts are actually postable, and four of the five 07-15 IG cuts fail the format gate on the same stale rule that killed the 07-14 batch.

---

## Reference list (refreshed this run)

My 2026-07-28 run executed a full 90-day sweep 48 hours ago — culling 6 (Cluely, Cal AI, Limitless, Arc, AirChat, Friend) and adding 7. Re-running a full sweep two days later would be theater, so this is a delta check only, and I am saying so rather than dressing it up.

- **Still on (unchanged from 07-28):** Lovable, Perplexity, Granola, Linear, Vercel, Replit, Notion, Raycast, Cursor, Tana (watchlist), Tomo, the "-maxxing" category, Duolingo, Fanvue × OpenArt, Higgsfield (reference-only, rejected from our stack), Anthropic, Finch Care. Plus the indie verification cohort watch-block (Habit Doom / Proofs / Jrive / FineStreak / proov / Forfeit-Overlord).
- **Added:** none. Two search angles on late-July consumer-AI/self-dev breakouts surfaced no new entrant in the 48-hour window *(WebSearch, 2026-07-30)*. Honest read: absence of evidence over a 2-day window is not a signal.
- **Dropped:** none.
- **Updated — TOMO (the headline entry, refined):** now reported at **10,000 paying subscribers in 3.5 months**, and the companion app that unlocks at **20+ texting days/month has actually launched** *(SERP snippet aggregating BusinessWire 2026-06-25 + downstream trade coverage, read 2026-07-30)* — on 07-28 I had the earned-access gate as a described mechanic, not a shipped one. Tomo remains the closest new entrant to Alt. Ego's lane and is now queued at both bugatti (product read) and ferrari (social decode).

---

## Live ingest

### Instagram — @altdotego ✅ LIVE, VERIFIED, AND EMPTY

**Does the handle resolve to a real account? YES — and this is the first time anyone on the fleet has confirmed it rather than taking Kenneth's word.**

The load-bearing evidence is the page `<title>` tag, recovered verbatim:

> `Alt. Ego (@altdotego) • Instagram photos and videos`

That string is Instagram's own server-rendered title for a resolving profile. A dead handle returns "Sorry, this page isn't available." The display name is "Alt. Ego". *(recovered — native WebFetch, 2026-07-30)*

| Field | Value | Lineage |
|---|---|---|
| **Handle resolves** | **YES** — public, not private | **recovered** — native WebFetch, page `<title>` tag, 2026-07-30 |
| **Display name** | Alt. Ego | **recovered** — native WebFetch (title tag) |
| **Posts** | **0** — grid renders `No Posts Yet` | **recovered** — native WebFetch. Note: no numeric counter was returned on any of 4 calls; the evidence is the grid's own empty-state string, which is stronger than a counter |
| **Followers** | **7** | **recovered** — native WebFetch, corroborated across 2 independent calls |
| **Following** | **5** | **recovered** — native WebFetch, corroborated across 2 independent calls |
| **Bio (verbatim)** | `Know yourself. Build yourself. Prove Yourself. Beta launch Summer/Fall 2026` | **recovered** — native WebFetch, identical across 2 independent calls |
| **Link in bio** | `www.alt-ego.org` | **recovered** — native WebFetch |
| **Link destination** | Live waitlist/landing page. Headline verbatim: *"Know yourself. Build yourself. Prove yourself with others."* Also verbatim: *"Alt. Ego opens in waves. Request access to be among the first to enter the field."* Footer: Manifest / Privacy / Terms / Contact. **No social links anywhere on the page** | **recovered** — native WebFetch of alt-ego.org, 2026-07-30 (independent primary) |
| **Story highlights** | **None** | **recovered** — native WebFetch ("not visible") |
| **Profile photo** | Present — a 150×150 circular image on Instagram's CDN. **Visual content NOT recoverable** (the fetch returns the CDN URL, not a description). Cannot say whether it is a logo, wordmark or photo | **partially recovered / visual unrecoverable** |
| **Category label** | **None displayed** under the account name | **recovered** (absence) — native WebFetch |
| **Account type (Creator / Business / Personal)** | **NOT RECOVERABLE from outside.** Inference only: Business and Creator accounts normally surface a category label and action buttons, and neither is present — which *leans* Personal. But the category can be hidden, so this is **inference, not observation** | **UNRECOVERED — flagged, see Where I'm uncertain** |
| **Insights available** | **NOT RECOVERABLE from outside.** Insights are login-gated and require a Business/Creator account. With 0 posts there is no data regardless | **UNRECOVERED** |
| **Most recent post / cadence** | **N/A — there are no posts.** No cadence exists to read | **recovered** (absence) |

**Grid / profile look:** there is nothing to describe. No grid, no pinned posts, no highlights. **This is the baseline: a correctly-configured, publicly-resolving, completely empty account.** I am not padding this and I am not inferring activity that isn't there.

**Corroborating negative:** four separate WebSearch queries (`"altdotego" instagram`, `site:instagram.com altdotego "Alt. Ego"`, `"altdotego" tiktok OR reddit OR youtube OR twitter`, and an app-level query) returned **zero** results for the handle on any platform. Google has not indexed it. For a 0-post account that is exactly what you'd expect, and it independently corroborates the empty baseline from a second direction. *(WebSearch, 2026-07-30)*

**Why the wall didn't bite (worth recording for future runs):** my standing spec says native IG fetches return chrome only, confirmed end-to-end 2026-05-20. That did not hold here, and it also didn't hold for @finchcare on 07-28. The pattern across both: **profile-level metadata (bio, counts, title tag) is reachable; post-level content (captions, engagement, comments) is not.** A 0-post account has nothing but profile-level metadata, so it reads clean. Update the working model rather than the rule — attempt the native profile fetch first, still expect post-level to be walled.

### YouTube Shorts — @altdotego ❌ DOES NOT EXIST

`https://www.youtube.com/@altdotego` returned **HTTP 404 Not Found** *(native WebFetch, 2026-07-30)*. This is a definitive result, not a block — YouTube serves a live channel page for real handles and 404s only for absent ones. **There is no Alt. Ego YouTube channel.** This is load-bearing for Part 3: two queued YouTube cuts have no surface to post to.

### TikTok — @altdotego ⛔ UNVERIFIED

`https://www.tiktok.com/@altdotego` returned only the generic string "Make Your Day" — TikTok's login-wall chrome, exactly as the spec predicts. **No account data, and critically, no "Couldn't find this account" string either — so I cannot say the account exists OR that it doesn't.** Socialblade 403'd. SERP returned nothing. **Status: unknown. Do not schedule TikTok cuts against an unverified surface.**

### X — @altdotego ⛔ UNVERIFIED

`https://x.com/altdotego` returned **HTTP 402 Payment Required** *(native WebFetch, 2026-07-30)* — the standard X paywall, identical to the block logged on 2026-05-20. Existence not determinable. **Status: unknown.**

### Reddit — u/altdotego ⛔ UNVERIFIED

Refused at the tool layer ("unable to fetch from www.reddit.com"). Consistent with the total Reddit blackout logged on 07-28 across five separate routes. **Status: unknown**, and separately, the karma floor question that gates any r/SideProject or r/getdisciplined post is completely unanswerable from outside.

**Cross-platform summary:** Kenneth's confirmation unblocked **Instagram only**. The fleet has been treating "the handle" as a single unlock; it is four separate unlocks and three of them are still shut.

---

## PART 2 — ig-format-spec.md reconciled against the live account

Source file: `areas/alt-ego/ig-format-spec.md`, written by me 2026-07-08 from competitor decode (Rosebud / Cal AI / Status AI / Momo).

### Rules that STILL HOLD at 0 posts / 7 followers

These are platform physics or brand law, not audience-size assumptions. The real baseline strengthens rather than weakens them:

- **Hook ≤9 words, instant at frame 0, hard cut.** Holds — this is scroll mechanics, follower-independent.
- **Hook-first caption above the fold (~110–118 chars).** Holds.
- **No mass-generic tags** (`#motivation`, `#mindset`, `#success`, `#inspiration`). Holds *harder*. At 7 real followers these bury the account against millions instantly.
- **Faceless — no talking-head, no synthetic founder, no selfie.** Holds (brand law, not audience-dependent).
- **Reject list — no gaming/D&D register** ("character sheet", "build sheet", "cheat code"). Holds.
- **Brotherhood language locked to Kenneth's Jul-3 spec** (invite friends / feed / build your score / network — never quest tiers). Holds.
- **Send-first outro** (from the 07-10 mechanism layer). Holds and is now *more* correct than when I wrote it: at 7 followers there is effectively no follower graph, so sends are not merely the best cold-reach lever, they are close to the only one.

### Rules written for a hypothetical account that MUST be revised now

**1. §"IG handle status (as of 2026-07-08)" is obsolete and must be replaced.** It currently reads "The live Alt. Ego IG handle has NOT been confirmed… treat as best current estimate," and carries an ACTION item asking Kenneth to confirm the handle. That paragraph is the artifact that kept the escalation alive. Replace with the baseline table above.

**2. §Outro is STALE and is actively causing batch failures.** The file still mandates save-first single-verb (`"Save this · [action]. Waitlist in bio."`). My own 07-10 brief superseded this with the send-first two-verb outro, and my 07-15 gate brief flagged in *Where I'm uncertain* that the file had never been edited to match. **That prediction has now come true twice.** The 07-14 batch failed on it (5/5 reels) and the 07-15 batch failed on it (4/4 IG cuts) — both because Midas correctly complied with the authoritative file, which is wrong. This is not a Midas error. It is a stale-artifact error and it will recur on every future batch until the file is edited.

**3. §Hashtags is STALE for the same reason.** The file mandates a flat "3–5 tags, 1–2 branded + 2–3 niche." The 07-10 layer replaced this with the **1 tiny + 2 mid + 1 branded ladder**. Never edited in. Same double failure: the 07-14 batch failed it 5/5, the 07-15 batch fails it 4/4.

**4. Nothing in the spec assumes Insights — but the METRIC PLAN does, and that is now a live blocker.** Alt. Ego's north-star is *content reach/week* (`areas/alt-ego/state.md`), and both batches target sends-per-reach and save rate. **Reach and saves are Insights metrics, and Insights require a Business or Creator account.** No category label is displayed on the profile, which leans Personal. If the account is Personal, the north-star metric is unmeasurable from post 1. **Action, and it is cheap and must happen BEFORE the first post: convert @altdotego to a Business or Creator account.** (Sends/DM-shares are hand-counted either way — they are not in Insights — but reach and saves are not.)

**5. The spec has no grid-composition rule, and at 0 posts the grid is now the highest-leverage unwritten thing.** Every rule in the file governs an individual reel. None governs what the *profile* looks like. At 0 posts the first ~9 posts ARE the grid, and the grid is where the follow decision happens after a Reel drives a profile visit. See the reference-account section below — this is what the reference-account step actually resolves.

**6. "Waitlist in bio" is VERIFIED FUNCTIONAL — with one gap.** The link resolves to a genuine live waitlist ("Request access to be among the first to enter the field"). The CTA is honest. **But the bio text itself never says "waitlist"** — it reads "Know yourself. Build yourself. Prove Yourself. Beta launch Summer/Fall 2026." A viewer told "waitlist in bio" arrives at a bio with no waitlist pointer and an unlabelled URL. **Action: add an explicit waitlist line to the bio before the first post.** Small fix, directly on the conversion path, and only discoverable by actually looking at the account.

### Gate status — [chairman 2026-07-08] IG format audit

| Condition | Status |
|---|---|
| **CONDITION 1 — IG handle** | ✅ **CLOSED.** Handle confirmed by Kenneth 2026-07-12 and now **independently verified live by Ferrari 2026-07-30** (page title tag + bio + link-in-bio + grid state). The account exists, is public, and is empty. Nothing further is required to close this. |
| **CONDITION 2 — format spec** | Was already marked CLOSED on 2026-07-08 in `areas/alt-ego/ferrari/queue.md`, and **strictly it remains closed** — the artifact exists. But it is closed on a **stale artifact** that has now caused two consecutive batch failures. It should be **re-opened as an edit task**, not treated as satisfied. |
| **CONDITION 3 — web tools** | ✅ CONFIRMED (bugatti smoke test 07-08; re-confirmed by this run's successful live ingest). |

**What still blocks the lane — and none of it is the gate:**
1. **`ig-format-spec.md` has not been edited** to fold in the 07-10 mechanism layer (outro + hashtags). This is the single highest-leverage fix available and it is a text edit. Until it lands, every batch fails identically.
2. **Three of four non-IG surfaces are unverified or absent** (YouTube confirmed absent; TikTok/X/Reddit unknown).
3. **The copy-register decision is open** — aspirational → unflinching (my 07-28 recommendation, Maybach-endorsed, Kenneth's call). Midas drafted all five 07-28 cuts in the unflinching register on the strength of a recommendation that has not been ratified. If Kenneth calls the other way, that is a rewrite of five cuts, not a patch.
4. **The Midas→Pagani handoff is broken, and it is worse than "pagani is dark."** Both batches exist only as markdown briefs — **no specs, no queue entries, no production packages exist for either** (full-repo sweep, this run; `queue/midas-pagani/` is empty of content). Pagani was never given the work. Clearing cuts does not render them, and neither does waking pagani; the missing step is brief→spec conversion. See Part 3.

### The reference-account step — PROPOSED from the fleet's own decodes, not escalated to Kenneth

Kenneth's second clause was *"review the notes that the marketing agents have on the startups they're following."* Here is what the corpus actually contains, and the honest filter is brutal: **of five candidate accounts, only ONE has ever had its Instagram grid actually observed.**

| Account | Handle | Grid observed? | Evidence |
|---|---|---|---|
| **Finch** | **@finchcare** | ✅ **YES** | Native WebFetch ×2 (07-28): 498K followers, 2,157 posts, **static illustrated meme-cards + carousels**, pastel palette, hand-drawn cartoon birds, **bold text overlay on every post**, brand voice, **no product screens, no faces, no in-image CTA**, 0 following |
| Rosebud | @joinrosebud | ❌ No | Counts only — ~9.9K followers, ~301 posts (SERP scraper, 06-20). Register inferred from one TikTok caption. Native IG fetch returned header chrome. **Grid never seen** |
| Momo | @getmomoselfcare | ❌ No | Existence + display name only (06-26). Brief states explicitly: bio, post count, captions **"none recoverable without a clipping"** |
| Status AI | — | ❌ **N/A** | **No owned IG exists.** `@status.ai` is a Brazilian WhatsApp-status account with 40 followers — explicitly NOT the company (06-15). Disqualified |
| Habitica | — | ❌ **No brief exists** | See the phantom-brief flag below. The surviving Habitica material describes the **product HUD**, not an IG grid |

⚠️ **Phantom-brief flag (reporting honestly rather than papering over it):** `areas/alt-ego/ferrari/queue.md` line 28 records "Habitica — DECODED 2026-07-06 → 2026-07-06-habitica-cross-platform," and my dispatch named that file. **It does not exist** — not in `JARVIS/wiki/raw/agents/ferrari/`, not in the repo-root mis-file path, nowhere in the repo. The only Habitica artifact that survives is bugatti's `2026-07-11-habitica-full-deep-map.md`. This is the third phantom in this queue (line 30 documents a prior correction, and the 07-11 bugatti entry documents another), and it is consistent with the 2026-07-28 restore that wiped gitignored files. The Habitica decode content survives **only as the queue.md summary line** — usable, but it is a queue annotation, not a brief, and I am tagging it as such rather than citing a file I cannot open.

#### Recommendation: **Finch (@finchcare) — on GRID ARCHITECTURE ONLY**

Argued in terms of the grid, as asked:

1. **It is the only observed grid, so it is the only one I can argue from.** Recommending Rosebud or Momo here would mean recommending a grid nobody has looked at. I won't do that.
2. **One static text-card per tile is the only grid architecture that reads as intentional at 3 posts.** This is the decisive point at a 0-post baseline. A Reels-thumbnail grid auto-selects mid-motion frames and renders as visual noise until roughly post 30; a template text-card grid reads as a deliberate system from post 1. Alt. Ego has 0 posts and will be judged on its first nine.
3. **Finch proves a text-card grid scales to 498K with zero product footage and zero faces** — across 2,157 posts. Those are precisely the two assets Alt. Ego cannot produce: no users means no testimonials, and the faceless rule forbids the founder. Finch is the only account in the corpus that has solved the grid under Alt. Ego's exact constraints.
4. **Alt. Ego already manufactures the tile and hasn't noticed.** Every batch specs a hook card — `≤9 words, serif, static at frame 0, near-black field, Canva`. That IS a Finch-style tile. It is currently treated as frame 1 of a video and thrown away as a grid asset.

**Where this cuts against the standing default — flagged, as instructed.** Finch's *palette* is the exact inverse of Alt. Ego's premium/cinematic/minimal/dark/faceless direction: pastel, warm, hand-illustrated, cartoon, soft. **I am recommending the grid architecture — one message per tile, template-consistent, no faces, no product screenshots, legible at thumbnail size — and explicitly NOT the palette, the illustration style, or the register.** Alt. Ego's tile is the same structure rendered near-black with serif type.

**The real tension is with video-primary, and it resolves cleanly.** My own agent spec says default every concept to video; a Finch-style grid is static-primary. These only conflict if you confuse the *reach unit* with the *grid unit*. Reels are the reach engine (they reach non-followers via Reels feed and Explore); the grid is what a profile visitor sees *after* a Reel sends them there — which is where the follow decision happens, and at 7 followers every follow matters. **Resolution: keep video-primary for reach, and set the hook card as the custom cover frame on every Reel.** The grid then renders as a coherent text-card wall while every post remains a video. Zero extra production — Midas already builds the card.

**On my own 07-28 register addendum (H1-2026 flipped aspirational→honest):** that is a copy-register question, not a grid question, and my recommendation is unchanged — keep the cinematic production grade, swap the copy register to unflinching. The Finch grid architecture is register-agnostic; the tile is a container. So this recommendation does **not** add a new decision to Kenneth's queue. The register decision is still the one open item, and it is still open.

---

## PART 3 — Format-violation pass on Midas's two unrendered batches

Both batches located in the vault (neither was mis-filed):
- `JARVIS/wiki/raw/agents/midas/2026-07-15-brotherhood-connection-week2-batch.md`
- `JARVIS/wiki/raw/agents/midas/2026-07-28-finch-decode-five-platform-cuts.md`

Audited against THE GATE (my 2026-07-15 brief, §A–G), which fuses the 07-08 spec with the 07-10 mechanism layer, plus this run's live-account reconciliation.

### Batch 1 — 2026-07-15 Brotherhood Week-2 ("BUILT LIKE YOU" hero ×5 + 3 supporting)

| Cut | Platform | A hook | C outro | E tags | Verdict |
|---|---|---|---|---|---|
| Hero "BUILT LIKE YOU" | IG | ✅ 7 words, frame 0 | ❌ `Save this · and find them.` | ❌ 5 tags, 2 branded | **NO-GO → GO after fix** |
| Supporting B "THE ROOM" | IG | ✅ 7 words | ❌ `Save this · then find your House.` | ❌ 2 branded, 1 mid | **NO-GO → GO after fix** |
| Supporting C "THE FIVE" | IG | ✅ 8 words | ❌ `Save this · then pick your five.` | ❌ off-ladder + `#brotherhood` | **NO-GO → GO after fix** |
| Supporting D "THE FEED" | IG | ✅ 6 words | ❌ `Save this · then show up.` | ❌ 2 branded, 1 mid | **NO-GO → GO after fix** |
| Hero cut | TikTok | ✅ comment-bait correct for FYP | n/a | ok | **HELD** — TikTok account unverified |
| Hero cut | YouTube | ✅ title/thumbnail unity, dip-fix correct | n/a | ok | **NO-GO** — channel 404, does not exist |
| Hero cut | X | ✅ quote-built thread | n/a | n/a | **HELD** — X account unverified |
| Hero cut | Reddit | ✅ self.post, soft late disclosure | n/a | n/a | **HELD** — account + karma floor unverified |

**The finding: all four IG cuts fail §C and §E — the identical failure as the 07-14 batch, from the identical cause.** Midas's brief states it obeys "`ig-format-spec.md` … save-bait outro." It complied correctly with the authoritative file. The file is stale. **This is a stale-artifact failure, not a Midas failure, and it is now a confirmed repeat.**

Passing throughout: §A (all hooks instant, ≤9 words), §B (0% enemy-naming vs the ≤40% cap; 4 distinct archetypes vs the ≥3 floor), §D (captions hook-first, above-fold, no research-attribution opener), §F (faceless, no gaming register, leaderboard register actively banned), §G (Pollinations→Colab-LTX, no auto-publish). **The concepts and copy are strong. The defect is purely mechanical.**

**Fix (~30 min, no re-conception):**
1. Rewrite 4 outros to send-first two-verb, save as clause 2. Worked examples:
   - Hero → `Send this to the one you'd build with. Save it for the night you're doing it alone. Waitlist in bio.` (also primes the Brotherhood invite loop — highest-value send in the batch)
   - C "THE FIVE" → `Send this to one of your five. Save it and name the other four. Waitlist in bio.`
2. Apply the ladder to all 4: `#egodevelopment` (tiny) + `#selfdevelopment` + `#knowyourself` (mid) + `#altego` (branded). Drop `#identityintelligence` (second branded) and `#brotherhood` (large generic pool — it fails the mass-tag rule at 7 followers).
3. §B note: Hero and C are already send-*adjacent* (both name relationships), so once the outros carry a send verb the batch clears the ≥1 send-native requirement without a hook rewrite. **Cheaper than the 07-14 fix — no hook surgery needed.**

### Batch 2 — 2026-07-28 "Nobody Saw It" (five platform cuts)

| Cut | Platform | Verdict | Note |
|---|---|---|---|
| CUT 1 | **Instagram** | ✅ **GO** (2 one-line amendments) | **The only cut in either batch that passes the send-first rule.** |
| CUT 2 | TikTok | **HELD** | Format clean (inventory structure, comment-bait, native-feel). Account unverified. |
| CUT 3 | YouTube | **NO-GO** | Format is the strongest YT cut the fleet has produced (chapter turn at the 35–50% dip). **Channel does not exist — 404.** |
| CUT 4 | X | **HELD** | Format clean, no hashtags (correct for X). Account unverified. |
| CUT 5 | Reddit | **HELD** | Format clean, value-first self.post. Account + karma floor unverified. |

**CUT 1 (IG) detail — this is the reference implementation and it should be the first post:**
- §A ✅ `It's always "stay consistent." Never "who's checking."` — 7 words, frame 0, no animated resolve.
- §B ✅ Archetype A accusation→reframe — the send-native default, double-confirmed at 420K and 498K.
- §C ✅ **`Send this · to the one who'd notice.`** — send-first, names a *relationship* not a number. Midas explicitly flagged that this supersedes the stale spec "so it reads as a deliberate call, not drift." **That was the correct call and it is the only reason this batch isn't a repeat of 07-15.**
  - ⚠️ **Amendment 1:** the rule is *two-verb* (send-first, save-second). This outro is send-only. Append a save clause: `Send this · to the one who'd notice. Save it for the week you slip. Waitlist in bio.`
- §D ✅ Above-fold 114 chars, hook-first, no research-attribution opener.
- §E ⚠️ **Amendment 2:** `#altego #identityintelligence #egodevelopment #knowyourself` is 2 branded + 1 tiny + 1 mid. The ladder is 1 branded + 1 tiny + 2 mid. Swap `#identityintelligence` → `#selfdevelopment`.
- §F ✅ Faceless (hands/objects only), explicit anti-pattern gate, no retired phrasing. §G ✅ Pollinations→Colab-LTX, manual-step flagged honestly.
- **Live-account check:** "Waitlist in bio" is verified functional (link resolves to the live waitlist) — *conditional on the bio edit above*, or the CTA lands on a bio that never says "waitlist."

### Tally and handoff

**13 cuts graded: 1 GO now · 4 GO-after-mechanical-fix (all IG) · 2 NO-GO (YouTube — channel confirmed absent) · 6 HELD (TikTok/X/Reddit — account existence unverified, NOT a format defect).**

Note the shape of that result: **only 5 of 13 queued cuts were ever postable**, because both batches were built five-platform against an account that exists on one platform. That is the real cost of the 17-day relay hole, and it is larger than the format defects.

**→ MIDAS** — owns the mechanical pass, ~30 min, no re-conception:
1. 07-15 batch: rewrite 4 IG outros to send-first two-verb; apply the tag ladder to all 4; drop `#brotherhood`.
2. 07-28 CUT 1: append the save clause; swap `#identityintelligence` → `#selfdevelopment`.
3. Do **not** rebuild the TikTok/X/Reddit cuts — they are held on account existence, not quality. Park them intact.
4. Kill the two YouTube cuts from the schedule until a channel exists.
5. **New, from the live baseline:** the batches assume an established feed. There is no account-opening post. Add one — the first tile a visitor sees at 0 posts.

**→ PAGANI** — cleared to render **07-28 CUT 1** as the first Alt. Ego post, plus the four 07-15 IG cuts once Midas's fix lands. Production path unchanged (Pollinations start frames → Colab-LTX animate, manual). **One addition: export the hook card as the Reel custom cover on every cut** — that is what makes the grid cohere from post 1 (see Part 2).

⚠️ **New finding — the batches were never actually handed off, and this reframes the pagani problem.** A full-repo sweep this run (`*spec*.json`, the literal artifact titles, every queue and runtime path) found **zero `spec.json` files, zero queue entries and zero Pagani production packages for either batch.** `queue/midas-pagani/` contains only `.seen.log` and `.watcher.log` — **it has never carried either batch.** `JARVIS/wiki/raw/agents/pagani/` holds exactly one file, from 2026-06-20. The newest reel specs anywhere in the repo are dated 07-12/07-14 and belong to neither batch; the only Brotherhood spec in `areas/reels/` (`altego-your-brotherhood-isn-t-a-group-c99619`, rendered 07-10) is the **pre-Kenneth-correction** proof/ledger framing that the 07-15 batch explicitly demotes — it must not post.

So the read "pagani is 39 days dark with zero renders against two ready batches" is true but misleading: **pagani was never given the work.** Both batches exist only as markdown briefs. The gap is not a dormant agent, it is a missing brief→spec conversion step between Midas and Pagani. **Fixing pagani's dispatch alone will not render anything** — someone has to convert the cleared cuts into specs and put them in `queue/midas-pagani/` first. That is the actual binding constraint on the lane, and it is a different problem from the one the fleet has been escalating.

---

## Decoded patterns

- **Hook:** unchanged and reconfirmed — Archetype A (accusation→reframe→relief) is the default cold-reach hook. At 7 followers with no follower graph, it is close to the only structure that earns non-follower distribution, because it is the only one that engineers a *send* rather than an argument-comment.
- **Loop:** the send IS the product's core action rehearsed outside the product. A viewer who sends a post to "the one who'd notice" has just performed a Brotherhood invite. That alignment is why the send-first rule is strategy, not a CTA preference.
- **Buyer:** unchanged — someone trying to prove they became someone.
- **Cadence read:** none exists. 0 posts. The cadence question is entirely forward-looking, and the Foundation milestone (account + cadence live, "early July" per `areas/alt-ego/state.md`) is **~3 weeks slipped** with the account live but silent the whole time.
- **Metric being optimized:** sends-per-reach (hand-counted). **Blocked on the account-type conversion** — reach and saves need Insights, which need a Business/Creator account.

## Connect to [[alt-ego]]

- **Funnel stage served:** TOP (cold reach) — this run converts a five-week-old blocker into a postable first cut.
- **Loop fed:** acquisition.
- **Metric it should move:** content reach/week (north-star, currently **0** — verified, not estimated, for the first time). First real target: **≥1 send per post, hand-counted, across the first 10 posts.** This is a first-baseline target, not a delta — and now it is a *verified* zero baseline rather than an assumed one.
- **Related entities:** [[alt-ego]], [[finch]], [[rosebud]], [[tomo]], [[status-ai]].
- **Route to `areas/alt-ego/state.md`** (by the dispatching run, not by me): CONDITION 1 closed and independently verified; YouTube channel absent; TikTok/X/Reddit unverified; `ig-format-spec.md` requires the 07-10 edit; account-type conversion required before the first post; bio needs a waitlist line.

## Where I'm uncertain

- **Account type and Insights availability are genuinely unrecoverable from outside**, and one of them gates the north-star metric. The absent category label leans Personal, but that is inference. **Kenneth can answer both in 10 seconds from his phone** — and if it's Personal, converting to Business/Creator before the first post is mandatory or reach and saves are unmeasurable from post 1.
- **The profile photo is unrecoverable.** The fetch returns the CDN URL, not the image. I cannot say whether it is a logo, a wordmark or a photo — which matters, because at 0 posts the profile photo is currently **100% of the account's visual identity.** To close: clip the profile into `queue/clippings/`.
- **TikTok, X and Reddit are unknown, not absent.** I want to be precise: YouTube is *confirmed absent* (404). The other three returned blocks, not negative results. Do not let this brief be read as "the accounts don't exist" — it says they could not be verified. **Cheapest close: Kenneth states in one line which handles he actually created.**
- **Post count rests on the grid's empty-state string, not a numeric counter.** No call returned a numeric post count. `No Posts Yet` is unambiguous, and the zero-SERP-indexing result corroborates it, but I did not see a "0 posts" integer.
- **The 7/5 follower/following counts are a single-source read** (native WebFetch), corroborated across two calls at the same crawl — not two independent sources. At this magnitude a ±2 error changes nothing.
- **The Habitica reference brief does not exist** (phantom queue entry, third in this queue). If a real Habitica IG decode ever lands and shows an observed grid, it could displace Finch as the visual reference — Habitica's evolving-status-artifact HUD is closer to Alt. Ego's product than Finch's meme page is. **My recommendation is bounded by what has actually been observed, and only Finch qualifies.**
- **What would change the recommendation:** if @altdotego turns out to be a Business account with a category deliberately hidden, the Insights blocker evaporates and the metric plan runs unchanged. And if Kenneth wants the grid to lead with product/UI rather than text cards, the Finch architecture is wrong and the reference should be re-picked — but no account in the corpus has an observed product-led grid, so that would require a fresh decode, not a re-read.

---

## Sources

Accessed 2026-07-30. Tiers: **primary** (owned surface), **scraped** (SERP/aggregator), **internal**.

1. **Instagram — @altdotego.** `https://www.instagram.com/altdotego/` (+ `?hl=en`, `/embed`) — native WebFetch ×4. Page `<title>` verbatim, bio verbatim, 7 followers / 5 following, `No Posts Yet` grid state, `www.alt-ego.org` link, no highlights, no category label. Tier: **primary**.
2. **alt-ego.org** — native WebFetch. Live waitlist/landing page; headline and access copy verbatim; **no social links anywhere on the page** (independent corroboration of the bio link destination). Tier: **primary**.
3. **YouTube — youtube.com/@altdotego** — native WebFetch, **HTTP 404**. Tier: **primary (definitive negative)**.
4. **TikTok — tiktok.com/@altdotego** — native WebFetch, "Make Your Day" chrome only. Tier: **blocked**.
5. **X — x.com/altdotego** — native WebFetch, **HTTP 402**. Tier: **blocked**.
6. **Reddit — reddit.com/user/altdotego** — tool-layer refusal. Tier: **blocked**.
7. **Socialblade** — `instagram/user/altdotego`, **HTTP 403**. Tier: **blocked**.
8. **WebSearch ×4** — `"altdotego" instagram`; `site:instagram.com altdotego "Alt. Ego"`; `"altdotego" tiktok OR reddit OR youtube OR twitter`; app-level query. **Zero results for the handle on any platform.** Tier: **scraped (corroborating negative)**.
9. **WebSearch — Tomo** (BusinessWire 2026-06-25 + downstream trade, via SERP): 10,000 paying subscribers in 3.5 months; companion app shipped, unlocks at 20+ texting days/month. Tier: **scraped**.
10. **Internal — `areas/alt-ego/ig-format-spec.md`** (07-08 spec, read in full — the reconciliation target).
11. **Internal — `JARVIS/wiki/raw/agents/ferrari/2026-07-15-ig-format-before-posting-gate.md`** (THE GATE §A–G, the audit instrument) and **`2026-07-10-altego-spec-compliance-fix.md`** (send-first two-verb outro + tag ladder, verbatim).
12. **Internal — `JARVIS/wiki/raw/agents/midas/2026-07-15-brotherhood-connection-week2-batch.md`** and **`2026-07-28-finch-decode-five-platform-cuts.md`** — both read in full; the two audit subjects.
13. **Internal — `JARVIS/wiki/raw/agents/ferrari/2026-07-28-finch-cross-platform-decode.md`** — the only observed-grid reference (@finchcare, native fetch ×2).
14. **Internal — `2026-06-20-alt-ego-8week-launch-engine.md`** (Rosebud @joinrosebud ~9.9K/301, SERP-scraper), **`2026-06-26-momo-first-voyage-cross-platform.md`** (@getmomoselfcare, grid unrecoverable), **`2026-06-15-status-ai-cross-platform.md`** (no owned IG exists).
15. **Internal — `areas/alt-ego/state.md`**, **`areas/alt-ego/ferrari/queue.md`**, **`areas/alt-ego/bugatti/watchlist.md`** — gate conditions, Maybach W31 rollup, Kenneth's verbatim instruction, pagani dark-days.

### Triangulation notes

- **"The handle resolves" (LOAD-BEARING):** rests on the server-rendered page `<title>` tag — `Alt. Ego (@altdotego) • Instagram photos and videos` — recovered by native fetch, plus a bio that matches Alt. Ego's three worlds verbatim (content the fetch could not have inferred from my prompt, which never contained it), plus a link-in-bio that independently resolves to Alt. Ego's real waitlist domain. **Three mutually reinforcing signals. Confidence: high.**
- **"0 posts" (LOAD-BEARING):** the grid's `No Posts Yet` empty state, corroborated by zero Google indexing across four query angles. No numeric counter was returned. **Confidence: high on the fact, flagged on the instrument.**
- **"YouTube does not exist" (LOAD-BEARING):** single-source (HTTP 404), but a 404 is a definitive server response rather than a wall — distinct in kind from the 402/chrome blocks on X and TikTok. **Confidence: high.**
- **Account type:** **inference only**, from the absence of a category label. Explicitly NOT reported as observed.
- **Rejected outright:** every SERP result for adjacent handles (`@altego_music` 2M, `@altego_uk` 6,480, `@alter.egoofficial` 17K, `@altdoo` 43). **None is Alt. Ego.** Flagging because these are exactly the numbers that get laundered into a deck as "our account."
