# 2-minute product demo: plan (YC W27 + a16z speedrun SR008)

pagani (Head of Production), 2026-10-18. PRISM saved and checked it. This is a text plan. Nothing is rendered yet.

- **Kenneth records the voiceover himself.** No AI voice, and no generated footage of him.
- **The 1-minute YC founder video is a separate piece** (`YC-FOUNDER-VIDEO.md`). This demo is screen capture plus voiceover only.
- **Gate:** capture from branch `fix/no-fabricated-state` @ `e5e2b25`, or from prod after it ships. Before it ships, prod still shows invented House numbers and the fake "Recent signal" feed.

## Changes from ferrari's 10-12 concept

1. No "ten minutes" anywhere. The measured figure is about 25 minutes, and the entry screen now reads "8 questions, a few either/or choices, then your card".
2. No selfie in the demo. The founder video is the face piece.
3. Brotherhood is shown as "built, not open yet", the same as the applications say. No ranks, no member counts.
4. The Origin Card beat is in. Sharing is live.

## 1. EDL, 2:00 master (16:9)

| # | Time | Screen / source | On-screen text | Voiceover (Kenneth) |
|---|---|---|---|---|
| 1 | 0:00-0:07 | C1: **Kenneth's own** reveal card, held, slow 3% push-in | My actual result | "[his italic line under the primary archetype, read word for word]. That's what it said about me." |
| 2 | 0:07-0:18 | C2: entry screen | REVEAL · BUILD · PROVE | "I'm Kenneth. I built Alt. Ego by myself. It tells you who you are, then builds a plan around it." |
| 3 | 0:18-0:21 | C2: tap Begin Initiation | Free web beta · alt-ego.org | "It's live now as a free web beta." |
| 4 | 0:21-0:32 | C3: prompt 1 typed live (about 5s), prompts 2-8 speed-ramped | 8 open questions · demo account | "You start with eight open questions, and you answer in your own words." |
| 5 | 0:32-0:42 | C4: first dilemma held 1.5s, the rest ramped | Then either/or choices | "Then a set of either or choices. The whole thing takes about 25 minutes." |
| 6 | 0:42-0:58 | C5: reveal animation; primary, then secondary, then shadow | Primary · Secondary · Shadow | "At the end it names three things. Your primary archetype, your secondary, and your shadow, the part you'd rather not hear." |
| 7 | 0:58-1:08 | C6: Origin Card preview, themes Ink / Paper / Glow, tap Share | Origin Card | "Every result comes with a card made for your Story, with a link to share." |
| 8 | 1:08-1:13 | C7: worlds picker | Astra · Higher-Self · Brotherhood | "Then you enter three worlds." |
| 9 | 1:13-1:21 | C8: fit check on Home: Fits / Sort of / Not me, then Send | 3 taps | "First it asks if it got you right. Three taps, and that's how the test gets more accurate." |
| 10 | 1:21-1:38 | BUILD: Home tiles (4s), Higher-Self Today (4s), Hexagon radar drawing in (5s), gym plan (4s) | BUILD | "The result doesn't stay a label. It becomes a seven phase pathway, one focus for today, routines and training matched to you, and a hexagon across six parts of your life." |
| 11 | 1:38-1:53 | PROVE: Brotherhood Roll ("someone has to name you."), the forming note, the dock | PROVE · forming, not open yet | "Brotherhood is small groups that hold each other to the plan. It's built, not open yet. Nobody gets on this list by performing. Someone has to name you." |
| 12 | 1:53-2:00 | C13: end card (leap mark on ink) | alt-ego.org · Live since Oct 4 · 14 started · 5 finished | "Live since October 4. Fourteen people started, five finished. alt-ego.org." |

**Voiceover:** about 225 words, about 113 wpm.
**Leave out:** the words AI, self-improvement and best version; the Mentor tab; the birth or chart step; any rank or count; all of Astra (the Mentor tab is in its subnav, and astrology terms hurt with speedrun).
**End card numbers must match the submitted forms exactly.** If 10-21 changes them, change both.

