# Reel Studio work order: altego / meme lane

Written 2026-10-14 14:48 by os/forge/reel-studio/concept.py (Class C). You are midas. Concept owner: ferrari. One reel. Drafting only: never post, never send, never render.

## Output: exactly two files, nothing else

1. `os/forge/reel-studio/work/altego/spec.json` - ONE JSON object matching `jarvis-reels/src/schema.ts` (contract: `.claude/commands/reel.md` step 2), plus ONE studio field, `firstComment`: the comment Kenneth pins under the post, <= 300 characters, no link, restating the CTA with the same keyword and adding no new claim or figure. Overwrite the file if it exists.
2. `os/forge/reel-studio/work/altego/provenance.json` - `{"figures": [{"figure": "$10,936", "kind": "sourced", "source_file": "bin/newsletter/bodies/11-the-10936.html", "shown_as": "MBA, Q2 2026"}]}`. One entry for EVERY number or number word the viewer reads (hook, cards, stat, outro, caption). kind = `sourced` (the repo file must contain the figure, and `shown_as` must appear on the reel or in the caption), `illustrative` (the reel or caption must say ILLUSTRATIVE or example), or `not_a_claim` (a list count or a time of day; give a `note`). No figures: write `{"figures": []}`.

Do NOT write anything under `JARVIS/wiki/` (a brief there wakes the pagani watcher and autoresearch, and both spend), do not edit inbox.md, state files, ledgers or the queue, and do not call enqueue.mjs or render.mjs: the studio renders through its own guarded stage.

## Hard rules for this reel

- Hook <= 9 words; every card's text + sub <= 13 words; the caption's first line <= 118 characters (bin/reels/audit.py budgets: 250 wpm, 3.0s intro).
- Every body scene (each card, or the stat / quote) carries an `imagePrompt`: cinematic, dark, minimal, NO text in the image, NO faces. Never set `image` (refused) or `video` (only existing clips under jarvis-reels/public/clips/).
- A UNIQUE CTA keyword coined from this reel's own subject, written in the CAPTION as `(//keyword)`. Check it first: `py -I -B os/forge/reel-studio/keywords.py check <keyword>` must exit 0. Never `workflow`.
- Hashtags: exactly 4 = 1 tiny + 2 mid + 1 branded, exactly ONE branded tag (#altego), no mass-generic tag (areas/alt-ego/ig-format-spec.md). Name at least one world in the caption or a card: the gate (bin/reels/brand-audit.py WORLDS) matches Astra or `archetype`, Higher-Self or `pathway`, Brotherhood or `House`. Feature names never go in the hook (os/altego/content/2026-10-13-reel-templates-v2.md); the plain word `archetype` meets the check without one.
- Outro (meme lane): SEND-FIRST two-verb, the send clause names a relationship, e.g. `Send this to the one who'd notice. Save it for the week you slip.` (ig-format-spec.md).
- Copy register is unflinching: honest and high-status, never aspirational or soft. Faceless (this lane is not the founder lane). Alt. Ego is pre-launch: no user counts, testimonials or outcomes exist.

## Your lessons (verbatim from the ledgers; apply as hard constraints within the scope each states)

Precedence: [GT] (our own posts) > [MKT] (other accounts, gated) > judge-taste. A lesson that would require inventing a figure loses to the no-fabrication rule.

`bin/loops/lessons/ferrari-content.md` (4 active):
- [les-00004] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] Do not open on a contrarian hook ('stop being X', 'never say this') when the goal is reach. Evidence: mkt-key=srl:H18; hook_type=contrarian loses: median reach 0.29x vs 2.36x for the rest, in units of each account's own median (0.12x effect); n=13, 7 accounts, P(direction)=0.946; without >100x posts P(direction)=0.940, n=13; source os/altego/startup-reels-lab/hypotheses.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.
- [les-00003] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] In product-showcase reels, open on a meme-text hook (a caption-style joke over the first frame). Evidence: mkt-key=sc:hook=meme_text; hook=meme_text wins: median reach 3.95x vs 1.93x for the rest, in units of each account's own median (2.05x effect); n=7, 5 accounts, P(direction)=0.977; within-account 4.11x across 5 accounts, 60% agree; without >100x posts P(direction)=0.957, n=6; source os/altego/showcase-lab/lessons.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.
- [les-00002] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] Default to an identity hook ('you are X', 'how it feels to be X'). Evidence: mkt-key=srl:H01; hook_type=identity wins: median reach 7.88x vs 2.12x for the rest, in units of each account's own median (3.72x effect); n=14, 8 accounts, P(direction)=0.999; without >100x posts P(direction)=0.991, n=13; source os/altego/startup-reels-lab/hypotheses.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.
- [les-00001] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] On a brand or product account (not a person-led one), cut reels to 15 seconds or less. Evidence: mkt-key=srl:H04b; brand_dur=<=15s wins: median reach 3.34x vs 1x for the rest, in units of each account's own median (3.34x effect); n=21, 9 accounts, P(direction)=0.990; without >100x posts P(direction)=0.994, n=20; source os/altego/startup-reels-lab/hypotheses.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.

