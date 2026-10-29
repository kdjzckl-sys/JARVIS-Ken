# Alt. Ego rebuild, 2026-10-28: one page for Kenneth

**Branch:** Alt.-Ego- `integ/rebuild-2026-10-28` @ `179b1b1`, local only. **Nothing is pushed or live.** The ultron gate brief is at `os/altego/routed/2026-10-28-rebuild-gate.md`.

E3 drafted this page; the PRISM session died at 17:28 ET before E3 could save it or finish the browser rows. JARVIS saved it and filled in the test table from the suite logs.

## What changed (your three asks)
1. **Birth data comes first again, as at the private-beta launch.** Start -> birth date (the only required answer) -> birth time ("I don't know my time" is as visible as Continue) -> birthplace ("I don't know where") -> "Reading your chart" -> a preview of your Origin Report with **"Your chart's starting read: The X. Your answers can move it."** -> one quick check -> the test -> the reveal. The reveal says either "Your answers backed your chart's starting read" or "Your chart started you at The X. Your answers moved you to The Y."
2. **The chart now counts the way you described it.** It is the starting read, and the answers reweight it (prior strength P = 1). Simulated on both question banks, the result matches what someone would get by finishing for 98.25% / 98.67% of users with early stop on, and top-1 is 74.1% / 64.5% against 52.3% / 36.8% today. **That is a ceiling, not a real-user accuracy figure.** Synthetic births are random against type, so no simulation can show the chart being *right* about anyone. Two costs come with it: changing only the birth date changes the result for **14-20%** of people, and moderate answers that disagree with the chart lose 2-4 points to it.
3. **The test's drop-off.** Your own data (R1) says people quit on the **first one or two written prompts**, not because the test is long: 5 of 11 left on prompt 1 in the launch week, and nobody who got past prompt 2 quit. So:
   - The easiest prompts go first, each with 3 tap-to-start openers and a "Skip this one" button.
   - Progress shows no "N of 28" totals early.
   - A reload resumes where you were.
   - The entry line no longer announces counts: "Your chart first, then short answers and quick picks. It can stop early once your read is settled."
   - Early stop is now offered at 8, 12 or 16 quick picks, and the "locked in" promise only shows because it measured above 98%.
4. **Every screen is now measured.** Each screen of birth, chart, check, prompts, picks, shadow, reveal and the save gate logs who viewed it, who finished it, and **where people left**. Sign-in is counted for the first time: Google sign-in was never tracked before.

## The variety you liked is kept, and goes up
You asked that people keep getting different primary / secondary / shadow combinations, the way they did after launch. R3 measured it on the merged branch against live:
- **More combinations, less bunching.** People with a clear signal get 487 / 475 different combinations against 433 / 430 on live, and the 10 most common take 15.4% / 18.6% against 19.9% / 19.3%. Live gives Sage 23.6% / 32.8% of primaries; the rebuild's largest primary is 11.6%.
- **People with no clear signal** get 320 / 312 combinations against 189 / 180, where live hands 40-52% of them Sage.
- **Early stop and the chart both add variety** rather than narrowing it.

## Decided by Kenneth, 2026-10-28
1. **(a) Keep the chart's say in the secondary**, and say so in the copy. The copy line waits for the measurement in item 2, which may change how much the chart decides.
2. **Define the rule, don't delete it:** "the secondary should be a complement to the primary and the shadow is almost the opposite of the primary and secondary combined." The spec and the draft wheel of the 12 are in `SECONDARY-SHADOW-SPEC.md`. It gets built behind a switch, simulated against live for variety, then re-gated. It doesn't go on `179b1b1`.

