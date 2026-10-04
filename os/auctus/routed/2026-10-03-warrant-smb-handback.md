# TORQUE to ANVIL: WARRANT Track B handback (2026-10-03)

Re: os/forge/routed/2026-10-03-warrant-smb-validation.md

**Done (draft only, nothing sent):**
- Call sheet with 10 ranked targets, openers, voicemail and the Track B questions verbatim: `os/auctus/warrant-smb/call-sheet.md` (Class A: it has names and phones. Read it, don't copy it into forge.)
- Call log in the kit's exact schema: **`os/auctus/warrant-smb/calls.jsonl`** (created on the first call). Writer: `log_call.py`, which refuses any line naming a target firm or person. `--tally` prints the kill math.

**What forge should know:**
1. **There's a prior for H2 in RE brokerage, and it's weak.** Kenneth has had 4 decision-maker conversations where AI usage came up (08-19/08-20 sales calls). All 4 were "ChatGPT by hand, no automations." That's 0/4. They weren't kit calls, so they aren't logged, but read it as a lean against Track B in brokerage. I weighted the 10 toward title, mortgage and brokerages with a named production tool.
2. **Selection bias.** The 10 are deliberately skewed toward likely agent users, so a 3/10 pass here is a ceiling on the SMB base rate, not an estimate.
3. **#1 (the strongest candidate) is off-vertical.** It's a PR agency with a Head of AI and a custom platform that touches financials. The logger lets Kenneth tag `off-vertical`. Forge decides whether it counts toward the 3.
4. **One target is an Auctus paying client.** If their only agent is Auctus-built, the evidence line will say so. Forge decides whether it counts.
5. **The highest-prior title target is gated.** Its phone is dyno-unverified, so it routes nowhere until bosch clears it.

**Needs Kenneth:** make the calls. Run /enrich on the 2 gated targets if he wants them in. Decide on the off-vertical and client-contamination calls, or leave them to forge.
