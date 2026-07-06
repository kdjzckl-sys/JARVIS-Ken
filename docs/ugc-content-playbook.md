# UGC Content Playbook — Auctus & Alt. Ego

**What this is:** a repeatable system that turns content from guessing into a testable science — profile the product, decode what already works, generate at volume with psychology-loaded prompts, test cheaply, scale the winners. Originally synthesized from five reels; **widened 2026-07-05** to the top-~100 AI-content-stack posts/reels (two research sweeps, ~100+ pieces/tools across IG/TikTok/YT/X/LinkedIn) — this added Stage 0 (AI-native formats), anchor-atomization, and the build-in-public pillar. Mapped onto the agents and free stack you already run.

**Owner:** Aston (Auctus) / Ferrari → Midas → Pagani (Alt. Ego). Prompts are compressed per `jarvis-voice/prompt-optimizer` — copy-paste ready, minimal tokens, intent intact.

---

## 0. The two lanes (read before anything)

The reels blur two things that must stay separate:

| Lane | What | Aesthetic | Tool | Cost | Rule |
|---|---|---|---|---|---|
| **A — Organic feed** | Your daily reels/carousels | Dark, cinematic, **faceless** | Pollinations + Colab-LTX (free stack) | $0 | No synthetic *founder*; premium only |
| **B — UGC-avatar ad tests** | Paid-ad + hook-testing creative | AI presenter talking-head (**not Kenneth**) | makeugc.ai Nova 2.0 | ~$1/video | Ad creative only; never the organic grid |

A UGC avatar is a stock AI presenter — it does **not** impersonate you, so it passes the "no synthetic founder" gate. But it is not cinematic, so it does not go on the organic feed. Lane B exists to find winning **angles/hooks cheaply**, then the proven hook graduates into Lane A cinematic content or into a paid ad. Keep them separate or you dilute the brand.

