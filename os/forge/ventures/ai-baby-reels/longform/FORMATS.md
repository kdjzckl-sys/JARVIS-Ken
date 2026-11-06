# Nap Time Network: long-form formats (YouTube, 16:9)

**Written:** 2026-11-06 (creative lane). **Authority:** STRATEGY section 5 (weekly 6-8 min Diaper & Co. episode from the week of 11-16, new scenes only, never a compilation, only if the day-7 floor is met) and `decisions/2026-11-04-ai-baby-reels-autonomous.md`. **Stack:** free only, per Kenneth 2026-11-06 ("Use free video generation for now"): Cloudflare FLUX.1-schnell stills, Remotion motion and captions, free Gemini TTS, `$0` in `spend.log`. Nothing here posts anything.

## 1. The one long-form format: `diaper-and-co-longform`

A numbered "special" of Diaper & Co. Series `diaper-and-co-longform`, template `longform-episode`, aspect `16:9`, platform `youtube_longform` only, id `abr-YYYYMMDD-L0N`. Five specs exist in `scripts/`:

| Ep | Spec | Plan date (Wed) | Title | Cast | Length | Beats |
|---|---|---|---|---|---|---|
| 1 | `abr-20261118-L01` | 2026-11-18 | The Q4 Reckoning | barry, gus, lolo | 6:41 | 60 |
| 2 | `abr-20261125-L02` | 2026-11-25 | Margot Visits the Office | margot, barry, gus | 6:07 | 60 |
| 3 | `abr-20261202-L03` | 2026-12-02 | The Rebrand | barry, gus, lolo | 6:13 | 57 |
| 4 | `abr-20261209-L04` | 2026-12-09 | Gus's Big Promotion | gus, barry, lolo | 6:15 | 60 |
| 5 | `abr-20261216-L05` | 2026-12-16 | The Year in Review | barry, margot, lolo | 6:09 | 60 |

**Editor pass 2026-11-06 (Opus), then gated.** 77 beats were touched across the five. Shot prompts that put a small prop or fingers in the hands (bottle sips, sippy cups, cards, crayons in a fist, finger counts, thumbs up, stamping) now set the prop on the table or show a face or arm pose instead. Flat or confusing lines were rewritten: L01's copier math is now $12 against $600, L02's cold-open narrator no longer repeats the L01 tag, L03's tagline is now "In seven words" (it is seven words, and it calls back to "seven"), L04's 400 days replaces "eleven months", L05's Margot is no longer "the only guest", and L05 says "Respectfully?" once fewer. On L01's first run the judge flagged peril ("HR hearing", "quietly menacing", "I was nervous") and manipulation (hiding costs from the audit, "Do not ask seven what"). Those were rewritten in all five specs: a performance review, "They were for morale", "I feel very strongly about seven" and "Tell them the truth". After that, all five passed `build/gate/gate.mjs` (Opus judge) and are `gated`.

Plan dates are the first-post slot if the gate below is open that week. A missed week slides the whole queue by a week; episodes never post back to back to catch up.

**Rewritten 2026-11-06 (Opus creative pass).** Each episode now has one comic engine that a cold open sets up and the last act pays off:
- **L01:** snack spending is up 400 percent, so Barry pivots to a snack company. The cause turns out to be Gus's 900 replacement crackers, which leads to "Seven." and "Seven what?"
- **L02:** Barry is media-trained into saying nothing, so Margot interviews Gus, who says everything.
- **L03:** the rebrand produces a dot, 92 pages and a sad cracker, and the company is still called Diaper & Co.
- **L04:** Barry runs Gus's promotion like an acquisition, and Gus negotiates with the street's advice.
- **L05:** Margot hosts the year in review on a one-sticker awards budget.

Running threads carry across episodes: the 900 crackers (888 by L05), "seven", the dot, the sad-cracker logo, the two pencils, and "I would like to pivot". All five specs are back at `scripted`, because the earlier gate verdicts covered text that no longer exists.

