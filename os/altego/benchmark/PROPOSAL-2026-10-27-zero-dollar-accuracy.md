# $0 path to the accuracy problem (no Anthropic key), PROPOSAL, not built

**The problem (10-22, earlystop.mjs, 10,800 users per bank):** on held-out language (bank 2) top-1 is 35.8%, against 53.8% on the engine's own vocabulary. The keyword extractor mostly recognizes its own word lists, so real users probably land nearer 36%. The model read would fix most of that (oracle 37.7 -> 89.6%), but it's OFF until there's a key, and Kenneth said not to ask again this week.

**Constraint:** answers are user data (Class A). Nothing goes to a third-party model. The $0 options below either run on this box at build time or ship as plain word lists. None of them send a user's answer anywhere.

## Ranked by cost

**1. Morphology (half a day, zero dependencies).** CORRECTED 10-27: `kwHit` already matches s/es/d/ed/ing, so "lead" does hit "leading". What it misses: agent nouns (leader, builder), y-words (studies, studied), doubled consonants (planned, running) and irregular pasts (led, built, thought). A generic Porter stemmer was rejected because stripping -er brings back the "career" -> "care" false hit that the 10-04 whole-word fix removed. So the change is an explicit list of extra forms per listed word: no new concepts, and it's still whole-word. It's deterministic, and the app stays exactly as private as it is now.

**2. Build-time lexicon expansion with a local embedding model (1-2 days).** Run a small open embedding model (all-MiniLM-L6-v2 class, about 90 MB, CPU) on this box only. Embed a public English vocabulary (about 20k common words and phrases), keep each archetype's nearest neighbours above a similarity cutoff, have a human (Kenneth or PRISM) skim them, and ship the result as **plain expanded keyword lists**. No model ships in the app and no user text ever touches the model. Cost: one new dev-only dependency (`sentence-transformers` or `@xenova/transformers`; none of the embedding libs are installed today), so ultron gets a supply-chain look before install. RAM: about 1 GB while it runs, so only when the box has room.

**3. Fit-check labels (free, but needs traffic).** This is already built: "Did we get you right?" per primary/secondary/shadow. It's the only measure of *real* accuracy, and it has 0 labels because nobody has posted. It moves when the reels go up, not before.

## The guard that makes 1 and 2 honest

Bank 2 has been read: E-1 used it, and I've seen its misses. Tuning lists against it would just teach the engine bank 2. So:
- Write **bank 3** first. It's a fresh held-out answer bank written without looking at the keyword lists or bank 2's misses. Freeze it, and don't score anything on it until steps 1 and 2 are final.
  - DONE 10-27: `bank3.mjs`, 12 x 20 + 40 neutral, sha256 `1307b82c9369a38c87fa0f524ac4e674ff6bd3d2ac161ab6e97ea6c7176bda2d`. Disclosures are in its header. A later read of `kwHit` printed one shadow-marker line, but that happened after bank 3 was written.
  - Harness: `abtest.mjs` runs a paired A/B on the same users, full test, with McNemar. A-vs-A sanity: 0 of 1,080 changed.
- Ship rule (same shape as the model read's): top-1 on bank 3 beats keyword-only beyond the CI, **and** there's no drop on bank 1 or on the 0-on-type row. Expansion adds false hits too, so a gain on one bank that comes with a loss on the others means the change is rejected, not reported.
- Realistic expectation, stated before measuring so it can be checked: morphology is worth a few points. Expansion might close part of the 18-point gap. Neither reaches what the model read does. If bank 3 gains less than 3 points, stop and say so.

## Ask
Kenneth: approve **1 + bank 3** (no dependency, PRISM can start when RAM allows). **2** waits on ultron clearing the dev dependency. Nothing here touches the live app until it passes the ship rule and the usual gate.
