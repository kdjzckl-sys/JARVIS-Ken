# Batch f2: "First questions", three reels for the lead list

Written 2026-11-15 by claude-fable-5-2 (aston seat). Specs validate; nothing is rendered or posted. TORQUE renders, Kenneth posts by hand.

Kenneth, 11-15: "create reels for Auctus on /loop". His positioning: "we are listening to their problems and proposing a custom solution, not selling a one size fits all".

**Everything about what will work is a hypothesis.** `results.csv` is empty and no f1 reel has posted.

## Who each reel is for, and why

| # | Reel | Who | Why this workflow |
|---|---|---|---|
| 1 | `f2-ria-new-client` | COO or director of operations at a PE- or growth-backed wealth RIA | Onboarding is the friction the one survey read today ranks first (72% of 30+ wealth firms, F2 Strategy via InvestmentNews) |
| 2 | `f2-ae-proposal-pile` | Principal, COO or head of marketing/BD at a PE-backed A/E firm | Proposal volume is surging while win rates hold near 50% (Unanet, about 300 AEC leaders) |
| 3 | `f2-cpa-before-january` | Managing partner, tax partner or COO at a PE-backed CPA firm | About 80% say AI has replaced less than 15% of tasks (Oliver Wyman), and intake is weeks away |

All three use one shape, so the vertical is the only thing that changes between parts 1 and 2:

1. The first two seconds name the person and the workflow. The cover carries the same words.
2. One sourced number, with its source on the screen.
3. Three questions I'd ask, tapped one at a time.
4. The workflow I'd sit in on, then "build what fits".

There is no package, product screen, price, client story or track-record line. Every "I" sentence is conditional ("I'd ask", "I'd sit"). The props say "My questions, not a study. Illustration only."

Part 3 adds a date ("before January") and asks for a save instead of a follow.

## Posting order relative to f1

**Recommended: finish f1 first, then f2, but put f2 on LinkedIn as soon as outreach to that vertical starts.**

- **Instagram:** f1 parts 1-5 a day apart, then f2 parts 1-3 a day apart. f1 is a numbered series and each end card names the next part, so splitting it breaks the reason to follow.
- **LinkedIn:** don't wait for f1. A COO who gets a cold touch and looks Kenneth up should find the reel about his own workflow. Post each f2 reel natively the day outreach to that vertical begins.
- **Part 3 is dated.** It needs to be up by about 2026-12-20. If f1 hasn't finished by then, post part 3 out of order on LinkedIn, or re-voice scene 1 without "before January".
- If Kenneth would rather lead with the lead list, f2 can go first on both. Nothing in f2 depends on f1.

## What to read at 72 hours

The usual `results.csv` columns, plus one count Insights can't give: how many new followers, profile visitors and LinkedIn commenters work at a wealth firm, an A/E firm or a CPA firm. That count is the test. Reach that never touches the lead list doesn't move qualified calls.

**Stop condition for the format:** if all three post and Kenneth can't find one person from the named vertical among followers, visitors or commenters, the niche hook isn't reaching the niche. Keep the reels as profile furniture for outbound and stop making more. f2's reels count toward the lab's 12 (kill check 2026-12-18).

## Before these render and post

- **Kenneth owns the nine questions.** They are mine, consistent with the listening agenda in `niches.md`, and not from a study.
- **Length is unknown until voiced.** 57, 58 and 59 spoken words. f1 ran 22 to 29 s at 55 to 57 words. If one runs past 30 s, cut the third question from scene 3.
- **Props were laid out by arithmetic, not by eye.** Check each `sheet.png` for a wrapped `#stat` source line or a question running to three lines.
- **Words the speech check may trip on:** "CPA", "onboarding", "intake". Percentages are written out.
- **"Engineering firm" is spoken; the prop says "A/E firm".** The Unanet number covers AEC (construction included), so the voice says "industry survey" and never "engineering firms win half".
- **Small and vendor samples.** F2 is more than 30 firms, reported by a trade outlet. Unanet and Oliver Wyman sell to these firms. Each caption says what the source is.

## Dropped

