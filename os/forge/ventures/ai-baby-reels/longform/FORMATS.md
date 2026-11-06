# Nap Time Network: long-form formats (YouTube, 16:9)

**Written:** 2026-11-06 (creative lane). **Authority:** STRATEGY section 5 (weekly 6-8 min Diaper & Co. episode from the week of 11-16, new scenes only, never a compilation, only if the day-7 floor is met) and `decisions/2026-11-04-ai-baby-reels-autonomous.md`. **Stack:** free only, per Kenneth 2026-11-06 ("Use free video generation for now"): Cloudflare FLUX.1-schnell stills, Remotion motion and captions, free Gemini TTS, `$0` in `spend.log`. Nothing here posts anything.

## 1. The one long-form format: `diaper-and-co-longform`

A numbered "special" of Diaper & Co. Series `diaper-and-co-longform`, template `longform-episode`, aspect `16:9`, platform `youtube_longform` only, id `abr-YYYYMMDD-L0N`. Five specs exist in `scripts/`:

| Ep | Spec | Plan date (Wed) | Title | Cast | Length | Beats |
|---|---|---|---|---|---|---|
| 1 | `abr-20261118-L01` | 2026-11-18 | The Q4 Reckoning | barry, gus, lolo | 6:36 | 51 |
| 2 | `abr-20261125-L02` | 2026-11-25 | Margot Visits the Office | margot, barry, gus | 6:12 | 52 |
| 3 | `abr-20261202-L03` | 2026-12-02 | The Rebrand | barry, gus, lolo | 6:10 | 52 |
| 4 | `abr-20261209-L04` | 2026-12-09 | Gus's Big Promotion | gus, barry, lolo | 6:09 | 49 |
| 5 | `abr-20261216-L05` | 2026-12-16 | The Year in Review | barry, margot, lolo | 6:47 | 51 |

Plan dates are the first-post slot if the gate below is open that week. A missed week slides the whole queue by a week; episodes never post back to back to catch up.

### Structure (every episode)
1. **Cold open (2 beats, narrator).** "Previously, at Diaper and Co." recaps one-line callbacks to the reels, then a one-line promise for tonight. Establishing shots only, no cast on screen.
2. **Title card (4 s).** `DIAPER & CO.  EPISODE N: <TITLE>`.
3. **Four acts, one location each** (boardroom, office, breakroom, boardroom). Each act has a complication that escalates twice and a Lolo "Noted. In crayon." beat that closes it.
4. **Silent beats (4-5 s, 4 to 6 per episode).** A visual gag or reaction with no dialog. They carry the pacing and give the Remotion Ken-Burns something to do.
5. **Tag (1 beat, narrator).** One line that teases the next episode and ends on a callback.

### Hard format rules
- **New scenes only.** No frame, clip, line or audio from a reel is reused. The reels are source material for characters, running gags and one-line recaps, never footage. This is the line between an episode and a compilation (STRATEGY section 6, inauthentic-content defenses).
- **Cast of at most 3 on screen** (schema), plus the optional `narrator` voice on cold open and tag. The off-camera `interviewer` never appears in long-form.
- **Word rate.** Every dialog beat is at most 1.8 words per second. These four average 1.4 to 1.43 overall, because Barry and Lolo are slow on purpose and reaction beats are floored at 5.5 s.
- **Length.** 360-480 s, which is STRATEGY's 6-8 minutes. All four are 6:09 to 6:36, so there is no room to trim below the 6-minute floor; cut a silent beat only after adding a dialog beat.
- **Hook.** 8 words or fewer, on screen from frame 1 of the cold open; frame 1 is an establishing shot, not a talking head.
- **Captions.** Burned in, `nap-bold`, 4 words per line, lower third. Generator captions off.
- **Music.** Mode `none`. The only bed on box is the Auctus brand bed, which LAUNCH.md already flags to replace. Set a venture bed here when one exists.
- **Voices.** Same locked voices as the reels (registry), plus `narrator` (neutral warm adult, not a baby). `voice_id` stays null in the spec until the registry lock; the free path falls back to Gemini TTS (`pipeline/voices.json`).
- **Look.** Global style line from `contracts/characters.md` with the last clause swapped to `16:9 widescreen framing`. Verbatim look prompts, no paraphrase.

