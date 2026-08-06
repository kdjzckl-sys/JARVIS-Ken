---
agent: ferrari
query: Close the deferred half of the [chairman 2026-07-08] IG format-audit gate — re-ingest @altdotego across five platforms, fix the stale ig-format-spec.md, refresh the reference list, and re-grade the 6 cuts held on account existence.
date: 2026-08-06
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: "@altdotego 7-day delta re-ingest + ig-format-spec.md stale-artifact repair (the fix, not another diagnosis) + re-grade of the 6 HELD cuts"
top_finding: "THE STALE ARTIFACT IS FIXED — ig-format-spec.md is edited (+173/-22), which is the first time in four runs this lane produced a repair instead of another diagnosis of the same defect. On the account: ZERO DELTA in 7 days — 0 posts, 7 followers, 5 following, identical bio, no category label, YouTube still 404, TikTok/X/Reddit still blocked. Nothing moved, and that IS the finding: the account has now been live and silent for 25+ days. AND I HAVE TO REFUSE THE PREMISE OF TASK 4 — the dispatch says 'the account is confirmed real, so that hold condition is gone,' but the 6 HELD cuts are TikTok/X/Reddit cuts and those three surfaces are STILL unverified as of today. Confirming Instagram unlocks Instagram. 5 of 6 stay HELD on the identical unresolved condition; I graded their format anyway so they are one-line-ready the moment Kenneth names the handles."
ingest_diagnostic:
  successful_live: [instagram]
  blocked_with_workaround: []
  fully_blocked: [tiktok, x, reddit]
  notes: "Instagram native WebFetch returned usable profile metadata on 2 independent calls (title tag, bio, 7/5 counts, link-in-bio, absent category label) — reproducing the 07-30 finding that profile-level metadata is reachable on a 0-post account while post-level is walled. YouTube @altdotego returned HTTP 404 again (definitive absence, not a block). TikTok returned 'Make Your Day' chrome only; X returned HTTP 402; Reddit refused at the tool layer — all three identical to 07-30 and to 05-20. Socialblade 403'd again. WebSearch for the handle returned zero relevant results for the third consecutive run. alt-ego.org fetched live as independent corroboration. Reference-list delta ran on a 3-day window (full 90-day sweep was 08-03), and recovered ONE genuinely new instrument: a dated weekly report carrying post-level engagement numbers — the exact data class every prior run logged as NOT RECOVERED."
---

# IG Format Gate — Closeout: the artifact is fixed, the account has not moved

## TL;DR

**The stale artifact is repaired.** `areas/alt-ego/ig-format-spec.md` now carries the send-first outro, the 6-archetype hook taxonomy, the tag ladder, and the grid-architecture decision (+173/-22 lines). That defect had been correctly diagnosed three times and fixed zero times; it will not fail a fourth batch.

**The account has not moved in 7 days** — 0 posts, 7/5, identical bio, no category label. And **the premise of the re-grade task is wrong**: the 6 HELD cuts are TikTok/X/Reddit, all three of which are *still* unverified today. Instagram being real unlocks Instagram only.

---

## Reference list (refreshed this run)

The full 90-day sweep ran **3 days ago** (08-03, the largest cull the list has taken — 11 dropped, 9 added). Re-running it today would be theater, so this is a **delta check on a 3-day window**, and I am saying so rather than dressing it up as a sweep.