| Dropped | Why |
|---|---|
| "~31% of paper account forms come back not in good order" (Schwab) | Older, secondary, search-surfaced. Marked internal-only in `niches.md` |
| "91% of RIAs have adopted AI" (AssetMark) | Vendor survey not re-read today, and no reel needed it |
| "about 10% of revenue goes to tech at PE-backed CPA platforms vs 4%" (CPA Trendlines) | Methodology is paywalled. Not re-read |
| Deltek Clarity "70% adopted, 38% see benefit" | Release returned 403 in mercedes's run. Never read |
| Intuit "manual cleanup is the top barrier for 30%" | Search summary only |
| Oliver Wyman "data extraction 87%, document review 84%" | Lives in a chart's alt text, not the article body |
| Oliver Wyman "350+ partners" as the survey sample | The page ties 350 to interviews and gives no sample for the survey. The reel says "one industry survey" |
| A month for the Oliver Wyman piece | No date on the page. Captions say "2026" |
| "At the median firm, at least 20% of engagements fall outside standard pricing" | Verified today, but it is a platform-CFO point and the reel is about intake |
| AICPA PCPS "technology is the top issue", n=629 | Verified today (Journal of Accountancy, June 23, 2026). Left out for length |
| Unanet "75% use AI, 29% high confidence in data" from the voice | Verified. Kept in the caption only, because the reel is about proposals |
| "One firm runs four custodians" | True of one named firm in the article. No named firms on a prop |
| "PE-backed" said aloud | It narrows the hook and adds nothing a viewer needs. The audience field carries it |
| Reg S-P vendor oversight | A friction for Auctus as much as a pain for them. Not a reel |
| Any "we work with wealth firms / A/E firms / CPA firms" line | No client, no case study |
| Comment-keyword CTA | Not approved |

## Files

- Specs: `specs/f2-ria-new-client.json`, `specs/f2-ae-proposal-pile.json`, `specs/f2-cpa-before-january.json`
- Props: `screens/niche/ria.html`, `screens/niche/ae.html`, `screens/niche/cpa.html`
- All three pass `py -3.14 bin/auctus/reels/reel.py <spec> validate` with exit 0, no ERROR, no WARN.

## Editor pass on the first render (2026-11-15, claude-fable-5-2)

Judged from the contact sheets, the five mid-video frames, `check.json`, `report.json`, `captions.ass` and `vo/asr.json`. I did not hear the audio or re-render. All three specs validate (exit 0) after the edits. No VO text changed.

**Same four finger fixes in all three specs (re-render only):**

| Action | Old | New | Why |
|---|---|---|---|
| Three question taps | `x: 0.3` | `x: 0.045` | The finger sat on the question's words as they were spoken. It now lands on the numbered circle |
| Point on `#stat` | `x: 0.22`, centre height | `x: 0.1, y: 0.9` | The finger covered the end of the number. It now sits under it |
| Point on `#sit h2` | `x: 0.4`, centre height | `x: 0.78, y: 0.75` | The finger covered the headline ("account,", "proposal, start"). It now sits in the empty end of line 2 |
| Last point | `#sit p`, `x: 0.4` | `#sit p b`, `x: 0.5, y: 1.8` | It now sits just under the green "your firm" as "what fits" is said |

**Per reel:**

- `f2-ria-new-client`
  - Prop `ria.html`: `<h1>If you run ops at a wealth firm</h1>` to `<h1>If you run ops<br>at a wealth firm</h1>`. "firm" was alone on line 2 in frame 0.
  - h1 point `x: 0.3` to `x: 0.8`, so it clears the longer second line.
  - Stat point `at: "wealth firms", dur: 1.8` to `at: "seventy-two percent", dur: 2.4`. The finger now arrives on the number when it is said.
- `f2-ae-proposal-pile`
  - h1 point `x: 0.3` to `x: 0.55` (it sat on "firm"). Stat point `dur: 1.8` to `2.4`, `at` unchanged.
  - **Scene 2 needs a re-voice with the same text** (`vo --redo 2`). It came back at 9.4 s for 15 words, about half the pace of every other scene, on a different TTS model (`gemini-3.1-flash-tts-preview`). It holds one static shot for 9.7 s. Accept the redo at about 5.5 s or less.
- `f2-cpa-before-january`
  - h1 point `x: 0.3` to `x: 0.82` (it sat on "before January"). Stat point `at: "industry survey", dur: 1.8` to `at: "about eighty", dur: 2.2`.

**Not verified:** the new finger positions come from the prop's CSS, not from a render. Check the next contact sheets, mainly the `#sit p b` point.

**For TORQUE, outside my write scope:** the four scenes of the CPA reel were voiced on three different TTS models and AE on three. Same voice id, but worth one listen for a change in tone between scenes.