**Where each business leans (Kenneth's call, 2026-07-01):**
- **Auctus — Lane A only. No avatar UGC.** B2B ops is a high-consideration sale to a skeptical broker-owner; an AI talking-head reads as low-trust and cheapens the offer. Auctus stays founder-authority + cinematic + case-study/ROI content on LinkedIn/IG. **2026 sweep additions:** (1) primary pillar is **build-in-public / system-as-content** (§4a) — proof beats polish for this buyer; (2) shift format weight to **LinkedIn document/carousels** — highest-ER B2B format (~6.6%) — built on a **Problem→Solution→Result** frame; (3) **kill the AI-pattern tell** — recognizable AI writing gets ~**47% less organic reach** (Aston drafts the research/first pass, Kenneth's real numbers + voice go on top, always); (4) post from **Kenneth's personal profile, not an Auctus company page** — founder profiles out-reach company pages **5–10x**; (5) optimize LinkedIn text for **dwell time** (short lines, curiosity fold, one idea per line), keep external **links in the first comment** not the body.
- **Alt. Ego — Lane B is on (makeugc.ai).** Consumer-app UGC-avatar ads are the dominant paid format for exactly this buyer, so use them for **paid-ad hook-testing** — but never on the organic grid, and **test avatar creative *against* cinematic ad creative** rather than assuming it wins (a cheesy avatar can still nick the premium positioning).

---

## 1. The operating system

Six stages (a Stage 0 was added in the 2026-07-05 rewrite — see §1a). Every piece of content flows through them:

```
0. AI-NATIVE  → formats only possible with AI     — top-of-funnel novelty, faceless (§1a)
1. PROFILE    → Advanced Context Profile (JSON)    — strategic alignment, once per brand
2. DECODE     → Apify + Gemini competitor teardown — what already works, refreshed weekly
3. GENERATE   → capture 1 anchor → atomize into 20 — psychology baked in, daily (§4)
4. TEST       → $1 avatar variants + organic A/B   — cheap volume, emotion brackets
5. SCALE      → winning angle → cinematic/paid      — double down on data, kill losers
```

The point (nextbysophie): you can now test **any avatar × any environment × any script** to find winning angles for a dollar. The point (olivermerrick): AI doesn't replace strategy, it makes good strategy faster. Both are true — Stage 1 is the strategy, Stages 3–5 are the speed.

**What the top-~100 sweep changed (2026-07-05):** the genre moved past "AI-assisted polished content." Three shifts are now baked into the stages above — (a) a **Stage 0 AI-native lane** for content that's *only possible with AI* and out-scrolls polished content; (b) Stage 3 flipped from "prompt 30 posts" to **capture 1 founder anchor → AI-atomize into 20 hook-first clips** (this *strengthens* the voice gate — the anchor is real Kenneth); (c) the **meta-format** — "watch me build the machine" — now out-performs the machine's output, and becomes Auctus's primary pillar (§4a).

---

## 1a. Stage 0 — the AI-native format lane (new, 2026-07-05)

The rest of this playbook optimizes AI to make *normal* content faster. Stage 0 is the opposite: content that **couldn't exist without AI**, which the algorithm rewards *because* it's novel/uncanny. It's pure top-of-funnel, 100% faceless/generatable on the free stack, and it passes every gate (no founder, no talking-head). Three sub-formats, each with the Alt. Ego cinematic inversion (Auctus generally skips Stage 0 — its lever is §4a proof, not novelty):

1. **Impossible-reveal** *(vs the food-ASMR gimmick).* One uncanny sensory action + one satisfying payoff — but cinematic and on-brand: a shattering mask, a forming statue, an identity-object assembling. The weirdness *is* the hook; no narration. Free-stack build: Pollinations/FLUX start frame → Colab-LTX motion. (Note: sound-on impossible-ASMR wants native audio — a documented gap, §marketing-stack; the silent cinematic version still works.)
2. **One-prompt self-transformation growth loop** *(the Nano-Banana pattern, inverted).* Ship a single prompt whose output people want to post **of themselves** — "drop your answers → meet your higher-self archetype avatar." The shareable artifact recruits the next user and the waitlist. **The artifact is the ad**, not the post. This is a growth loop disguised as a trend — the highest-leverage Stage-0 play for Alt. Ego.
3. **Consistent-character faceless host.** A recurring archetype "guide" character across the grid — cinematic, faceless, on-brand, and now technically near-trivial. Free-stack caveat: true multi-image character consistency is a noted gap; approximate with a locked prompt + fixed seed until/unless a paid image path is ever scoped.

**Rule:** Stage 0 pieces still take the Stage-1 profile as context (a random uncanny clip that says nothing about the brand is just noise). Novelty earns the scroll-stop; the profile makes it *yours*.

---

## 2. Stage 1 — The Advanced Context Profile

Run this **once per brand**, paste the output into every generation prompt as context. It is what makes every downstream piece strategically aligned instead of random. Generate/refine it with Claude, then hand-correct — never ship a hallucinated profile.

### Prompt to build it (compressed)

```
Build an Advanced Context Profile as JSON for the brand below. Fill every field with
specific, non-generic values grounded in the brief — no placeholders, no marketing fluff.
Where you infer, tag the value with "_inferred": true.

Schema:
{
  "brand": "", "one_liner": "",
  "product": { "what": "", "category": "", "mechanism": "", "proof": [] },
  "icp": { "who": "", "role": "", "context": "", "sophistication": "" },
  "core_problems": [ { "pain": "", "cost": "", "current_workaround": "", "emotion": "" } ],
  "desired_outcome": "", "transformation": "before -> after",
  "objections": [], "differentiators": [],
  "voice": { "tone": "", "avoid": [], "vocabulary": [] },
  "proof_assets": [], "primary_cta": "", "platforms": []
}

BRIEF: {{paste product brief}}
Output: JSON only.
```

### Auctus — filled profile

```json
{
  "brand": "Auctus Systems & Ops",
  "one_liner": "We wire AI into the day-to-day ops of small-to-mid businesses so owners stop drowning in admin.",
  "product": {
    "what": "Done-for-you AI ops automation (front-desk, intake, follow-up, reporting)",
    "category": "Agentic AI operations / automation consulting",
    "mechanism": "Scoped workflow audit -> build the agent/automation -> handoff + monitor",
    "proof": ["speed-to-lead 21x", "26% of transaction time is admin", "$55 avg loss per slow lead response"]
  },
  "icp": {
    "who": "Owner/operator of an ops-heavy small-to-mid business (RE brokerage, property mgmt, mortgage/IMB, healthcare front office)",
    "role": "Founder, broker-owner, ops lead — signs the check, feels the pain daily",
    "context": "Lean team, no in-house AI, losing hours/leads to manual work",
    "sophistication": "AI-curious, burned by hype, wants proof not buzzwords"
  },
  "core_problems": [
    { "pain": "Leads go cold before anyone replies", "cost": "$55/lead, lost deals", "current_workaround": "manual inbox triage", "emotion": "frustration + FOMO on revenue" },
    { "pain": "Admin eats the day", "cost": "26% of transaction time", "current_workaround": "hiring more people", "emotion": "overwhelm" },
    { "pain": "After-hours calls unanswered", "cost": "lost tenants/clients", "current_workaround": "voicemail", "emotion": "guilt + churn fear" }
  ],
  "desired_outcome": "Owner reclaims hours + captures every lead, without adding headcount",
  "transformation": "buried in manual ops, leaking leads -> a system that answers, follows up, and reports on autopilot",
  "objections": ["too complex for us", "AI is hype", "will it break my current tools", "too expensive vs a VA"],
  "differentiators": ["scoped to one painful workflow, not a platform", "proof-first ROI math", "founder-run, not an agency markup"],
  "voice": { "tone": "direct, quantitative, ops-native, no hype", "avoid": ["AI buzzwords", "we're passionate", "revolutionary"], "vocabulary": ["speed-to-lead", "cost-to-originate", "admin drag", "back office", "workflow"] },
  "proof_assets": ["ROI math per workflow", "before/after time studies", "named-industry case wedges"],
  "primary_cta": "Book a scoped workflow audit",
  "platforms": ["LinkedIn", "Instagram", "Email"]
}
```

### Alt. Ego — filled profile

```json
{
  "brand": "Alt. Ego",
  "one_liner": "The system that reveals who you really are, then builds your life around it.",
  "product": {
    "what": "Identity-intelligence platform — 3 worlds: Astra (Know Yourself), Higher-Self (Build Yourself), Brotherhood (Prove Yourself)",
    "category": "Consumer AI / gamified self-development / identity",
    "mechanism": "Reveal true identity -> architect the higher self -> prove it through kept commitments (rank bound to commitments, not likes)",
    "proof": ["ego-development theory (Daniels 2018, ~40h threshold)", "mimetic-theory grounding", "archetype matching"]
  },
  "icp": {
    "who": "Ambitious 18-30 who feels like they're playing the wrong character",
    "role": "Student/early-career high-performer, self-improvement native",
    "context": "Tried habit apps, journaling, therapy-lite; wants identity change not task lists",
    "sophistication": "Fluent in self-dev language, allergic to cringe/guru energy"
  },
  "core_problems": [
    { "pain": "Playing a character that isn't them", "cost": "years misaligned", "current_workaround": "generic self-help", "emotion": "quiet dread / restlessness" },
    { "pain": "Improvement never compounds into identity", "cost": "reset loops", "current_workaround": "streak apps", "emotion": "frustration" },
    { "pain": "No one witnesses the growth", "cost": "no accountability, no status", "current_workaround": "posting online", "emotion": "isolation" }
  ],
  "desired_outcome": "Become the self-verified higher version — and be seen doing it",
  "transformation": "wrong character, scattered effort -> known identity, architected self, proven in a brotherhood",
  "objections": ["another self-help app", "sounds culty", "is this real or vibes", "why not just journal"],
  "differentiators": ["identity-first not habit-first", "rank bound to kept commitments not vanity", "three-world arc: know/build/prove"],
  "voice": { "tone": "premium, cinematic, aspirational, sharp — never guru-cringe", "avoid": ["hustle-porn", "manifest", "10x your life", "selfies/talking-head"], "vocabulary": ["identity", "architecture", "the wrong character", "higher self", "brotherhood", "prove"] },
  "proof_assets": ["cinematic reveal demos", "ego-development framework", "brotherhood proof rituals"],
  "primary_cta": "Join the beta waitlist (summer/fall 2026)",
  "platforms": ["Instagram", "TikTok", "YouTube Shorts", "X"]
}
```

---

## 3. Stage 2 — The competitor decode loop

The genius move from the second reel: stop guessing, **analyze what's already working for competitors**. You already do this manually via **Ferrari** (Alt. Ego) and **Spotter** (Auctus). This formalizes it into the reel's pipeline:

```
Apify scrape reels  →  Gemini ingests the VIDEO FILES  →  pattern library (DB)  →  fused with YOUR profile
   (links, likes,        (hooks, cuts, transcript,          (winning structures      (your tone + goals from
    saves, metrics)        pacing, format)                    tagged + counted)          Stage 1 profile)
```

**Why Gemini specifically:** it ingests and understands *video* — so it decodes the visual hook, the cut rhythm, the on-screen text, and the transcript, not just the caption. That's the game-changer over caption-scraping.

### Your current path (no Apify/Gemini key needed yet)
Ferrari/Spotter already recover this from third-party scrapers + case studies (most platforms wall direct fetch). Keep doing that until you wire keys. When you do:
- **Apify** actor `instagram-reel-scraper` / `tiktok-scraper` → JSON of top posts by ER.
- **Gemini** (free tier key already in the stack, `areas/alt-ego/marketing-stack.md`) → feed each video URL/file, prompt below.
- **Pattern library** → store to a flat file first (`areas/alt-ego/pattern-library.jsonl`), Supabase later.

### Gemini video-decode prompt (compressed)

```
Analyze this reel as a growth teardown. Return JSON:
{ "hook_line": "", "hook_type": "", "hook_seconds": 0, "visual_open": "",
  "cut_rhythm": "", "on_screen_text": [], "transcript": "", "format": "",
  "cta": "", "why_it_works": "", "copyable_structure": "" }
Be specific and literal. No praise, no summary prose.
VIDEO: {{url or file}}
```

### Weekly cadence
Ferrari runs this Mon on rotating Alt. Ego comps (Rosebud, Cal AI, Status AI, Momo); Spotter runs it on Auctus comps (Sureflow/Sean Purvis + rotating). Output feeds Stage 3.

---

## 4. Stage 3 — Generation: capture 1 anchor, atomize into 20

**The 2026 shift (Opus/Submagic pattern):** the pros no longer *prompt* 30 posts — they **record one long founder-captured anchor asset** (a 20–45 min talk, walkthrough, or riff) and machine-cut it into **20+ hook-first vertical clips**, each opening on its own peak. This flips the volume problem and, importantly, *strengthens* the voice gate: the anchor is real Kenneth speaking; only the **cutting** is automated. Prompt-generation (below) still runs — for pure-generated Stage-0 pieces and for scripting the anchor — but atomization is now the primary volume engine.

```
ANCHOR (1 founder-captured asset/week)  →  AI/manual cut into 20+ clips
   each clip: cold-open on its own hook  →  karaoke captions + auto-zoom  →  per-platform CTA
```

**Free-stack note:** the paid tools (Opus Clip, Submagic) do this with a virality score; on the free stack **CapCut free** does the caption/beat-sync/cut manually — slower, $0, no new tool. Rank clips by hand against the §8 hook/completion signals. Keep the anchor real; never synthesize the founder.

Below is the prompt library for the *generated* pieces and for scripting the anchor. Three core prompts (nextbysophie's concept→hook→script) + Oliver's seven-prompt strategy system. All compressed. **Every prompt takes the Stage-1 profile + Stage-2 patterns as context** — that's what bakes in the psychology.

### 3.1 Concept generator

```
Using the Advanced Context Profile <PROFILE> and winning patterns <PATTERNS>, generate 10
high-potential content concepts. Each: { angle, core_problem_targeted, emotional_driver,
format, why_it_scrolls_stops }. Rank by expected scroll-stop. No generic ideas — each must
tie to a named pain or differentiator from the profile.
```

### 3.2 Hook generator

```
Write 15 scroll-stopping hooks (<=12 words, first 1.5s) for concept <CONCEPT>, brand voice
<VOICE>. Mix hook types: pattern-interrupt, status-threat, contrarian, list, question,
secret, before/after, future-pace. Tag each with its type. No clickbait that the payoff
can't cash. Rank by stop power.
```

### 3.3 Script generator (30–60s)

```
Write a 30-60s UGC script for hook <HOOK>, profile <PROFILE>. Structure: hook (1.5s) ->
problem+agitate -> mechanism/demo -> proof -> CTA <CTA>. Conversational, spoken-word, one
idea per line. After EACH line add an emotion bracket for delivery, e.g. [curious],
[confident], [anticipation], [excited], [matter-of-fact]. Target 90-140 words.
```

The **emotion brackets** are the makeugc.ai hack: tags like `[anticipation]` / `[excited]` after each sentence force Nova 2.0 to change cadence and tone, so the avatar sounds human, not robotic. They're delivery directions — strip them if the script is used for a human/organic read.

### Oliver's 7-prompt strategy system (the 30-day-in-2-hours workflow)

Run in sequence; each feeds the next. Compressed:

1. **Audience** — `From <PROFILE>, define the exact audience: demographics, psychographics, where they hang out, the words they use, what they're skeptical of. 1 paragraph + 5 exact phrases they'd say.`
2. **Positioning** — `Given that audience + <PROFILE>, write the one-sentence positioning: for [who], [brand] is the [category] that [differentiator], unlike [alternative]. Then 3 proof points.`
3. **Content pillars** — `Build 4 content pillars from the positioning. Each: name, promise to the audience, 3 recurring angle types, 1 example headline. Pillars must cover: educate, prove, provoke, aspire.`
4. **Hooks** — `Generate 20 hooks across the 4 pillars (5 each), <=12 words, tagged by pillar + hook type.` (feeds 3.2)
5. **Posts** — `Write full posts/scripts for the top 8 hooks, matched to platform <PLATFORM>. Native format, brand voice, one CTA each.` (feeds 3.3)
6. **30-day calendar** — `Map a 30-day calendar: date, pillar, hook, format, platform, CTA. Balance the 4 pillars, front-load the strongest hooks, mark 4 A/B test slots. Table.`
7. **Growth system** — `Design the simple growth loop: what compounds (comments->DMs->waitlist / lead->audit), the weekly review metric, and the one lever to pull if a post outperforms. 5 steps max.`

---

## 4a. The build-in-public pillar — "the system is the content" (Auctus PRIMARY)

The single biggest meta-shift in the sweep (Nate Herk, ~800K subs; Sabrina Ramonov): **"watch me build the machine" out-performs the machine's output.** Documenting the *system* is higher-status, more shareable, and doubles as lead-gen. For Auctus this is the primary pillar — proof-of-capability beats a cinematic reel for a skeptical broker-owner, because it's *proof, not marketing*.

**Auctus format (Lane A, founder-authority):**
- **Screen-record the real agent pipelines** Kenneth actually runs — an intake→triage→follow-up→report automation — walked node-by-node.
- **Flash a real client ROI number** on screen (21x speed-to-lead, "26% of transaction time is admin," $55/slow-lead).
- **Give away the workflow map / template for a comment or email** → route to a scoped audit.
- **Or the greenscreen variant:** react to a known ops/AI framework as the backdrop, layer Auctus's real client math on top (borrowed authority + authentic specifics).

**Why it wins:** for a high-consideration B2B sale, showing the literal machine run is the highest-trust content there is, and it's cheap (screen-record, no cinematic render). It also naturally dodges the ~47% LinkedIn AI-pattern reach penalty — the numbers and voice are real (see §8 Auctus lane).

**Alt. Ego version** exists but is secondary: the "agent-swarm / near-future self" thesis narrative (Greg Isenberg pattern) — paint the higher-self the audience secretly wants, make it feel inevitable. Sells the vision, not the tool.

---

## 5. Stage 4 — AI UGC production (Lane B)

**Alt. Ego only** — Auctus does not use avatar UGC (see §0). For **paid-ad hook-testing** only. The nextbysophie workflow:

1. Script from 3.3 **with emotion brackets**.
2. **makeugc.ai → Nova 2.0 model.** Pick avatar + environment.
3. Generate. ~**$1/video** → the sweep shows the genre standard is now **~40 hook variants/week, not a handful** (Arcads runs ~100K assets/mo). Treat hooks as a *portfolio*: batch 40, kill 38, keep 2.
4. Test **avatar × environment × script** combinations to isolate what moves the metric — but the win is the **hook**, not the video: graduate the winning *hook* into a cinematic Lane-A piece or a paid ad.
5. **Keep the guardrail:** test avatar *against* cinematic ad creative. The test is "which hook wins," **not** "avatar wins" — a cheesy avatar can still nick Alt. Ego's premium positioning, so a hook that only wins on a cheap avatar may not survive the graduation to Lane A.

**Guardrails (JARVIS rules apply):**
- Avatar is a stock AI presenter, **never a synthetic Kenneth** (voice/face gate holds).
- makeugc.ai is a **new external tool → Ultron audits it** before it touches the pipeline or any key.
- Lane B output does **not** post to the organic Alt. Ego grid — ad/test surface only.
- Never auto-post. Kenneth ships every export (org rule).

**Free-stack note:** Lane A stays free (Pollinations + Colab-LTX). makeugc.ai's ~$1/video is a deliberate paid exception scoped to ad-testing, where cheap volume beats free-but-slow. If you want it fully free, the Lane-A cinematic stack + a Piper/ElevenLabs VO already covers organic; skip Lane B until you're running paid.

---

## 6. Stage 5 — The AI content team (your agents, not a new tool)

The im_akhilpaladugu / buildwithneej reels sell "an AI content team." You already have one — don't add the open-source tool, map to the roster:

| Reel's "AI team" job | Your agent | Notes |
|---|---|---|
| Understand audience / positioning | **Aston** (Auctus) / **Ferrari** (Alt. Ego) | Stage 1–2, strategy + decode |
| Generate concepts/hooks/scripts | Aston / Ferrari | Stage 3 prompts |
| Ship posting-ready content | **Midas** (Alt. Ego) / Aston (Auctus) | calendar + native formatting |
| Visual/video production | **Pagani** (Alt. Ego) / Midas | free stack: start frame + LTX prompt + surface |
| Steer/QA the chain | **Maybach** (Alt. Ego) / **Rolls** (Auctus) | weekly rollup + queue steer |
| Competitor intel | Ferrari / **Spotter** | Stage 2 decode |
| Reply to comments/DMs | **Kenneth, manually** | never automated — account risk + voice gate |

The reels' one honest warning applies (buildwithneej): **"if your content is bad, AI won't save you."** The system multiplies a good strategy; Stage 1 is where the strategy is decided, not the tool.

---

## 7. Cadence & calendar

- **Once/brand:** Stage 1 profile (refresh quarterly or on pivot).
- **Weekly (Mon):** Ferrari + Spotter run Stage 2 decode → refresh pattern library.
- **Weekly:** run Oliver's 7-prompt system → 30-day calendar (already how Ferrari runs Alt. Ego week-1 sequences).
- **Daily:** 3.1→3.2→3.3 for the day's pieces; 5 Alt. Ego reels/day is the current live cadence.
- **Test slots:** ≥2 A/B slots/week (H1-vs-H3 style — you already run this). Lane-B $1 avatar variants for cheap hook isolation before committing cinematic production time.
- **Publish:** Kenneth ships every export manually.

---

## 8. Metrics — the winning-angle science

Turn "did it go viral" into a measured loop. Benchmarks are the ones Ferrari already tags:

| Signal | Benchmark (2026) | What it tells you |
|---|---|---|
| Scroll-stop / hook | completion 50-60% good, <30% = broken hook | fix the first 1.5s |
| Engagement rate | TikTok ~8% median / ~17.96% nano (<15K) ; IG Reels nano ~5-9% | distribution quality |
| DM inflow | hand-count (NOT in IG Insights / TikTok Studio) | Brotherhood/lead intent — the separating metric |
| Comment type | argument-comments = FYP distribution; "how do I" = intent | which hook to scale |
| CTA conversion | waitlist joins / audits booked | the only metric that pays |

**Decision rule:** kill anything below the completion floor after enough views; scale the hook (not the whole video) that wins on DM/CTA. Test cheap in Lane B, produce expensive in Lane A only for proven angles.

**Auctus lane (B2B, different scoreboard):** the metrics above are Alt. Ego-flavored (completion, DM inflow, Brotherhood intent). For Auctus, the signals that matter are **carousel swipe-through / dwell time** (LinkedIn's ranking signal, not likes), **profile-view → connection-request lift** off Kenneth's personal profile, **"comment AUDIT"-type intent replies**, and the only one that pays — **scoped audits booked**. Watch the AI-pattern reach penalty as a *negative* signal: a sudden reach drop on a post usually means the AI tell slipped through — rewrite in Kenneth's voice with real numbers.

---

## 9. Guardrails (non-negotiable)

1. **Two lanes stay separate** — AI-avatar UGC never touches the organic cinematic feed.
2. **No synthetic founder** — avatars are stock presenters, never Kenneth's face/voice.
3. **Audit new tools** — makeugc.ai, Apify, any MCP → Ultron before it runs or holds a key.
4. **Commercial-safe visuals** — FLUX.1-schnell / LTX / Wan for anything published (per marketing-stack).
5. **Never auto-post, never auto-reply** — Kenneth ships every export; comment/DM replies are manual (account + voice risk).
6. **Strategy before speed** — no generation prompt runs without a Stage-1 profile in context. Bad strategy at volume is just faster failure.

---

*Sources: original 5 reels (nextbysophie, olivermerrick_, im_akhilpaladugu, buildwithneej/syntaix.ai) + the 2026-07-05 top-~100 sweep (Ferrari format decode + Aston tool/B2B landscape, ~100+ cited pieces/tools: @impossibleais, Nano Banana, Opus Clip, Nate Herk/n8n, Alex Prompter, Arcads, Sabrina Ramonov, Greg Isenberg, a16z Top-100 Mar 2026, Windmill LinkedIn 2026, and others). New patterns logged to `areas/alt-ego/pattern-library.jsonl` (16 rows) + `areas/auctus/pattern-library.jsonl` (11 rows). Prompts compressed per `jarvis-voice/prompt-optimizer`. Grounded in `areas/alt-ego/marketing-stack.md`, Ferrari + Aston run logs, and the JARVIS capability router. Engagement figures in the sweep are press/aggregate estimates (platform direct-fetch is walled), flagged as such in the pattern rows.*