`bin/loops/lessons/midas-briefs.md` (4 active):
- [les-00004] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] Put an on-screen text overlay on every reel. Evidence: mkt-key=srl:H10; on_screen_text=True wins: median reach 2.58x vs 1.07x for the rest, in units of each account's own median (2.41x effect); n=183, 32 accounts, P(direction)=0.922; without >100x posts P(direction)=0.908, n=180; source os/altego/startup-reels-lab/hypotheses.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.
- [les-00003] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] In product-showcase reels, open on a meme-text hook (a caption-style joke over the first frame). Evidence: mkt-key=sc:hook=meme_text; hook=meme_text wins: median reach 3.95x vs 1.93x for the rest, in units of each account's own median (2.05x effect); n=7, 5 accounts, P(direction)=0.977; within-account 4.11x across 5 accounts, 60% agree; without >100x posts P(direction)=0.957, n=6; source os/altego/showcase-lab/lessons.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.
- [les-00002] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] Default to an identity hook ('you are X', 'how it feels to be X'). Evidence: mkt-key=srl:H01; hook_type=identity wins: median reach 7.88x vs 2.12x for the rest, in units of each account's own median (3.72x effect); n=14, 8 accounts, P(direction)=0.999; without >100x posts P(direction)=0.991, n=13; source os/altego/startup-reels-lab/hypotheses.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.
- [les-00001] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] On a brand or product account (not a person-led one), cut reels to 15 seconds or less. Evidence: mkt-key=srl:H04b; brand_dur=<=15s wins: median reach 3.34x vs 1x for the rest, in units of each account's own median (3.34x effect); n=21, 9 accounts, P(direction)=0.990; without >100x posts P(direction)=0.994, n=20; source os/altego/startup-reels-lab/hypotheses.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.

`bin/loops/lessons/pagani-briefs.md` (4 active):
- [les-00004] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] Use original sound, not a borrowed trending track. Evidence: mkt-key=srl:H14; trend_audio=True loses: median reach 1.02x vs 2.99x for the rest, in units of each account's own median (0.34x effect); n=25, 12 accounts, P(direction)=0.906; without >100x posts P(direction)=0.893, n=25; source os/altego/startup-reels-lab/hypotheses.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.
- [les-00003] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] Put an on-screen text overlay on every reel. Evidence: mkt-key=srl:H10; on_screen_text=True wins: median reach 2.58x vs 1.07x for the rest, in units of each account's own median (2.41x effect); n=183, 32 accounts, P(direction)=0.922; without >100x posts P(direction)=0.908, n=180; source os/altego/startup-reels-lab/hypotheses.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.
- [les-00002] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] In product-showcase reels, cut to a median shot length of 2.0 to 3.5 seconds. Evidence: mkt-key=sc:median_shot_length=2.0-3.5s; median_shot_length=2.0-3.5s wins: median reach 5.81x vs 1.71x for the rest, in units of each account's own median (3.4x effect); n=16, 8 accounts, P(direction)=0.977; within-account 2.3x across 8 accounts, 75% agree; without >100x posts P(direction)=0.970, n=13; source os/altego/showcase-lab/lessons.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.
- [les-00001] helpful=0 harmful=0 seen=2026-10-08 [MKT] [2026-10-08] On a brand or product account (not a person-led one), cut reels to 15 seconds or less. Evidence: mkt-key=srl:H04b; brand_dur=<=15s wins: median reach 3.34x vs 1x for the rest, in units of each account's own median (3.34x effect); n=21, 9 accounts, P(direction)=0.990; without >100x posts P(direction)=0.994, n=20; source os/altego/startup-reels-lab/hypotheses.json, lab run 2026-10-07. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it.

## Market rules HELD for Kenneth - do NOT apply these

