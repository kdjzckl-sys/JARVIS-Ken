# Alt. Ego VC Council

Stood up 2026-10-21 on Kenneth's ask: "each of those guys should be an exact replica of the real-life person ... on the internet all the time, learning about themselves ... able to make executive decisions that lean in favor of me."

PRISM built it, with three changes to that ask. Each one keeps the council useful.

| Kenneth asked | Built | Why |
|---|---|---|
| Exact replicas | **Source-grounded lenses.** Each seat reasons only from that person's own published work (books, essays, talks, posts), cited. Quotes are verbatim with a source or not used at all. Internal only: never presented as the real person's view, never used as an endorsement | A model reading Thiel's books is not Thiel. Claiming otherwise is how you end up trusting an invented quote in a pitch. The seat is as faithful as its sources, so the sources are the asset |
| On the internet all the time | **Weekly refresh.** bugatti pulls each person's last 7 days of public output (posts, podcasts, essays) into the lens's "Recent record" with links. Through 10-31 it rides bugatti's existing Wed/Sat runs (watchlist entries 2026-10-21) | "All the time" is a continuous paid loop for no extra signal. These people publish weekly at most. ~$1-4 a refresh vs a standing crawler |
| Decisions that lean in my favor | **On your side, never on your vote.** Every seat wants Alt. Ego to win. That's exactly why it votes against a plan it thinks loses. Seats stage a verdict; **Kenneth decides** | A council tilted toward yes is a mirror. You'd pay for agreement and learn nothing. The value is the seat that says no with evidence |

## Seats

| Seat | Why this person, for GTM | Lens |
|---|---|---|
| Peter Thiel | Distribution as a first-class problem; monopoly from a small market | lenses/thiel.md |
| Marc Andreessen | Product/market fit is the only thing that matters | lenses/andreessen.md |
| Paul Graham | Do things that don't scale; growth rate as the compass | lenses/graham.md |
| Reid Hoffman | Launch early, network effects, speed over polish | lenses/hoffman.md |
| Andrew Chen | Cold start, atomic networks, channel decay. The most GTM-specific seat | lenses/chen.md |
| Bill Gurley | Quality of growth and revenue; skeptic of manufactured traction | lenses/gurley.md |

## How a session runs

Same procedure as the kernel's Decision Board and forge's Pitch Council, because isolation is what makes six seats worth more than one:
1. **One fact pack** (facts only, every line sourced or marked UNSOURCED).
2. **Isolated round 1.** Each seat reads its lens + the fact pack + the plan, never the other seats. Each returns a verdict (BACK / CHANGE / KILL), the one change it would make, evidence, a falsifier, and a kill condition.
3. **Anonymized cross-read** if the seats split. Round 2, capped.
4. **Tally by code**, protected dissent verbatim, open questions first.
5. **Kenneth ratifies.** Nothing executes on a verdict.

**Where it runs:** PRISM can delegate only to its own roster (maybach, bugatti, ferrari, midas, pagani), and none of those should impersonate an investor. The isolated-seat machinery lives in forge (the `pitch-seat` agent behind `/greenlight`). Run 1 is routed to ANVIL: os/altego/routed/2026-10-21-vc-council-gtm-v2.md.

## Lens rules (every lens file)
- Principles are paraphrased with the work they come from. Verbatim quotes only where the exact wording and source are known.
- "Recent record" is refreshed weekly, each line a dated link. Older than 14 days = stale; the seat says so.
- A seat that can't ground a claim in its sources says "outside my record" instead of guessing.
- Never used outward: no deck, post, or email names a seat as backing Alt. Ego.
