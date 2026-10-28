# R1: Funnel forensics, live prod events (2026-10-28)

Seat R1, read-only. Source: prod Neon `public.events` (project Alt-Ego, branch main). I ran aggregate SQL only and output no per-person rows. Distinct browsers (anon_id) are counted per step. The three `via=test-*` browsers (PRISM, 10-22) are excluded. Eras are by ET date: **A** birth-first 10-04..10-07, **B** birth-optional 10-08..10-21, **C** guest run + early stop 10-22..10-28. No events exist on 10-08, so no browser spans the A/B boundary.

## Answer first

1. **On the numbers, the test is not where most people are lost. The landing page is.** It loses 48% / 84% / 91% of visitors in eras A / B / C, and that loss is several times larger than anything inside the app.
2. **Inside the app, the test is the biggest in-app leak, but only its first screen or two.** This is from era A, the only era with real flow, n=15 starters:
   - The birth step lost 4 net (27%).
   - **Prompt 1 lost 5 of 11 who saw it (45%).**
   - Prompt 2 lost 1.
   - After prompt 2, **zero** people quit across the next ~30 screens: 6 prompts, 20 dilemmas, 8 shadow items, then the reveal.
   - So the test's drop-off is a cold-open problem, not a length problem.
3. **Since 10-08, almost nobody has reached the test at all.**
   - Era B: 32 landings, 5 CTA clicks, 4 people saw the Google sign-in gate, **0 started**.
   - Era C: 11 landings, 1 CTA click, 1 start. That one browser went through all 8 prompts and stopped at dilemma 1. It may be Kenneth; it can't be told apart.
   - The test cannot be today's leak, because nobody gets to it.
4. **Birth-first costs about a quarter of starters, not 40%.** Memory's "6 of 15 abandoned at birth" counts `intake_abandon` events. Some of those people came back: 15 viewed the birth step and 11 reached prompt 1, so the net loss is 4 of 15. The median time on the birth screen was **113 s**, with a maximum of 360 s.
5. **Time is spent in the dilemmas, not the prompts.** Among people who finished:
   - All 8 written prompts took a median of **132 s**.
   - The 20 dilemmas took a median of **451 s**, with a maximum of 1,808 s.
   - Prompt 1 to reveal took a median of **691 s** (11.5 min), n=5.

**n warning:** era A has 15 starters and 5 reveals. It is mostly friends from the 10-04/10-05 send, plus Kenneth's own checks, and 10-04 may include PRISM's live e2e browsers. Every in-app rate below is directional only. A single person moves any percentage by 7 to 20 points.

## 1. Funnel by era (distinct browsers)

| Step | A0 10-04 | A1 10-05..07 | **A total** | **B** 10-08..21 | **C** 10-22..28 |
|---|---|---|---|---|---|
| landing_view | 12 | 32 | **42** | 32 | 11 |
| landing_cta_click | 3 | 21 | **22** | 5 | 1 |
| app_view | 3 | 20 | **21** | 5 | 1 |
| gate_view (sign-in gate before the test) | 3 | 17 | **20** | 4 | 0 (gate removed) |
| any signed-in event | 3 | 14 | 17 | 1 | 0 |
| intake_start | 3 | 12 | **15** | **0** | 1 |
| birth view | 3 | 12 | **15** | n/a (post-reveal) | n/a |
| birth abandon (event, not net) | 2 | 4 | 6 | 0 | 0 |
| p1 view | 1 | 10 | **11** | 0 | 1 |
| p1 submit | 1 | 5 | **6** | 0 | 1 |
| p2 submit | 1 | 4 | **5** | 0 | 1 |
| p8 submit | 1 | 4 | **5** | 0 | 1 |
| dilemma 1 view | 1 | 4 | 5 | 0 | 1 |
| dilemma 20 submit | 1 | 4 | **5** | 0 | 0 |
| shadow 1 view | 0 | 4 | 4 (one finisher was likely on a pre-shadow build) | 0 | 0 |
| reveal_view | 1 | 4 | **5** | 0 | 0 |
| intake_complete | 1 | 6 | 6 (also fires on return visits) | 1 | 0 |
| world_view | 1 | 6 | 6 | 1 | 0 |
| save_gate_view | — | — | — | — | 0 |

**Step loss, era A, each step as a share of the step before:**

| Step | Loss |
|---|---|
| landing → CTA | 20/42 = **48%** |
| CTA → app | 1 |
| app → gate | 1 |
| gate → start | 5/20 = **25%** |
| start → birth view | 0 |
| birth → p1 | 4/15 = **27%** |
| p1 view → p1 submit | 5/11 = **45%** |
| p1 → p2 | 1/6 |
| p2 → p8 | 0/5 |
| p8 → dilemma 20 | 0/5 |
| dilemma 20 → reveal | 0/5 |

