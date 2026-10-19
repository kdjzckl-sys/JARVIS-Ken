# Routed to ANVIL: the send gate trusts dyno's bare "email: pass" (P1)

**From:** JARVIS, 2026-10-19. **Kenneth said:** "make sure the addresses are verified" (about TORQUE's 20 sprint emails).

## What was found
`bin/outbound/send_gate.py::load_verified_recipients('auctus')` accepts an address when dyno's routing record (`areas/auctus/bmw/outbound.json`) says `checks.email == "pass"` and the address is the lead's `channels.email`. **dyno records no evidence.** `evidence`/`notes` is null on all 20 records checked. The pass is the model's claim, not a fact.

JARVIS checked all 20 sprint recipients against live first-party pages on 10-19 (results in `os/auctus/sprints/2026-10-19/verify/address-check-{a,b}.json`):
- **9 VERIFIED** (of 20; a second pass over the 31 10-17 drafts found 22 of 31, so 32 of 51 overall, 63%). 1 more rescued: the published address differed from the one on file (Jill Biggs, now recorded in the bosch sidecar with its source).
- **1 STALE:** natalie@jcityrealty.com. She's at Corcoran Sawyer Smith now.
- **2 PATTERN-ONLY, 8 UNVERIFIED.** Mostly firms that publish only info@ or a different address.
- MX passed 20/20, so MX is not the discriminator.

At about 50% on this sample, the gate's 214-address "verified" set is unproven. Under the 4-min / stop-on-first-bounce rule, one stale address halts a batch.

## What to build
1. The dyno path counts only with evidence: a `sources` URL (first-party) + `method`, the same bar the bosch sidecar's `confidence: "verified"` already meets. A bare `pass` becomes `unverified` and is denied at authorize.
2. A one-time backfill report: how many of the 214 survive rule 1. Don't delete anything; downgrade and list.
3. Tests in `test_send_gate_provenance.py`: bare pass denied, pass + first-party source allowed, sidecar-verified unchanged.
4. Ultron reviews the diff (security surface: the send gate).

## Already done (don't redo)
- The sprint outbox is split: `os/auctus/sprints/2026-10-19/outbox.json` = 10 verified, `held.json` = 10 with reasons, `outbox.all-20.json` = the original.
- TORQUE's 10-19 placeholder-address fix (`firstinitiallastname@`) is in the working tree, with tests green.