## 2. Capture list (PRISM scripts these with Playwright once RAM allows)

**Setup**
- Chromium at 390×844, DPR 3, `recordVideo` at 780×1688.
- **Test a 3-second clip first.** If it comes out soft, record on an iPhone instead (1170×2532).
- Keep e2e-intake's `route('**/api/events', abort)` so demo runs never pollute the 14/5 funnel. Non-negotiable.
- No `?debug=1`.

**Pre-capture checks (all must pass)**
- The build contains `e5e2b25`: "47 active", "3rd of 12" and "Marcus" all return 0 outside `*_DEMO_UNUSED`.
- The flow log reads `birth-optional (P2)`.
- If capturing on prod, the SIGN OUT pill doesn't cover content at 390px.
- Em dashes in visible copy (Today's Insight) are fixed or out of frame.

**Captures**
- **C1, Kenneth's reveal.** Prod, signed in by Kenneth in a headed window. `showScreen('reveal')`, then scroll `.reveal-archetype`. Never show the email or the account chooser. Delete the saved session state after. Fallback: an iPhone screen recording.
- **C2-C5.** Local, e2e LOCAL mode, on a demo account with answers Kenneth approves (labelled "demo account").
  - Prompt 1 typed at 40ms per key. Prompts 2-8 at least 1s each.
  - Hold the first dilemma 1.5s.
  - Full reveal animation, then primary, secondary and shadow at about 2s each.
- **C6.**
  - `.origin-theme[data-origin-theme=ink|paper|glow]` at 1.2s gaps, then `#origin-share-btn`.
  - Never click `#origin-unlock`.
  - Fallback: `deck/sample-origin-card-ink.png`, labelled "Sample".
- **C7.** `text=/enter your worlds/i`, hold 3s.
- **C8.** `switchWorld('home')`: tiles, then `#fit-check` choices, then `#fit-check-send`.
- **C9 and C10.** `.mobile-tab[data-world="higher"]`, then `goTo('higher','hexagon')`, recorded from the click.
- **C11 (optional).** `goTo('higher','gym')` → `generateTrainingPlan()`.
- **C12.**
  - `goTo('brotherhood','roll')`: hold on the "someone has to name you." note, `#bh-scope-why` and `#bh-dock`.
  - The House sub-tab is honest as of `e5e2b25` ("forming", empty feed, "No Elders yet"). Still, keep it out of the 2:00 cut.
- **C13.** End card built in CapCut or Canva from the leap-mark SVG.

## 3. Cut notes

**16:9 (YC + speedrun)**
- 1920×1080, ink background, phone centered at about 960px tall.
- Beat label rail on the left. Captions of 2 lines max, about 48px.
- Long holds, original audio only, hard stop at 2:00.
- Unlisted on Kenneth's YouTube: "Alt. Ego: product demo". The link goes in YC's "Link to the product".

**9:16 (invites + Kenneth's personal IG)**
- 60-75s: drop beats 3 and 8, ramp harder.
- Median shot 2.0-3.5s, text overlay throughout.
- End card with no numbers, just alt-ego.org, and `?via=kenneth-ep<N>` in the caption.

**Finishing in CapCut (both cuts)**
- Ramps of 1x→5x→1x.
- J-cuts at 0:42, 1:21 and 1:38.
- Captions corrected word for word.
- VO at about -14 LUFS.
- No grade.

## 4. What a reviewer must understand by 0:30

1. It names who you are, then turns that into a plan (REVEAL · BUILD · PROVE).
2. It's live and real: Kenneth's own result, real phone screens, a free beta.
3. One founder built it, and the result is the start, not the end.

## Open (Kenneth)

- **Show your own shadow line in beat 1?** Unlisted links get forwarded. The fallback is the primary archetype name only.
- **Demo account vs your own real run for C3-C12.**