Era A, start to reveal: 5 of 15 = 33%. Era A, landing to reveal: 5 of 42 = 12%.

**Era B:** the landing lost 27 of 32 (84%), and the sign-in gate lost 4 of 4 (100%). Nobody started.

**Era C:** the landing lost 10 of 11 (91%). The single starter finished all 8 prompts and quit at dilemma 1 (n=1, means nothing). Since the guest run went live on 10-22, there have been **0** real reveals and **0** `save_gate_view`.

## 2. What we can see per item today, and what is blind (for E3)

**Instrumented and firing**
- `intake_step_view` and `intake_step_submit` with step `birth`, `p1`..`p8`, `ph0`..`ph20` and `sh1`..`sh8`. Per-item drop-off is measurable for prompts, dilemmas and shadow items.
- `intake_abandon` with a step, `intake_start`, `reveal_view`, `world_view`, `guest_start`, `fit_check_view`, and the landing events.
- `client_ts` is stored on every event, so dwell per screen can be derived from consecutive events without new code.

**Wired but never fired (0 rows since 10-04)**
- `intake_birth_submit` and `intake_birth_error`. Birth completion is only inferable from p1_view, so a failed geo lookup is invisible.
- `signin_request` and `signin_complete`. 17 browsers became signed in with no sign-in events, so the gate's conversion is blind.
- `chart_computed`, and the `chart` step. The Origin Report and chart screen leave no trace.

**Blind (no event exists)**
- The ~4 s "Aligning" interstitial (`#phase2`) between start and p1.
- The reconfirm screen.
- The W6 early-stop offer and the user's choice (shown, See it now, Keep going).
- Save gate → which sign-in method was tapped.
- The in-app "Open in browser" note.
- Landing scroll depth, and which hook headline (`?h=`) was served. `?h=` is deliberately untracked; `via` carries attribution.

**Data-quality notes**
- `intake_complete` fires again on return visits. Its event count (22 in era A) is not completions; use `reveal_view` people.
- `intake_abandon` is not a net loss: 2 of 6 birth abandoners came back.

**E3 priorities:**
1. Make `intake_birth_submit` actually fire, with `birth_time` exact/approximate/unknown already allowlisted, plus a has_place flag.
2. Add events for the early-stop offer and its outcome.
3. Make the sign-in events fire.
4. Add an event for the chart / Origin Report view.

## 3. Birth step, specifically

- Era A: 15 starters saw the birth step and 11 reached prompt 1. **Net loss 4 of 15 (27%).** 6 people fired an abandon event at birth, so at least 2 left and came back.
- Intent before birth: every one of the 15 had already clicked the landing CTA, opened the app, seen the sign-in gate and started the intake. 17 of the era's browsers were signed in, and signing in through Google is a strong intent signal. **The birth step lost people who had already committed twice.**
- Dwell: median 113 s from birth view to p1 view, n=11, max 360 s. That is about as long as all 8 written prompts together (132 s).
- `intake_birth_submit` never fired, so I cannot split the 4 losses into "didn't know birth time or place" and "geo lookup failed".
- Since 10-08 the birth step has had zero views: it was post-reveal, and nobody reached the reveal.

## 4. Verdict on Kenneth's premise

The data says no in absolute terms and a qualified yes inside the app. Most of the funnel, in every era, is lost on the landing page: 48%, 84% and 91% leave without clicking. Since 10-08 nobody has reached the test at all, first because of the Google gate (era B) and then because the landing sent 1 person in 11 into the app (era C). Among people who did reach the test (era A, n=11 at prompt 1), 6 of 11 never finished, which makes it the biggest in-app leak. But all of that loss happened on prompts 1–2. Nobody who got past prompt 2 quit across the remaining ~30 screens, even though the dilemmas take a median 7.5 minutes. That is a cold-open problem, not a length problem, measured on n=15 friends. Putting birth data first puts a median 2-minute screen back in front of prompt 1, and in era A that screen cost 27% of starters. Era A's birth → p1 → p2 path converted 15 starters into 5 reveals. Expect roughly that again unless the birth screen and the first prompt both get easier.

## Method

Prod Neon `public.events` through the MCP `run_sql`, as aggregate selects only. A query that returned per-browser rows, and one that joined `users` to find deleted test accounts, were both refused by the auto-mode classifier, so neither was used.

Exclusion is the 3 `via=test-*` browsers only. PRISM's 10-04 live e2e browsers and Kenneth's own test browsers could not be identified without per-person rows. A0 (10-04) is reported separately for that reason.
