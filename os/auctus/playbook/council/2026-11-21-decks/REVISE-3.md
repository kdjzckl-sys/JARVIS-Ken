# Third pass brief (2026-11-21)

**Kenneth said yes** to "give each deck and playbook its own 'before the call, send us X' offer, then apply the other top fixes and run the council a third time."

**What the deck council found.** 30 isolated reader seats graded the decks; results are in `VERDICT.md`, raw seats in `<slug>__A|B|C.json`.
- Medians 6-7. Book the call: 0 yes / 25 maybe / 4 no. `pull_to_call` was the weakest score in every deck.
- 11 of 30 seats gave the same number-one fix: "we read your public Google reviews before the call" doesn't fit their business. They want their own export read before the call.

## Your job: one industry

1. **Read** your three seat JSONs and your section of `VERDICT.md`. Read `os/auctus/playbook/DECK-SPEC.md` for the deck format and rules.
2. **Set the pre-call input.** Add a frontmatter line `precall:` to BOTH the deck (`decks/<slug>.md`) and the playbook edition (`editions/<slug>.md`).
   - It is a noun phrase that finishes the sentence "Before the call, send us ___".
   - Name the real export from their own system, in their words, read-only. Start from the seats' suggestions.
   - Example: `precall: a 90-day export of company leads from your CRM with created time, first-contact time and assigned agent`.
   - Home services and the generalist keep public reviews as the default, and may add a platform report.
3. **Rewrite the call section** in the playbook edition ("The free 20-minute call: what you get") to match:
   - what to send, from which system;
   - that we read it before the call;
   - what they leave with: their biggest leak, its cost on their numbers, and a straight answer on whether to fix it themselves.
   - In the deck, keep or fix the matching slide. The deck's closing slide renders the `precall` line automatically.
4. **Apply the seats' other top fixes to the deck** wherever they fit a 10-minute deck:
   - the right leak for the cost math;
   - the systems' real report names;
   - math worked for a firm the reader's size;
   - industry corrections.
   - Carry an accuracy fix into the playbook edition too if the edition has the same error.
   - Reject a fix only with a reason.

## Rules that hold

- **No "How we handle your data" section or slide.** Kenneth removed it on 11-21; don't add it back, even though a seat asked.
- **No price, no clients, no results, no testimonials.** Invented examples are labelled invented.
- **Voice.** Kenneth's voice: plain, conversational, not salesy. No em dashes, no AI stock words.
- **Format.** Keep the DECK-SPEC layouts and 18-26 slides.
- **Verify.** Run `py -3 -I bin/slop/score.py` on both files, then `py -3 -I os/auctus/playbook/test_render.py` (it must pass).
- **Scratch files** carry your slug in the name. Touch only your two files.

**Report in under 100 words:** your `precall` line, the fixes you made, any you rejected, and the slop result.
