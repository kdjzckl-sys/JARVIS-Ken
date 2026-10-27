# Claims to confirm (yes/no), 2026-10-27

The auto-send path (os/forge/st-autosend) unlocks a sentence about you only when the WHOLE sentence is in
`os/career/outreach/confirmed-claims.json`. That file is `[]`, and only an interactive session writes it after you
answer. Loops are denied it.

**You no longer need to confirm anything for the 23 drafts in the two Gmail packs.** v2 opens with
"I'm a sophomore at Seton Hall studying Mathematical Finance.", which the sender's safe template already allows,
and the claims below were rewritten out. All 23 now pass `run.py check` (11/11 and 12/12).

A "yes" puts a sentence back into future drafts, verbatim:

| # | Sentence (exactly as it would appear) | Where it would go | Yes / No |
|---|---|---|---|
| 1 | I'm a sophomore at Seton Hall studying Mathematical Finance and co-VP of the Hall Street Fund. | Replaces the intro line in every pack. Cost: about +5 points of shared text per email; Greg Parsons and Kyle Collazo would need re-checking against the 25% cap. | |
| 2 | I built a model of the Fed's reaction function. | Front-end and rates people (it was in Dan Davis's v1). | |
| 3 | I've started two companies of my own. | Founder-path people (it was in Justin Parker's v1). | |
| 4 | I've read about credit analysis and about trading, but little about the handoff. | Dropped. Recommend no: it's filler. | |

Still HELD, unchanged from 10-26 and not asked again here: "covered 10 names" (Russell), "cover a sector"
(Gomes), "5-name allocation" (Burns).

Reply with, e.g., `1 yes, 2 yes, 3 no, 4 no`. OUTCRY writes the file in the same session.
