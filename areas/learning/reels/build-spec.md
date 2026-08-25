# Reel build spec — readability + the Auctus format

Two questions, answered with the renderer's real constants: how to make reels
readable, and how to build Auctus reels that do something the current 168 don't.

Everything in Part 1 is now **enforced in code** unless marked AUTHORING.
Part 2 is a format change and needs a person.

---

# Part 1 — Readability

## The rule everything follows from

**A scene's duration is not its reading time.** Every scene loses ~0.67s to the
text entrance (0.40s) and the exit blend (0.27s). What's left, at 250 wpm — the
ceiling for reading on screen while a video plays — is the scene's real capacity:

| Scene length | Reading window | **Word budget** |
|---|---|---|
| 2.2s | 1.53s | **6 words** |
| 2.6s | 1.93s | **8 words** |
| **3.0s** | 2.33s | **9 words** ← the intro |
| 3.5s | 2.83s | **11 words** |
| 4.0s | 3.33s | **13 words** |
| **4.8s** | 4.13s | **17 words** ← the stat card |
| 5.0s | 4.33s | **18 words** |

The spec's hook rule has always been "≤9 words." **9 words needs a 3.0s intro.
The renderer was giving 2.2s** — a 6-word budget. The written rule was
unachievable at the duration the code allowed, and nobody had put those two
numbers next to each other. Intro is now 3.0s.

## What changed in code on 2026-08-25

| Fix | Was | Now |
|---|---|---|
| **Hook resolves instantly** | 3f/word stagger; >22-word hooks truncated mid-sentence | `stagger={0}` on the hook — all words at frame 0 |
| **Entrance capped** | 3f/word, so a 17-word card spent 1.6s of a 3.8s scene just appearing | total entrance ≤12f (0.40s); the per-word step shrinks to fit |
| **Intro length** | 2.2s = 6-word budget vs a 9-word rule | **3.0s** = 9-word budget |
| **Stat length** | 3.8s = 13-word budget vs 17-word median labels | **4.8s** = 17 words |
| **Scenes grow to fit text** | author's `secondsPerCard` trusted absolutely | `readableSeconds()` floors every scene at what its text needs, capped at 8s |
| **Contrast** | scrim thinned to 60% at the 38% mark — exactly where centred text sits | strongest band (85–90%) through the middle third |
| **Safe area** | chrome at `bottom:70/96`, `right:72` — under Instagram's caption and action rail | `SAFE_BOTTOM 400` / `SAFE_TOP 130` / `SAFE_RIGHT 200`, and text centres inside the safe band |

**Result, measured:**

| | Fully readable before | after |
|---|---|---|
| Alt. Ego | 0 / 41 | **40 / 41 (97.6%)** |
| Auctus | 0 / 168 | 3 / 168 (1.8%) |

Alt. Ego is fixed by code alone. **Auctus is not, and can't be** — 97.6% of its
hooks are still over budget because they average 23 words against a 9-word
budget. No renderer change makes a 23-word hook readable in 3 seconds.

## AUTHORING rules — the part code can't enforce

1. **Hook ≤ 9 words.** Non-negotiable, and now actually achievable. Auctus median
   is 23. The qualifying detail ("a 6-unit restaurant group's ops manager") is
   card 1, not the hook.
   - Now: *"11 hours a month. That is what a 6-unit restaurant group's ops manager spends pulling labor cost, food cost, and comp data from three POS systems into a single weekly P&L."* (31 words)
   - Should be: *"11 hours a month rebuilding one P&L."* (7 words)
2. **Card ≤ 13 words** at the 4s default. Longer cards no longer break — the
   scene grows — but a scene that grows to 8s is a card that should have been two.
   **15 Auctus reels are pinned at the 8s cap right now**; those need cutting.
3. **One idea per card.** The sample card above carries three sentences and a
   sub-line: 33 words. That is a paragraph with a background image.
4. **Outro ≤ 24 words**, keyword included.
5. **Never put the CTA keyword only on the end card.** It shows for 2.4s. The
   caption persists and is what someone actually types.

## The gate

```bash
python bin/reels/audit.py            # READABILITY block; "FULLY READABLE" is the number
```