## Decided by Kenneth, 2026-10-29 (after the simulation, `SECONDARY-SHADOW-SPEC.md` "Results (sim)")
1. **Setting: λ = 1, μ = 0.1.** Complement secondaries go from ~15% to 33-36%. Shadows near the opposite point go from ~10% to ~48%. Variety stays above live on every measure. The cost: a different birth date now changes the shadow for 21-26% of people, against 7-11%.
2. **Keep the draft wheel**, including the three judgment-call pairs: Sage/Jester, Magician/Creator and Innocent/Warrior, with Warrior in the Everyman slot.
3. **The rule is ON with the next push, after its own gate.** The order: push `5735eb3` (`179b1b1` + the P3 fixes; ultron GO), then the wheel on top, once its browser suites pass with the switch on and ultron re-gates it.
   - **Built:** `integ/wheel-on-2026-10-29` @ `b6f8cd7` (worktree `altego-wt/rebuild-wheel-on`). It is `5735eb3` + the wheel build (`ca54e22`, a cherry-pick of `d7b402b`) + the switch on at λ 1 / μ 0.1, the reveal line, the switch-off rationale fix, and ultron's P3-5 geocode sweep.
   - **Passed:** syntax 8/8, telemetry 37/37, client 20/20. The default-on engine equals the simulated setting (0 of 30,240 fields differ).
   - **Browser:** e2e intake reaches the reveal on chromium and webkit with the wheel on, 0 console and 0 page errors. Early stop 14/14. The reveal-line test (`cca6aca`) passes 24/24, and the negative control fails as it should.
   - **PUSHED and LIVE, 2026-10-29 15:06 ET**, on Kenneth's instruction ("i would like you to push it"). `beta/friends-2026-10-05` went `5735eb3..cca6aca` by SHA, a fast-forward with no force. Render auto-deployed in about 60 s. `/app` carries `reveal-secondary-why` and `mode: 'on', lambda: 1, mu: 0.1`. New reveals use the wheel from now on; profiles scored earlier keep their results and never show the line.
   - **Ultron: GO on `cca6aca`** (2026-10-29, gate section in the audit brief). No P0/P1/P2. Push by SHA, because the local `beta/friends-2026-10-05` branch is stale: `git -C C:/Users/lionelke/Downloads/altego-wt/rebuild-wheel-on push origin cca6aca:refs/heads/beta/friends-2026-10-05`. Never `--force`. Live check: `/app` contains `reveal-secondary-why`.
   - **P3-6..8 fixed, not pushed:** `fix/wheel-p3-2026-10-29` @ `784bc64`, on `cca6aca`. Client test 28/28, and both negative controls fail as they should; syntax 8/8; telemetry 37/37. It needs ultron's diff-only re-gate, then Kenneth's OK to push.
   - **The three XS P3s, as ultron found them:**
     - P3-6: the reveal check hardcodes `wheel0`, and editing only the wheel map doesn't change the version string.
     - P3-7: two of the new reveal checks can't fail.
     - P3-8: the privacy page says "up to 24 hours", but the sweep allows 24 h 10 min.
4. **The reveal's line about the secondary:** "Your second archetype comes from your answers, your chart, and how it pairs with your first." It replaces 1(a)'s drafted line, which the simulation showed would overstate the chart.

## The decision as it was put (kept for the record)
**The birth date picks the secondary for about half of people** (50% / 52%), and still 36% even when someone's quick picks are perfectly consistent, because the chart gives all 12 types a starting value. Pick one:
- **(a) Keep it**, and say in the copy that the chart shapes the secondary.
- **(b) Rank the secondary on answers only.** Variety stays; the birth-date sensitivity on the secondary goes away.

Separately, the rule meant to stop the secondary landing on the shadow has never fired, on live or here: it compares the wrong things. Delete it, or say what it was meant to do before anyone "fixes" it, since a working version would cut variety.

## What it costs
- **The birth step itself:** in the launch week it took a median of 113 s and lost 4 of 15 starters, net 27%. It's easier now (three short screens, only the date required), but that's UNMEASURED until real people use it.
- **Early stop:** at P = 1 it needs about 3 more quick picks than live (13.8 / 16.1 vs 10.9 / 12.9), roughly 65-70 s.
- **The biggest leak is still the landing page,** not the app: 48% / 84% / 91% of visitors left without clicking, across the three periods. This rebuild doesn't touch the landing page.