- **Still on (carried forward from 08-03, unchanged):** Tomo, Anthropic, Duolingo, Fanvue × OpenArt, Granola (watchlist only), Order of Man / Iron Council, Hamza Ahmed / Adonis, MANDEM, GMHGM, The Stronger Human Movement, Google Health Coach (threat — bugatti's), Forfeit, Habit Doom, The Great Lock In.
- **Dropped:** none. **The 08-03 cull decisions are carried forward intact and I explicitly did not resurrect anything.** That matters this run, because the one new artifact I found (below) is *about* the dev-tool tier that was culled — and I am adding the instrument, not the companies.
- **Added (1) — an instrument, not a company:**
  - **Lightreel weekly AI-tool marketing report** — window **2026-07-25 → 08-01**, dated and in-window *(primary fetch, 2026-08-06)*. **Why this is the most valuable add in weeks: it carries post-level view-and-like-rate numbers, which is the exact data class every Ferrari run since 06-15 has logged as NOT RECOVERED.** Every prior brief could say "no hook has produced scale" but never "this hook produced this number." This closes that gap for one lane.
- **Explicitly NOT added:** Replit (25.4M views), Lovable (335.6K / 3.5%), Claude Code (249.9K / 5.3%), Notion, Perplexity, Wispr Flow. **These are the dev/prosumer tier culled wholesale on 08-03 as structurally out of Alt. Ego's lane, and one run's worth of good numbers is not a reason to un-cull them.** I am reading their *mechanics*, not re-adding them as references.

### The one decoded pattern worth carrying, and it cuts against instinct

From the Lightreel numbers, the **like-rate inverts against view count**:

| Post | Views | Like rate |
|---|---|---|
| Notion — branded case study | 20.9K | **1.1%** |
| Notion — organic | 10.4K | **7.7%** |
| Wispr Flow — live demo | 10.0K | **8.9%** |
| Lovable — creator skit | 335.6K | 3.5% |

**The branded post got 2× the views and one-seventh the engagement rate of the organic one from the same company.** For an account at 7 followers with no paid budget, the readable lesson is that *polish is not the lever* — the report's own words for Replit are that "organic outcome-specific demos outperformed polished aesthetic posts." That sits in genuine tension with Alt. Ego's premium/cinematic default, and I am flagging the tension rather than resolving it, because the sample is one week of one lane and Alt. Ego's faceless constraint rules out the demo format entirely.

⚠️ **Lineage caveat:** these are a single vendor's self-published weekly report. Sourced and dated, but single-source and commercially motivated. Do not put these numbers in a deck.

---

## Live ingest — the 7-day delta

**Headline: nothing moved. Every recoverable field is byte-identical to 07-30.**

### Instagram — @altdotego ✅ LIVE, VERIFIED, STILL EMPTY

| Field | 2026-07-30 | 2026-08-06 | Delta |
|---|---|---|---|
| Handle resolves | YES (title tag) | **YES** — `Alt. Ego (@altdotego) • Instagram photos and videos` | **none** |
| Posts | 0 | **0** (no posts rendered on either call) | **none** |
| Followers | 7 | **7** | **none** |
| Following | 5 | **5** | **none** |
| Bio | `Know yourself. Build yourself. Prove Yourself. Beta launch Summer/Fall 2026` | **identical, verbatim** | **none** |
| Link in bio | www.alt-ego.org | **www.alt-ego.org** | **none** |
| Category label | None | **None** | **none** |
| Highlights | None | **None** | **none** |
| Account type | Unrecoverable (leans Personal) | **Still unrecoverable. Still leans Personal — no category label on either call** | **none** |

*(native WebFetch ×2, 2026-08-06)*

**One instrument-level difference, and it is NOT a delta:** the 07-30 run recovered the grid's `No Posts Yet` empty-state string; today's calls returned no posts but also did not surface that string. **That is extraction variance between crawls, not a change in the account** — both runs agree zero posts rendered. I am flagging it because it would be easy to misread as "the grid changed," and it did not.

**Corroborating negative, third consecutive run:** WebSearch for the handle across all platforms returned **zero** relevant results *(2026-08-06)*. Consistent with a 0-post account and independently corroborating the empty baseline.

### YouTube Shorts — @altdotego ❌ STILL DOES NOT EXIST
**HTTP 404** again *(native WebFetch, 2026-08-06)*. Definitive, unchanged. No channel was created in the 7 days since this was first escalated.

### TikTok — @altdotego ⛔ STILL UNVERIFIED
"Make Your Day" chrome only. **No account data and no "Couldn't find this account" string** — so existence remains genuinely undetermined, exactly as on 07-30. Socialblade 403'd.

### X — @altdotego ⛔ STILL UNVERIFIED
**HTTP 402 Payment Required.** Identical to 07-30 and to the block first logged 2026-05-20.

### Reddit — u/altdotego ⛔ STILL UNVERIFIED
Refused at the tool layer. **Fourth consecutive run of total Reddit blackout.** The karma-floor question that gates any r/SideProject post remains unanswerable from outside.

### alt-ego.org — one ambiguous read, flagged honestly
Today's fetch returned headline copy **"A Universe of Becoming"** plus CTAs **"Begin the Reveal"** and **"Enter the Worlds"** — strings the 07-30 fetch did not report, alongside the same "Know yourself. Build yourself. Prove yourself with others." headline and identical waitlist copy. **I cannot distinguish a site change from a fuller extraction on this crawl**, and I will not claim the site was updated. Unchanged and confirmed: **no social links anywhere on the page** — the site still does not point at the IG account, which is a free acquisition path sitting unused.

### The finding in the delta

Zero movement across every field. Combined with the 07-30 baseline, **@altdotego has now been live, correctly configured, publicly resolving, and completely silent for the entire observation period.** The Foundation milestone in `areas/alt-ego/state.md` (account + cadence live, "early July") is now **~5 weeks slipped**, and the slip is no longer explained by the format gate — as of this run the format gate is closed and the spec is correct. **The binding constraint has moved from "the spec is wrong" to "nobody has posted."**

---

## The load-bearing item — ig-format-spec.md is FIXED

`areas/alt-ego/ig-format-spec.md`, edited **2026-08-06**. **+173 / −22 lines** *(git diff --stat)*. This file had not been touched since 2026-07-08 and was the single confirmed cause of two consecutive batch failures.

### Before → After

| # | Section | BEFORE (07-08) | AFTER (08-06) |
|---|---|---|---|
| **1** | **Outro** | `"Save this · [one-word action]. Waitlist in bio."` Save-first, single verb. Rationale: "IG rewards saves over follows at new-account scale." | **`Send this to the [specific person] who [tension]. Save it for [moment]. Waitlist in bio.`** Send-first, **two-verb**. Mosseri Jan-2025 sends-per-reach mechanism written in. **Two hard constraints added:** the send clause must name a **RELATIONSHIP, not a number** ("share with 5 friends" is engagement-bait and gets suppressed); the save clause is the fallback, never the lead. Old rule **retained as a marked DEAD RULE** in a collapsed block so nobody re-derives it. |
| **2** | **Hashtags** | "3–5 tags. Mix: 1–2 branded + 2–3 niche." Flat set, no structure. | **The LADDER — exactly 4 tags: 1 tiny + 2 mid + 1 branded.** Table with slot/count/purpose. Canonical default set written out. Mechanism explained (a tag is now a retrieval signal, not a feed — win a small pool, get promoted). **Exactly ONE branded tag** — `#identityintelligence` named as the one to drop. **`#brotherhood` explicitly banned** as a large generic pool despite being on-theme. Note that specific corpus sizes are unrecoverable and must not be fabricated. |
| **3** | **Hook taxonomy** | **DID NOT EXIST.** The spec constrained hook length (≤9 words) and timing (frame 0) but said nothing about structure. | **New section — the 6 archetypes (A–F)** as a table with pattern + signal driven. Load-bearing read written in: **sends come almost exclusively from Archetype A** (accusation→reframe), the only archetype implying a relationship. **Three standing batch quotas added:** ≥1 send-native hook per batch (non-negotiable), ≤40% enemy-naming (E), ≥3 distinct archetypes. Records the 07-10 audit finding that **9 of 18 hooks were E and 0 of 18 were send-native.** |
| **4** | **Grid architecture** | **DID NOT EXIST.** Every rule governed an individual reel; none governed the profile. | **New section — Finch (@finchcare) STRUCTURE ONLY.** One static text-card per tile, template-consistent, no faces, no product screens, no in-image CTA. **Hook card doubles as each Reel's custom cover** (zero extra production — it is already frame 0). **Palette explicitly REJECTED** in a ⛔ block: Finch is pastel/warm/cartoon; **Alt. Ego's dark/cinematic/premium/minimal/serif/faceless default stands.** Video-primary tension resolved in writing (Reels = reach unit, grid = conversion unit). |
| **5** | **"IG handle status (as of 2026-07-08)"** | *"The live Alt. Ego IG handle has NOT been confirmed… treat as best current estimate."* Plus an **ACTION (Kenneth): confirm the handle.** **This paragraph is the artifact that kept a five-week escalation alive after Kenneth had already answered.** | **Deleted and replaced** with the verified baseline table (@altdotego, real/public/0 posts/7/5, bio verbatim, link confirmed), plus an explicit warning that **other platforms are NOT unlocked by this** (YouTube 404 = absent; TikTok/X/Reddit = unverified ≠ absent), plus the **two open 1-minute Kenneth actions** that gate post 1. |
| **6** | **Provenance / changelog** | "Last updated: 2026-07-08." No changelog. Nothing recorded *why* a rule existed, so a superseded rule was indistinguishable from a current one. | **Changelog section added**, naming the 07-10 / 07-28 / 07-30 briefs as inputs and recording the **cause** of this edit: the file went unedited for 29 days, Midas complied with it correctly, and both batches failed. **Explicitly logged as a stale-artifact failure, not an execution failure.** |

### Why this run's fix should hold where three prior diagnoses didn't

The failure mode was never that anyone misunderstood the rule — the 07-10, 07-15 and 07-30 briefs all state it correctly. **The failure was that the correct rule lived in briefs and the wrong rule lived in the file Midas actually reads.** Two things in this edit are designed to stop the recurrence specifically:

1. **The dead rule is retained and labelled**, not silently deleted. A deleted rule can be re-derived by the next agent reasoning from first principles about saves; a rule marked *"superseded, caused these two batch failures, do not use"* cannot.
2. **The changelog records causation.** The file now explains why each rule exists, so a future reader can tell a current rule from a stale one — the exact distinction that was impossible on 07-30.

**Residual risk, stated plainly:** this fix is only as good as Midas's next batch. It is verified as a text edit, not as a behavior change. **The falsifier is cheap and it is the next batch** — if the next Midas IG cuts still ship save-first outros, the problem was never the file and the whole four-run diagnosis is wrong.

---

## Re-grade of the 6 HELD cuts — and I am refusing the premise

The dispatch says: *"the account is confirmed real, so that hold condition is gone."*

**That is wrong, and it is the exact conflation my own 07-30 brief warned about.** The 6 HELD cuts are **3 TikTok, 2 X, 1 Reddit** — and **all three of those surfaces returned blocks again today.** Confirming Instagram unlocks Instagram. It is four separate unlocks and three of them are still shut. Grading these GO on the strength of an Instagram verification would put content on the schedule for accounts nobody has shown to exist.

So I am splitting each grade into two axes — **format** (which I can fully judge, and which is what the fix is for) and **surface** (which is still blocked). The format grade makes each cut one-line-ready the moment Kenneth names the handles.

| # | Cut | Platform | Format grade | Surface | Verdict | Specific fix line |
|---|---|---|---|---|---|---|
| 1 | 07-15 Hero "BUILT LIKE YOU" | TikTok | **GO-on-format** | ⛔ unverified | **HELD** | None. Comment-bait construction is correct for FYP; TikTok has no tag ladder and no send-first rule, so the two spec fixes do not apply. Post as-is when the handle is confirmed. |
| 2 | 07-15 Hero | X | **GO-after-fix** | ⛔ unverified | **HELD** | Quote-built thread is sound. **Fix: strip any hashtags** — X hashtags suppress reach; the ladder is IG-only and must not be carried across. |
| 3 | 07-15 Hero | Reddit | **GO-after-fix** | ⛔ unverified + karma floor unknown | **HELD** | Self.post with soft late disclosure is the right frame. **Fix: remove the "Waitlist in bio" outro entirely** — it reads as promo and gets removed in most subs. Replace with a value-first close and no link in-body. |
| 4 | 07-28 CUT 2 "Nobody Saw It" | TikTok | **GO-on-format** | ⛔ unverified | **HELD** | None. Inventory structure + native feel + comment-bait all correct. The strongest non-IG cut in either batch. |
| 5 | 07-28 CUT 4 | X | **GO-on-format** | ⛔ unverified | **HELD** | None — already carries no hashtags, which is correct for X. Clean. |
| 6 | 07-28 CUT 5 | Reddit | **GO-on-format** | ⛔ unverified + karma floor unknown | **HELD** | None on format — value-first self.post is right. **But the karma floor is a real gate independent of format:** a new low-karma account gets auto-filtered in most target subs regardless of how good the post is. |

**Result: 0 of 6 flip to GO. 4 are format-clean, 2 need a one-line fix. All 6 remain surface-blocked.**

**What actually unblocks these — and it is not another Ferrari run.** Kenneth states in one line which handles he created on TikTok, X and Reddit. That is a 30-second answer that no amount of live-ingest can substitute for, because all three platforms block existence-checking from outside. **The last time this lane waited on a one-line answer from Kenneth, the answer sat unread in `runtime/agent-replies/` for 17 days while the Chairman escalated a closed question five weeks running.** Do not let that recur — this needs to be asked in the daily brief, not queued to an agent.

### Also unchanged from 07-30, and worth restating

The **2 YouTube cuts remain NO-GO** — the channel 404s again today. Not a format defect; there is no surface. **Kill them from the schedule** rather than carrying them as pending work for a third run.

---

## Decoded patterns

- **Hook:** unchanged and now *written into the spec* rather than living only in briefs — Archetype A (accusation → reframe → relief) is the default cold-reach hook, because at 7 followers there is effectively no follower graph and the send is the only signal that reaches strangers.
- **Loop:** the send IS the product's core action rehearsed outside the product. A viewer who sends a reel to "the one you'd build with" has performed a Brotherhood invite and hand-picked a pre-qualified lead. This is why send-first is strategy, not CTA preference.
- **Buyer:** unchanged — someone trying to prove they became someone.
- **Cadence read:** **still none. 0 posts, 25+ days live.** The cadence question remains entirely forward-looking, and this is now the lane's binding constraint.
- **Metric being optimized:** sends-per-reach (hand-counted). **Still blocked on the account-type conversion** — reach and saves are Insights-only, and no category label appeared on either call today.

## Connect to [[alt-ego]]

- **Funnel stage served:** TOP (cold reach).
- **Loop fed:** acquisition — and via the Brotherhood send construction, the product growth loop.
- **Metric it should move:** content reach/week (north-star, **verified 0**). First real target unchanged: **≥1 hand-counted send per post across the first 10 posts.**
- **Gate status — [chairman 2026-07-08] IG format audit: ALL THREE CONDITIONS NOW CLOSED.** C1 (handle) closed 07-30, re-verified today. C2 (format spec) **was closed on a stale artifact; the artifact is now repaired, so C2 is closed on substance for the first time.** C3 (web tools) confirmed. **Recommend the gate be retired from the ferrari queue** — it has been open 29 days and everything remaining is Kenneth-action or Midas/Pagani execution, not analysis.
- **Route to `areas/alt-ego/state.md`** (by the dispatching run, not by me): spec repaired +173/−22; account zero-delta over 7 days and ~5 weeks silent; gate closeable; the binding constraint is now the Midas→Pagani brief→spec conversion and Kenneth's two 1-minute account actions.
- **Related entities:** [[alt-ego]], [[finch]], [[tomo]].

## Where I'm uncertain

- **The fix is verified as a text edit, not as a behavior change.** I changed the file Midas reads; I did not observe Midas read it. **Falsifier: the next IG batch.** If save-first outros still ship, the four-run diagnosis was wrong.
- **Account type is still unrecoverable and it still gates the north-star metric.** Two runs, four calls, no category label — which *leans* Personal but is inference, not observation. Kenneth answers this in 10 seconds from his phone.
- **TikTok, X and Reddit are unknown, not absent.** Repeating this deliberately because the dispatch already read the Instagram confirmation as a general unlock once. YouTube is *confirmed absent* (404, twice). The other three returned blocks.
- **The alt-ego.org copy difference is ambiguous** — I cannot separate a site edit from a fuller crawl, and I did not claim the site changed.
- **The Lightreel numbers are single-source and vendor-published.** Directionally useful, not citable.
- **The polish-vs-organic tension is unresolved.** One week of data from an out-of-lane tier suggests polish underperforms; Alt. Ego's whole visual identity is premium/cinematic. I am not recommending a change off this evidence — but if the first 10 posts underperform, this is the first variable to test, and it is cheaper to test than the register question.
- **What would change the recommendation:** if Kenneth confirms TikTok/X/Reddit handles, 4 of the 6 HELD cuts go live immediately with no work. If he confirms they don't exist, kill 6 cuts and stop building five-platform batches against a one-platform account — which has now cost two batches.

---

## Sources

Accessed 2026-08-06. Tiers: **primary** (owned surface), **scraped**, **internal**.

1. **Instagram — @altdotego** — native WebFetch ×2 (`/altdotego/`, `?hl=en`). Title tag verbatim, bio verbatim, 7/5, no category label, link-in-bio. Tier: **primary**.
2. **alt-ego.org** — native WebFetch. Headline + waitlist copy; **no social links**. Tier: **primary**.
3. **YouTube — youtube.com/@altdotego** — native WebFetch, **HTTP 404**. Tier: **primary (definitive negative)**.
4. **TikTok — tiktok.com/@altdotego** — "Make Your Day" chrome only. Tier: **blocked**.
5. **X — x.com/altdotego** — **HTTP 402**. Tier: **blocked**.
6. **Reddit — reddit.com/user/altdotego** — tool-layer refusal. Tier: **blocked**.
7. **Socialblade** — instagram/user/altdotego, **HTTP 403**. Tier: **blocked**.
8. **WebSearch** — `"altdotego" instagram OR tiktok OR reddit OR youtube` — zero relevant results, third consecutive run. Tier: **scraped (corroborating negative)**.
9. **Lightreel, "AI Prosumer Tool Marketing — August 2026 Weekly Report"** — `lightreel.ai/blogs/ai-prosumer-tools-on-tiktok`, native WebFetch. Window 2026-07-25 → 08-01. Post-level views + like rates. Tier: **scraped, single-source, vendor-published**.
10. **WebSearch ×2** — consumer-AI campaign + accountability-app launch queries, August 2026. Surfaced the Lightreel report and a Kalshi Veo-3 ad datapoint (AI-made 30s NBA Finals spot, ~$2,000 / 3 days / 20M impressions — **noted, not added**; out of lane, but a real datapoint for the free-video-stack thesis). Tier: **scraped**.
11. **Internal —** `areas/alt-ego/ig-format-spec.md` (the repair target, read in full pre-edit), `2026-07-10-altego-spec-compliance-fix.md` (the mechanism layer folded in — see naming note below), `2026-07-30-altdotego-owned-account-baseline.md` (the delta baseline), `2026-07-28-finch-cross-platform-decode.md` (observed grid), `2026-08-03-mens-brotherhood-lane-decode.md` (carried-forward reference list), `areas/alt-ego/ferrari/queue.md`.

### Notes on lineage

- ⚠️ **Filename correction:** the dispatch named `2026-07-10-altego-reel-reach-mechanism-decode.md`. **That file does not exist.** The 07-10 mechanism layer actually lives in **`2026-07-10-altego-spec-compliance-fix.md`** (its H1 is "Alt. Ego IG Reel Reach Mechanism"). I read the real file and folded in its actual contents. **This is the fourth phantom filename in this queue's history** — the pattern is that a brief's *title* gets logged as its *filename*. Worth a one-line convention fix somewhere: log the path, not the title.
- **"Nothing moved" (LOAD-BEARING):** rests on field-by-field comparison of two native fetches today against four native fetches on 07-30, all agreeing, plus a third consecutive zero-result SERP sweep. **Confidence: high.** The only instrument-level difference (`No Posts Yet` string absent today) is flagged as crawl variance, not treated as a delta.
- **The spec repair** is verifiable independently of this brief: `git diff areas/alt-ego/ig-format-spec.md`.
- **Write path:** `JARVIS/wiki/raw/agents/ferrari/` — **guard.ps1 did NOT block this run.** The brief landed at the Obsidian-visible path as instructed, not in `areas/`.
