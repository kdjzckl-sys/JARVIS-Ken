# Teams relay runs on the SHU account (Kenneth's override)

**Routed by JARVIS on Kenneth's instruction, 2026-10-21 ~10:20 PM ET.** Owner OS: forge (ANVIL).
**Amends:** `inbox/routed/2026-10-21-override-addendum.md` (which sits under `decisions/2026-10-21-send-authority-override.md`).

## Kenneth's words

> "for the teams relay i want to do it on my shu account for now and that is the override"

## What the seat should do

- Treat SHU as the Teams tenant for the relay **for now**. That covers the Teams front door and the hash-bound approval relay (addendum item 1). "Kenneth's AAD identity only" now means his SHU AAD identity.
- Keep building and gating toward that path. Don't hold for an Auctus/Workspace tenant alternative.
- Get the round-2 ultron re-gate to a verdict. It died with the session at 9:18 PM and was re-queued on resume. Teams install still waits on that verdict.

## Known

- `teams-front-door` passed ultron round 1 (SHIP). The cross-process TOTP lock change after that needs ultron's sign-off again.
- `SETUP-SHU.md` lists two SHU checks (app registration, custom app upload) and the SHU acceptable-use policy read.
- The rest of the override is unchanged: kill conditions, the still-forbidden list, and no auto-send on any lane without its ultron audit.

## Unknown, for ANVIL to put to Kenneth rather than guess

- Does "that is the override" mean he accepts the SHU acceptable-use-policy risk himself, so that step is waived? Or is it only the tenant choice?
- The two SHU checks are technical feasibility, not permissions. If SHU's tenant blocks app registration or custom app upload, no override makes it work. Kenneth still has to run them, or ANVIL has to say what the fallback is.
- How long "for now" lasts, and what triggers a move off SHU.