Ship nothing that isn't fully readable. It's a deterministic check with no model
behind it, so there's no reason to skip it.

---

# Part 2 — How to build Auctus reels

## The diagnosis in one line

168 reels, **100% of image prompts say `cinematic`, 13% show a screen.** Auctus
sells AI operations systems and shows empty desks in dramatic lighting. There is
no proof anywhere in the corpus — and proof is the only thing a skeptical
owner-operator is actually shopping for.

Your own `areas/auctus/pattern-library.jsonl` already says this. All four decoded
competitors are demo-led, and the note on the strongest reads: *"This is the
format Auctus should own natively as its PRIMARY pillar."* The one graphic-led
competitor — Sureflow — is marked down in the same file for *"lacking the
proof-by-mechanism the build-demo operators get."*

**You are running Sureflow's weakest documented trait as your only strategy.**

## The four pillars, in priority order

### 1. Proof-of-mechanism — the new primary
Screen-record the actual system running. Not a render, not a stock photo — the
real pipeline.

```
0-3s    HOOK over the live screen, already moving.
        "11 hours a month rebuilding one P&L."           <= 9 words
3-12s   THE SEAM. Walk it: three POS exports, a spreadsheet, a Tuesday deadline.
        Real screen, real cursor, real data (scrub client names).
12-25s  THE MACHINE. The agent runs. Show it pulling, matching, writing.
        The demonstrable output IS the proof and the hook in one beat.
25-32s  THE NUMBER. "11 hours -> 20 minutes. Same P&L, Monday morning."
32-38s  CTA. "Comment //pnl and I'll map your version of this seam."
```

Why it wins: the only real objection is *"can this kid actually build it."*
A cinematic stat card cannot answer that. A screen recording answers it in nine
seconds and can't be faked.

### 2. The seam teardown — the current format, repaired
Keep it. The copy is genuinely good. Repair: 9-word hook, 13-word cards, unique
keyword, one branded tag, 4 tags. 29 are shippable today.

### 3. Borrowed authority
Greenscreen over a known ops/AI framework, overlay your real client math and an
honest tradeoff. Cheap, fast, founder-native — and it dodges the AI-tell reach
penalty because the voice and the numbers are real.

### 4. Build-in-public — the one nobody can copy
**This is the unfair advantage you aren't spending.** Your competitors sell AI
automation with graphics. You run a 22-agent autonomous fleet with a cockpit, a
token ledger, a decision board, and nightly loops. Show the fleet panel. Show a
loop closing at 2am. Show this audit — a script that found four bugs in your own
content pipeline.

Nobody in NJ/NY B2B AI consulting can shoot that footage, because they don't have it.

## Break the faceless rule — for Auctus only

Faceless is correct for Alt. Ego: it sells an identity system, and your face
anchors the viewer to *your* identity instead of theirs.

It is wrong for Auctus. B2B services are a two-person trust sale, and every
competitor that wins — Nate Herk, Sabrina Ramonov, the Lobo Brothers — puts a
human and a screen in frame. **168 faceless empty-desk reels are working against
the exact thing being sold.** Your hands on a keyboard is enough; it doesn't have
to be a talking head.

## The mechanical fixes

| Fix | Now | Target |
|---|---|---|
| Branded hashtag | **0 / 168** | `#auctussystems` on every post, forever |
| Tag count | 149 use 5 | exactly 4 |
| CTA keyword | 132 share `//workflow` | unique per reel: `//pnl`, `//timesheet`, `//comps`, `//intake` |
| Caption | bare `→ @auctussystemsandops` | buyer search terms — "restaurant P&L", "staffing payroll", "timesheet approvals" |
| Hook length | median 23 words | ≤9 |
| Archetype mix | 78% stat | ≤50% stat; add second-person reframes |

## The one that costs nothing and is worth the most

**A unique keyword per reel.** Right now a booked call traces to *the batch*, never
to *a reel*. Fixing that is a prompt-template edit, and without it the first ten
posts produce a number you can't act on — you'll know reels worked, and not which
kind, which industry, or which hook. That's the difference between a learning
layer and a vanity metric.
