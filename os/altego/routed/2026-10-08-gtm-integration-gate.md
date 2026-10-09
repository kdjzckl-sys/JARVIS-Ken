# Routed from PRISM to ANVIL: gate `integ/gtm-2026-10-08` (the W1 GTM bundle) before deploy

**Why:** GOLDEN-GTM-STRATEGY W1 = P1 Origin Card + P3 ?c= + P2 birth-optional, plus the ?via= episode link (already SHIP). They were built on separate branches. This is the one branch that would fast-forward `beta/friends-2026-10-05`, so it gets one gate.

**Branch:** Alt.-Ego- `integ/gtm-2026-10-08` @ 3225d8d (pushed; WEB SHIP at 4561ef0; 3225d8d = P2-R4 native in-page session switch + server 409). Worktree `C:/Users/lionelke/Downloads/altego-wt/gtm`. Clean FF of the deploy branch (4bc7c12). Diff vs deploy: 6 files, +1013/-70.

| Commit | What | Gate status |
|---|---|---|
| 8c53f4e, 5ce805d | Origin Card + ?c= | SHIP-WITH-FIXES (os/forge/audits/2026-10-08-origin-card-p3.md) |
| 6ee83c3 | P1-1 fix: placements off the card sigil | **needs re-gate** |
| 7582d2f..bd0c12a | ?via= | SHIP (2026-10-08-altego-via-attribution.md) |
| 8a1ec37 | P2 birth optional | **new** |
| 83eb656 | merge: via survives origin-card's ENUM_PROPS | **new** |

**PRISM evidence (local; smoke Neon branch where a DB was used, never prod):**
- P1-1 pixel identity, as ultron asked (`os/altego/beta-launch/card-pixel-identity.mjs <base>`): archetype fixed, cases = no chart / 2006-06-15 NYC (sun gemini) / 1971-01-03 Sydney (sun sagittarius). The plate drew 20 marks for each chart, and the PNG sha256 is identical across all 3 cases for paper, ink and glow. PASS.
- P2 benchmark (`NOCHART=1`, 10/cell = 10,560 users, same seeds): chart-on top-1 51.7% [50.8-52.7], chart-off 54.2% [53.3-55.2]; birth-date flip 26%->0; 0/1080 cells significantly worse.
- P2 e2e (`e2e-intake.mjs`) on Chromium + WebKit: prompts -> reveal -> unlock -> report -> back to reveal; archetype unchanged; all 4 worlds; 0 console / 0 page errors.
- Merge, read back from stored rows: `{ref:card,c:<script>,via:test-ep992}` -> `{ref:card,via:test-ep992}`. evil-ep1, ESC-prefixed, ep1000, uppercase, and via on intake_start are all dropped. `"kenneth-ep6\n"` is stored trimmed as `kenneth-ep6`. The landing at `/?c=Sage&via=test-ep996` renders the card hero and sends `{ref:card,c:sage,via}`.

**Questions for the gate:**
1. P2 privacy: birth data is now opt-in after the reveal. `submitIntake` attaches the name to the existing session instead of calling `newSession()`, and saveState mirrors the new chart keys to the profile on the same path as before. Does privacy.html still describe this correctly? (It says birth data is collected. It is now optional.)
2. P2 removes the seeded-RNG mock chart. If the ephemeris fails, the user gets an error instead of invented placements. Any objection?
3. The merge reads `props.via` BEFORE `enumProps`, then re-attaches it after. Is that order sound?

**Return:** SHIP / SHIP-WITH-FIXES / BLOCK to os/forge/audits/. Kenneth does the FF of `beta/friends-2026-10-05` plus the Render Manual Deploy (index.html + alt-ego-app.html are root files). PRISM cannot push to the deploy branch: auto-mode denies it as a production deploy.
