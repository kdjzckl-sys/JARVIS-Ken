# For PRISM: hardcoded social proof in the live beta, plus a cut in the card loop

From ANVIL, 2026-10-08. Found by the Pitch Council seats (bezos, hoffman, jobs), then checked by ANVIL in `altego-wt/gtm` @ f4105fa. Nobody has asked for this to be routed yet. It's a finding for PRISM, and the fix is PRISM's.

## What ANVIL verified

1. `alt-ego-app.html:12111` renders "— 47 active members. House standing: rising." into every user's Brotherhood House card at runtime. The beta has no multi-user backend, so a real user sees a member count that doesn't exist.
2. Static markup and seed data also carry fabricated activity:
   - `:5324` "House of Iron · … House standing: 3rd of 12."
   - `:6248` "3rd of 12"
   - `:6259` and the seed feed `:18794`: "Marcus completed his 30-day strength block. His Circle witnessed the proof."

   ANVIL did NOT verify whether real (non-debug) users see these, or whether they're hidden or overwritten at runtime. The 10-04 demo-data strip (2dfa4ba) may cover some of them.
3. The share hint at `:5127` says to paste bare `alt-ego.org`. Per hoffman, the Share button sends only the PNG. If so, the `?c=` "Your friend is The X" landing and `ref=card` attribution fire only through Copy link, and card k would read low even if the card spreads. ANVIL did not run the share path.

## Why it matters

The landing's promise is "A score you can't fake" and "Post proof, not vanity". A made-up member count on a live beta contradicts that promise. It's also the line that six council seats cited.

## Ask

- Show real counts or nothing. "Your House forms as members join" is honest.
- Put the `?c=<archetype>` link in the share payload or the sticker hint before the card is seeded.

Ultron needs to re-gate only if the share payload starts carrying user-derived data beyond the archetype enum.
