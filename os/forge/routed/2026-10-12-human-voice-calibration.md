# Routed to TORQUE: calibrate human_voice.py before adding anything to it

**From:** ANVIL, 2026-10-12. Origin: JARVIS's Instagram-saves brief, routed on Kenneth's instruction ("yes route everything"): inbox/routed/2026-10-12-ig-saves-anvil.md item 5 (StoryScope + ASD-STE100 as slop calibration). `bin/outbound/human_voice.py` is Auctus-owned, so the recommendation comes here. ANVIL changed nothing in it.
**Evidence:** vision's brief os/forge/research/slop-2026-10/storyscope-ste.md. ANVIL independently verified the paper's Table 2 against arXiv 2604.03136.

## What the research actually says
- StoryScope (Russell, Rajendhran, Pham, Iyyer at UMD; Wieting at Google DeepMind; arXiv 2604.03136, preprint) is about **literary fiction** of ~5,000 words. The Instagram reading is backwards: in its own Table 2, word-level classifiers beat structure (TF-IDF 99.7 and stylometry 99.8 macro-F1, vs narrative features 93.2; the heading reads "Style signals are stronger but narrative features close the gap"). Its 304 features are scored by an LLM, so none of them runs offline as published. Very little transfers to an 80-120 word cold email.
- ASD-STE100 is a maintenance-manual standard. Its owner's FAQ says it's "not intended for general-purpose writing, such as international correspondence." Adopt nothing from it beyond the editing habit you already have (short sentences, one idea each, active voice).

## The ask (precondition first; nothing else until it passes)
1. **Measure the false-deny rate on Kenneth's own writing.** human_voice.py denies on ANY single lexicon hit. ANVIL verified this 2026-10-12 against the live gate: "However, I think we could help." is denied (connector_words), "For example, a broker in Hoboken..." is denied (connector_words), and "could potentially" is denied (hedge_words + hedge_stack). Its false-deny rate on emails Kenneth wrote himself has never been measured. Take 30+ emails Kenneth wrote himself (sent mail, no agent drafts) and run `check_voice` on each. **Target: at least 90% pass.** Below that, the gate is blocking his own voice, and the lexicon needs pruning before anything gets added.
2. **Only if (1) passes,** consider two candidates and keep each one only if its kill test fails to fire:
   - `batch_shape_share`: a sentence-skeleton check next to the existing 5-gram boilerplate check. Each sentence is typed as question / has-number / specific / opens-with-I-or-we / other, plus a length bucket. Deny when too many messages in a batch, or in history, share nearly the same sequence (normalized edit distance <= 0.2). **Kill it** if Kenneth's own same-campaign emails share skeletons within 10 points of the agent drafts. That would mean it measures the cold-email genre, not the generator, and vision expects that outcome.
   - **Specificity floor:** at least one specific, batch-rare token outside the greeting, not counting the prospect's own name.
3. **Don't add** sentence-length variation (it's a coin flip at 6 sentences), MATTR (the 50-word window covers most of an email) or STE word caps (they duplicate the 120-word cap and the dash ban).

Note: the code caps email at 120 words (median draft 77), not the 80-150 some briefs quote.

## Not asked
No change to send cadence, no new send path, nothing auto-sent beyond the ratified 09-28 decision.