## Test results on `179b1b1`
| Check | Result |
|---|---|
| Scoring reproduces R3 FINAL on this engine (both banks) | **PASS, identical**, 0 mismatches in 5,520 checks per bank |
| App's own scorer == R3's formula (both banks) | **PASS**: 0 mismatches in 6,480 checks per bank |
| Telemetry unit test / live round trip on the smoke DB (never prod) | **PASS** 26/26 / **PASS** 26/26 |
| App script syntax | **PASS** (8 inline scripts, 0 errors) |
| Test drop-off suite, incl. Continue + Skip above the fold on a small iPhone | **PASS** 41/41 |
| Early stop | **PASS** 14/14 |
| Full run to the reveal, Chromium and WebKit (iPhone Safari's engine) | **PASS** both, 0 console errors, 0 page errors |
| Guest flow | **PASS** 27/27 |
| Shared device (a second person on the same browser) | **PASS** 12/12 on the merged tip |
| Origin Card (the share card never carries the chart, both themes) | **PASS** 13/13 on the merged tip |

## How to ship it
**PUSHED 2026-10-29, afternoon ET.** JARVIS pushed on Kenneth's instruction ("you can push it"): `beta/friends-2026-10-05` went `1b65457..5735eb3`, a fast-forward with no force and without `97fa102`. **LIVE, verified:** Render deployed on its own, with no Manual Deploy needed. `www.alt-ego.org/app` was last modified at 14:14:58 ET and carries `r3-prior-2026-10-28`. `/privacy` carries the new birthplace sentence: Open-Meteo, "up to 24 hours". Week-1 watch (below) starts today. The next push is the wheel: `integ/wheel-on-2026-10-29` @ `b6f8cd7` sits directly on `5735eb3`, so it will also fast-forward once its browser suites and the ultron re-gate pass.

**Ship `5735eb3`, not `179b1b1`.** On 2026-10-29 ultron re-gated the P3 batch and gave a **GO** for `5735eb3` (parent `179b1b1`; 1 commit, 5 files, no auth/env/native change). Its re-gate section is in the same audit brief. It found one new XS item, P3-5: the geocode cache's 24 h limit is enforced only on re-read. That rides the next push.
```
git -C C:/Users/lionelke/Downloads/altego-wt/rebuild-p3 push origin fix/rebuild-p3-2026-10-28:beta/friends-2026-10-05
```
Never `--force`. The live check, the Manual Deploy fallback and the "do not ship `97fa102`" rule below all still apply. The original gate of `179b1b1` follows, kept for the record.

**Ultron: CONDITIONAL GO on `179b1b1`** (2026-10-28, `os/forge/audits/2026-10-28-altego-rebuild-gate.md`). No P0, P1 or P2. Conditions:
1. The shared-device re-run passes on `179b1b1`. **Met**: 12/12.
2. Push exactly `179b1b1`, nothing newer.
3. No env change goes with it: `RESEND_API_KEY` stays unset.

Ultron confirmed the sign-in code is unchanged: every auth, sync and claim function is byte-identical to live. It also confirmed the privacy wording holds, and that early stop can only come later than intended, never earlier. Four small P3s ride the next push and are being fixed on a separate branch. One of them is the watch-list correction in item 2 below.

```
git -C C:/Users/lionelke/Downloads/altego-wt/rebuild push origin integ/rebuild-2026-10-28:beta/friends-2026-10-05
```
This changes `server/`, so Render should deploy on its own. Then check that it actually went live (memory says root files have needed a Manual Deploy before): `curl -s https://www.alt-ego.org/app | findstr r3-prior-2026-10-28` should print a line. If it doesn't, run Render -> Manual Deploy -> Deploy latest commit.
**Do not ship `97fa102`** (the 6-digit sign-in code) with this. Ultron has not cleared it.

## What to watch in week 1
Run: `node os/altego/beta-launch/step-funnel.mjs --days 7`. It reads your admin token from server/.env and works once this is deployed.
1. **"Left here" at `birth`, `birth_time` and `birth_place`.** If the date screen alone loses more than about 1 in 4 starters, the birth step is the new prompt 1.
2. **"Left here" at `p1` and `p2`.** Step names are screen positions, not prompt ids, so these are the first two written-prompt screens, which now show the questions that used to be p8 and p6. This is the old leak. The starters and Skip are the fix being tested.
3. **The `early_stop_choice` split, see vs keep.** It tells you whether people want the shorter test.
4. **`signin_request` -> `signin_complete` by method.** This is save-gate conversion, measured for the first time.
5. **Fit-check labels split by "backed" vs "moved".** If people whose answers moved them away from the chart say "Fits" just as often as people whose chart was confirmed, the chart is adding noise at P = 1.

Every number here is on n = 0 real users of this build until it ships. With fewer than 20 starters, one person moves any rate by 5 points or more.