### Structure (every episode)
1. **Cold open (5-8 beats, cast).** A self-contained gag in media res that sets the episode's premise and ends on a button. Frame 1 is a cast member mid-line next to a visual contradiction, with the hook on screen. The two strongest cold opens are the vertical clips (`CLIPS.md`).
2. **Title card (4 s).** `DIAPER & CO.  EPISODE N: <TITLE>`. A narrator line may sit just before it (L01 uses a countdown clock: 59, 40 and 20 minutes until the board).
3. **Four acts, one location each** (boardroom, office, breakroom, boardroom; in L05, act 1 is the breakroom party). Each act escalates one complication at least twice and closes on a button. "Noted. In crayon." is capped at 1-2 per episode so it stays a button and never becomes filler.
4. **Silent beats (4-4.5 s, 2 to 3 per episode).** A visual gag or reaction with no dialog. These are fewer than before, because the time went to jokes. Where a gag allows it, the silent beat is an insert shot with no cast, such as the name-tag chairs, the cracker wall, the dot, the logo poster, the two pencils or the party hats. The narrator's establishing and clock beats are also cast-free. Cast-free shots cannot drift off-model.
5. **Tag (1 beat, narrator).** One line that teases the next episode and ends on a callback.

### Hard format rules
- **New scenes only.** No frame, clip, line or audio from a reel is reused. The reels are source material for characters, running gags and one-line recaps, never footage. This is the line between an episode and a compilation (STRATEGY section 6, inauthentic-content defenses).
- **Cast of at most 3 on screen** (schema), plus the optional `narrator` voice on cold open and tag. The off-camera `interviewer` never appears in long-form.
- **Word rate.** Every dialog beat is at most 1.8 words per second. Beats are timed at 1.6 w/s, and a marked deadpan pause adds 0.8 s, so the five average 1.51 to 1.55 overall. Gemini TTS speaks at roughly 2.5 w/s, so each line keeps about 1-2 s of air after it for the reaction. Spoken beats are floored at 2.6 s, and no beat exceeds 12 s (the schema cap).
- **Length.** 360-480 s, which is STRATEGY's 6-8 minutes. The five run 6:06 to 6:43. L02 (366.4 s) and L05 (367.5 s) sit close to the floor, and L01, L02, L04 and L05 are at the 60-beat schema cap, so add words to a line before cutting a beat. `build/creative/validate.mjs` enforces this window. `build/gate/gate.mjs` does not, because it has no long-form entry in `SERIES_LIMITS`.
- **Hook.** 8 words or fewer, on screen from frame 1 of the cold open. Frame 1 is a single cast member mid-line in a centred close-up, with the visual contradiction in the shot.
- **Shot prompts (FLUX.1-schnell, text-only, no seed, no reference).** The pipeline prepends the style line and each character's verbatim look, and `jarvis-reels/stills.mjs` appends its own suffix, which includes "single centred subject" and "no text". So each shot prompt is composition, then action and expression, then setting, at about 18-23 words. It follows these rules:
  - It never names a character, because FLUX does not know "Barry". Two-shots use look handles such as "the teal-cardigan boy on the left" and "the lavender-blazer girl on the right".
  - It has at most 2 characters, because every extra look costs about 45-90 words of prompt.
  - Most shots are single-character, face-centred close-ups or medium shots. The 1024x1024 still is centre-cropped to 16:9, so anything at the top or bottom of the square is lost.
  - It never relies on legible text, signs or crowds. Any text goes in `onscreen_text`.
  - It never asks for a small object held close in the hands.
- **Captions.** Burned in, `nap-bold`, 4 words per line, lower third. Generator captions off.
- **Music.** Mode `none`. The only bed on box is the Auctus brand bed, which LAUNCH.md already flags to replace. Set a venture bed here when one exists.
- **Voices.** Same locked voices as the reels (registry), plus `narrator` (neutral warm adult, not a baby). `voice_id` stays null in the spec until the registry lock; the free path falls back to Gemini TTS (`pipeline/voices.json`).
- **Look.** Global style line from `contracts/characters.md` with the last clause swapped to `16:9 widescreen framing`. Verbatim look prompts, no paraphrase.

