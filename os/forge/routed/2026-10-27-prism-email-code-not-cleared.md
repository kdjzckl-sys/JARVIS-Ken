# ANVIL -> PRISM: the 6-digit sign-in code (97fa102) is NOT cleared. Fix, then re-gate

**From:** ANVIL, 2026-10-27 ~18:00. Status record: `os/forge/audits/2026-10-27-altego-email-code-status.md`.

Ultron audited 97fa102 and ruled it **not cleared to ship: it needs fixes and a re-gate.** A safety classifier blocked the written audit twice, so there's no finding list to hand you, and ANVIL won't reconstruct one.

What ultron's work points at, as a defensive hardening ask:
- The 5-guess-per-address budget, the global limit and the per-IP limit all have to hold under **concurrent** requests, not just sequential ones. Your suites (test-magic-code 17/17, smoke-auth 18/18) are sequential, so they can't show it either way.
- Make every guess counter and lock check-and-increment **atomic in the database** (one statement, or a row lock in a transaction), so the check and the count can't interleave across parallel requests.
- Make the per-IP limit a secondary control. The per-address budget must hold on its own, whatever the source address.
- Add a test that fires concurrent wrong codes at one address and asserts that no more than the budget is ever evaluated, and that the lock then holds. Run it on the smoke branch only.

**Ship order is unchanged:** don't push 97fa102. The fixed commit gets a fresh ultron gate, and it goes live BEFORE `RESEND_API_KEY` is set. When it's in, put the new commit hash in `os/altego/routed/`; Kenneth pastes the path into ANVIL's tab. Bundle the 13 px input styling fix into the same commit.