## 2. Compliance (identical to the reels, nothing relaxed)
- Wholesome only. No peril, injury, distress, illness, abuse or punishment. Standing and seated poses only: no climbing, no stacking, nobody on a ledge. Fully clothed, no bath, diaper-only or swimwear, no crib or sleeping shots (a nap is a joke about meetings, never a picture of a child asleep).
- No real child, celebrity or real-person likeness, voice or audio. No real brands in dialog or prompts beyond the generic word "LinkedIn" already used in the reels, no logos. No politics, religion, alcohol, drugs, weapons or begging. Stylized 3D, never photoreal.
- **Disclosure.** `#AIgenerated` in hashtags, description opens "AI-generated comedy", YouTube altered/synthetic = yes, `made_for_kids` false. Adult-audience metadata only.
- **Inauthentic-content defenses.** Unique `premise_key`, `similarity_max` recorded (0.004-0.013 vs the previous 20 specs), three series in rotation, Kenneth's review (first 20 reels need him; he also reviews each long-form before approval).
- Compliance booleans are `null` in the specs. The gate judge fills them; nothing here self-certifies.

## 3. Gate to post (all must hold the week of the plan date)
1. Day-7 floor met (STRATEGY section 9: 10,000+ cumulative views, one reel at 2,000+, 0 strikes). The Kill check on 2026-11-18 is the same day as Ep 1: if the day-14 floor is missed, the venture parks and these four stay `scripted`.
2. No `queue/PAUSE.youtube` file.
3. Spec reaches `gated` (judge) then `approved` (`reviewed_by: kenneth`), sha256-bound render, then `build/distribution/enqueue.mjs <id>`.
4. Upload-Post or the YouTube adapter has passed Ultron's audit for `youtube_longform`.

## 4. Callback map (what each episode borrows from the library)
| Episode | Callbacks (reel ids) |
|---|---|
| Ep 1 Q4 Reckoning | Q3 earnings call `abr-20261107-02`, copier `abr-20261109-02`, HR hearing `abr-20261110-02`, missing cracker `abr-20261114-02` |
| Ep 2 Margot Visits | highchair joke `abr-20261116-01`, missing cracker `abr-20261114-02`, Margot's pod format `nap-time-pod` |
| Ep 3 The Rebrand | org chart `abr-20261125-02`, corner office `abr-20261127-02`, copier `abr-20261109-02`, email signature `abr-20261129-02` |
| Ep 4 Promotion | gold-sticker bonus `abr-20261201-02`, the raise question `abr-20261108-02` (Street Smalls), LinkedIn promotion `abr-20261109-01`, the Ep 3 logo |
| Ep 5 Year in Review | Q3 earnings call `abr-20261107-02`, copier `abr-20261109-02`, missing cracker `abr-20261114-02`, corner office `abr-20261127-02`, gold sticker `abr-20261201-02`, Ep 4 Gus laminating |

Run order matters for the "Previously" lines: post Ep 1 after the reels it recalls, and Ep 3 and Ep 4 only after the reels they name have posted.

## 5. Production notes and risks
- **Render cost is the constraint, not money.** The measured free path was 461 s of Remotion for a 22 s, 5-beat vertical reel at concurrency 1 (`pipeline/README.md`). Long-form is about 17x the footage and about 10x the stills (about 50 beats). That is a multi-hour render on this box, so one episode at a time, in chunks, with the RAM gate (>= 1.5 GB free) and C: space checked first. 16:9 has not been measured; do not promise a render time until `make.mjs` has run one.
- **No lip-sync on the free path.** Every beat is a still with Ken-Burns and a voiceover, and the free FLUX path has no reference image, so faces drift between beats (`pipeline/README.md`). Six minutes of that is the highest inauthentic-content exposure in the whole plan (R5's "channel-level demonetization" dissent in STRATEGY section 1). The specs are written so a paid upgrade is only a re-render: `cost_ceiling_usd` is 0 now (spend stays $0), and the hero-clip cap does not apply to 16:9, so Kenneth can raise the ceiling (max 15) and flip chosen beats to `hero_clip` later without touching the script.
- **Dialog density is deliberately low** (about 1.4 w/s) so the render is not all talking-head Ken-Burns; the 4-6 silent beats per episode are where the Remotion motion work should go.
- **Scheduling vs the strategy.** STRATEGY asks for a 6-8 min episode per week. Four episodes cover 11-18 to 12-09 with a one-week buffer if a week is skipped. Season 2 scripts should wait for the day-30 read (2026-12-04) and the winning-series call.
