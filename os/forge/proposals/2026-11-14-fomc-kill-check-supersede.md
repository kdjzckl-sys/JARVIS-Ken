# FOMC engine kill check: keep it standalone, add the alert, re-arm the kill

- Date: 2026-11-14
- Status: decided (Kenneth, via /decide in the ANVIL seat, 2026-11-14). DRAFT for the kernel: ANVIL's walls deny
  `decisions/`, so this goes in as `decisions/2026-11-14-fomc-kill-check-supersede.md` when JARVIS writes it.
- Supersedes: the kill condition and kill check of `decisions/2026-09-18-fomc-extracted-standalone.md` (check
  2026-11-17). The extraction itself stands.

## The call

Kill condition (c) of the 09-18 extraction has tripped: the engine's refresh tests were red for 16 days
(2026-10-28 to 2026-11-13). Do we fold the engine back into `os/career/fomc` as written, or keep it standalone?

## Options considered

1. **Fold it back** (the decision as written). The engine returns to `os/career/fomc` as a declared system.
2. **Keep it standalone, add an alert, re-arm the kill.** The repo stays its own. A red refresh must surface where
   Kenneth looks within a day, and the kill is re-armed with a harder date.
3. **Keep it standalone, change nothing.** Let the condition slide.

## Costs / buys

| | costs | buys |
|---|---|---|
| Fold back | Ends shareability for good, since the monorepo holds personal and client data and can never be handed to a desk. Re-wires `os/auctus/rates`, Kenny's `watch` call, `/fed` and the cockpit. | One fewer repo to keep green. It would NOT have caught this failure faster: JARVIS runs no CI for it either. |
| Standalone + alert | One more cross-repo check to build and keep alive. Admits the 09-18 condition measured the wrong thing. | Keeps the only artifact that can be shown to a desk. Fixes the failure that actually happened. |
| Change nothing | A tripped kill condition ignored. That is ledger rot (`board/BOARD.md`: an overdue kill check means nobody looked). | Nothing. |

## What the record showed (2026-11-14)

- **(a) Shown to one recruiting contact by 11-17: NOT MET.** Kenneth: "No, not yet." The 10-07 JPM / MS QIS call
  cards carried the numbers, but nobody in recruiting has seen the engine. The December post
  (`os/career/posts/2026-11-13-fomc-december.md`) is written and was unblocked today.
- **(b) Stale artifact in a client-facing deliverable: not met.** `os/auctus/rates` has zero clients, only a
  synthetic rehearsal. Its local checkout of the engine was 10-02 vintage until 11-13. The open gap the 09-18
  decision named is real, but it hit no client.
- **(c) Tests red more than two weeks: MET.** 15 failed runs. Cause: `horizon.json` was never rebuilt by
  `cli.py all`. Fixed in e2338a5, pushed 11-14; run 43612956378 green; snapshot live 2026-11-14T16:04Z.
- The gate itself held. The self-test failed on day one and blocked a wrong publish. What failed was attention:
  nothing surfaced the red where Kenneth looks.

## Gut (Kenneth) vs gut (JARVIS)

- **Kenneth:** keep it standalone and add an alert.
- **ANVIL (chairing in the JARVIS seat's place):** agree, with a condition. Leg (c) tripped on a symptom; folding
  back fixes nothing that failed. But leg (a) is the real signal. The split was made to show the engine to a desk,
  and after 57 days nobody has seen it. Superseding a tripped kill by reframing it is how kill checks rot, so the
  new kill is harder than the old one, and the alert counts only once it has been proven to fire on a red run.

## The choice

**Option 2.** Keep `Downloads/fomc-engine` standalone.

1. **Alert (owner ANVIL, build by 2026-11-21).** A Class C check, no model, that reads the latest `refresh.yml` run
   (`gh run list --workflow refresh.yml -L 1`). On a failure, or on a snapshot `generated_at` older than 3 days on a
   weekday, it writes one line to `inbox.md` so `/morning` routes it. Proven by forcing a red: it has to fire once
   before it counts.
2. **Show it (owner Kenneth, career lane).** At least one recruiting contact sees the engine before the Dec 8-9
   meeting: the repo, the dashboard, or the December call sent 1:1. The post is draft-only; Kenneth posts and sends.
3. **Score it in public.** The December post carries a live call. After 12-09, the result gets posted either way.

## What would change our mind

- No recruiting contact has seen the engine by the check date. The split then bought nothing it was made to buy,
  and the engine folds back into `os/career/fomc`, or is archived.
- After the alert lands, a red refresh again goes more than 3 days unnoticed. The alert did not work, and attention
  is the binding constraint.
- `os/auctus/rates` reads a stale engine artifact into anything a client sees.

**Kill condition:** any one of these three: (a) no recruiting contact has seen the engine (repo, dashboard, or its
call sent 1:1) by the check date; (b) after the alert is live, a red refresh goes more than 3 days without
surfacing in `inbox.md`; (c) `os/auctus/rates` puts a stale engine artifact into a client-facing deliverable.
Any one, and the engine folds back into `os/career/fomc` as a declared system.

**Kill check:** 2026-12-10