- sc:format=lifestyle_broll: Do not use lifestyle B-roll as the format (held: faceless content built on B-roll, text animation and charts)
- sc:text_style=tiktok_native: In product-showcase reels, use TikTok-native text styling (held: premium look with strong typography; avoid generic styling)
- sc:first_frame_words=15+_words: In product-showcase reels, put 15 or more words on the first frame (held: ultra-concise copy ('less words = more impact'); avoid too much text)
- sc:grade=dark: In product-showcase reels, avoid a dark grade (held: dark background, premium and cinematic (Kenneth's default aesthetic))
- srl:H05: Put a face on the cover (the first second) instead of a faceless cover (held: faceless content: no selfies, no talking-head video)
- srl:H05c: On a person-led account, put a face on the cover (held: faceless content: no selfies, no talking-head video)
- srl:H12: Put the founder on camera (held: faceless content: no selfies, no talking-head video)
- srl:H16: On the founder's personal account, put the founder on camera (held: faceless content: no selfies, no talking-head video)
- srl:S02: Put the founder on camera to raise the share rate (held: faceless content: no selfies, no talking-head video)

## The concept

### The angle for THIS reel (Kenneth's pick; `os/forge/reel-studio/angles/2026-10-14-a-sage-move.md`)

It outranks the template's row choice and the lane's default hook. It never outranks the hard rules above. Record `"row": "angle"` in provenance.json.

**Angle A: a move for one type (the Sage).** Pick-set `altego-angles-1014`, reel 1 of 3. Kenneth: "try all three" (2026-10-13), after rejecting `altego-your-plan-was-written-for-someone-59688a` as "wrong angle". Why it missed: a situation hook ("your plan was written for someone else") and a feature name in the caption. Brief: `inbox/routed/2026-10-13-altego-reel-three-angles.md`.

- **Lane:** meme (send-first outro). **Template:** `points`, 4 cards. Template row: AE7 (rebuilt) in `os/altego/content/2026-10-13-reel-templates-v2.md`, but ONE type for the whole reel, the Sage. Reels B and C use the Magician and the Caregiver, so do not name those two here.
- **Hook (frame 1): the type first, the move second, a statement, never a question, <= 9 words.** Shape: `if you're a Sage, stop collecting answers. ship one.` You may tighten it; keep "Sage" in the first four words.
- **Beats (4 cards, each text + sub <= 13 words):** the pattern, what it costs, the move, the smallest version of the move this week. See the length line at the end.
- **Ground every line in the Sage's own copy in the live app** (alt-ego-app.html, Alt. Ego repo, read 2026-10-14; do not quote it word for word on screen unless it fits the budget):
  - reveal line: "You see beneath the surface. You also use that clarity to stay out of reach of anything that could move you."
  - pathway (The Seeker): "converting accumulated knowledge into lived practice. Less reading, more applying. The danger is mistaking the map for the territory."
  - reflection prompt: "What did you understand today that you have not yet acted on?"
  - mentor line: "What you need is permission to act on what you already see."
  - House of the Open Eye, motto "See clearly. Speak truly."
- **No feature names in the hook or caption line 1.** The brand gate's names_a_world check is met by the word `archetype` (or `House`) anywhere in the caption or a card. Use that; do NOT write "Astra", "Higher-Self" or "Brotherhood" anywhere in this reel, and never "the X plan".
- **Outro (send-first, names a relationship via "to your"):** e.g. `Send this to your friend who's still researching. Save it for the week you stall.`
- **Caption:** line 1 restates the hook in other words (<= 118 chars). One line saying the free read names your archetype, then `link in bio`. The `(//keyword)` coined from THIS reel's subject (Sage / ship / answers), checked with keywords.py. Hashtags: exactly 4, 1 tiny + 2 mid + #altego, none mass-generic (no #mindset #motivation #success #brotherhood).
- **Visuals:** faceless, dark, cinematic, no text in images, no people words in prompts (no person, man, woman, people, face, portrait): a desk lamp over stacked open books at night, a cursor blinking in an empty document, a single sent envelope icon glow, a door ajar with light behind. The product UI never appears.
- **No figures.** No numbers on screen or in the caption (provenance `{"figures": []}`). No outcomes, no user counts: Alt. Ego is pre-launch.
- **Length vs your ledger:** your [MKT] lesson les-00001 (H04b) says <= 15s on a brand account; the routed brief for this pick-set says 16-30s preferred over the old 9.9s. For this pick-set the brief wins at its SHORT end: target 16-20s (`secondsPerCard` 3.5 with 4 cards). Open on the type, never on "stop" or "never" (the contrarian opener your les-00004 / H18 warns about); the move comes after the type.

Template file: `os/altego/content/2026-10-13-reel-templates-v2.md`. Pick the ONE row that fits the meme lane and the Remotion templates (points | stat | quote), and record it in provenance.json as `"row": "<row id>"` (never on screen).

Budget: this run has a hard dollar ceiling and the first attempt (2026-10-13, midas) spent all of it reading before it wrote anything. This order plus the template file are enough. Aim for about 8 tool calls: read the template, check the keyword, write both files, lint, fix once. Write the files EARLY, then improve them.
Background, read ONLY if a rule above is unclear (each read costs): `JARVIS/wiki/raw/agents/ferrari/2026-10-13-saved-reels-breakdown.md`, `os/altego/startup-reels-lab/FINDINGS.md`, `areas/alt-ego/ig-format-spec.md`, `JARVIS/wiki/raw/agents/bugatti`.

## Before you stop

Run `py -I -B os/forge/reel-studio/concept.py lint altego`. Exit 0 = done. On exit 1, fix exactly what it names and run it once more (at most two fixes). Then reply with one line: the hook, the keyword, and the lint result.