## 2. Compliance (identical to the reels, nothing relaxed)
- Wholesome only. No peril, injury, distress, illness, abuse or punishment. Standing and seated poses only: no climbing, no stacking, nobody on a ledge. Fully clothed, no bath, diaper-only or swimwear, no crib or sleeping shots (a nap is a joke about meetings, never a picture of a child asleep).
- No real child, celebrity or real-person likeness, voice or audio. No real brands in dialog or prompts beyond the generic word "LinkedIn" already used in the reels, no logos. No politics, religion, alcohol, drugs, weapons or begging. Stylized 3D, never photoreal.
- **Disclosure.** `#AIgenerated` in hashtags, description opens "AI-generated comedy", YouTube altered/synthetic = yes, `made_for_kids` false. Adult-audience metadata only.
- **Inauthentic-content defenses.** Unique `premise_key`, `similarity_max` recorded (0.003-0.019 vs the previous 20 specs after the 2026-11-06 rewrite), no reel line reused verbatim (only the character-bible catchphrases recur), three series in rotation, Kenneth's review (first 20 reels need him; he also reviews each long-form before approval).
- Compliance booleans are `null` in the specs. The gate judge fills them; nothing here self-certifies.

## 3. Gate to post (all must hold the week of the plan date)
1. Day-7 floor met (STRATEGY section 9: 10,000+ cumulative views, one reel at 2,000+, 0 strikes). The Kill check on 2026-11-18 is the same day as Ep 1: if the day-14 floor is missed, the venture parks and these four stay `scripted`.
2. No `queue/PAUSE.youtube` file.
3. Spec reaches `gated` (judge) then `approved` (`reviewed_by: kenneth`), sha256-bound render, then `build/distribution/enqueue.mjs <id>`.
4. Upload-Post or the YouTube adapter has passed Ultron's audit for `youtube_longform`.

## 4. Callback map (what each episode borrows from the library)
| Episode | Callbacks (reel ids) |
|---|---|
| Ep 1 Q4 Reckoning | copier `abr-20261109-02`, HR hearing `abr-20261110-02` (Barry asleep), missing cracker `abr-20261114-02` (paid off as Gus's 900 replacement crackers) |
| Ep 2 Margot Visits | highchair `abr-20261116-01`, Ep 1's 900 crackers and "seven", Margot's pod format `nap-time-pod` |
| Ep 3 The Rebrand | Ep 2's podcast leak, copier `abr-20261109-02`, email signature `abr-20261129-02` (capped at three lines), gold-sticker bonus `abr-20261201-02` |
| Ep 4 Promotion | the raise advice `abr-20261108-02` (the "man on the street" was Gus), Senior Intern post `abr-20261109-01`, budget freeze `abr-20261121-02`, Ep 3's sad-cracker logo, Ep 2's 386 days |
| Ep 5 Year in Review | Q3 earnings call `abr-20261107-02`, copier `abr-20261109-02`, Ep 1's "seven" and crackers (888 left), Ep 3's dot, Ep 2's Guest of the Year (Gus), Ep 2's "pivot" |

Run order matters for the callbacks. Post Ep 1 after the reels it recalls. Post Ep 3 only after `abr-20261129-02` and `abr-20261201-02` have posted, and Ep 4 only after `abr-20261121-02`. The episodes call back to each other, so they must post in order.

## 5. Production notes and risks
- **Render cost is the constraint, not money.** The measured free path was 461 s of Remotion for a 22 s, 5-beat vertical reel at concurrency 1 (`pipeline/README.md`). Long-form is about 17x the footage and about 10x the stills (about 50 beats). That is a multi-hour render on this box, so one episode at a time, in chunks, with the RAM gate (>= 1.5 GB free) and C: space checked first. 16:9 has not been measured; do not promise a render time until `make.mjs` has run one.
- **No lip-sync on the free path.** Every beat is a still with Ken-Burns and a voiceover, and the free FLUX path has no reference image, so faces drift between beats (`pipeline/README.md`). Six minutes of that is the highest inauthentic-content exposure in the whole plan (R5's "channel-level demonetization" dissent in STRATEGY section 1). The specs are written so a paid upgrade is only a re-render: `cost_ceiling_usd` is 0 now (spend stays $0), and the hero-clip cap does not apply to 16:9, so Kenneth can raise the ceiling (max 15) and flip chosen beats to `hero_clip` later without touching the script.
- **Dialog density** is about 1.53 w/s, timed so each line keeps reaction air after the TTS. The cast-free insert and narrator beats (4-9 per episode) are where the Remotion motion work should go, because they cannot drift off-model.
- **Scheduling vs the strategy.** STRATEGY asks for a 6-8 min episode per week. Four episodes cover 11-18 to 12-09 with a one-week buffer if a week is skipped. Season 2 scripts should wait for the day-30 read (2026-12-04) and the winning-series call.
