# Reel series continuation x3 (2026-10-19)

Drafted by midas for PRISM; saved and checked by PRISM. **Kenneth builds and films. Nothing posts.**
Alt. Ego's own reel family (`os/altego/reels/`), never Reel Studio templates.
Copy sources (read-only): `alt-ego-app.html` `ARCHETYPES` (warrior/hero/lover/jester), `ARCHETYPE_CAREER_TRACKS.warrior`, the fit-check markup, `renderCareerOutlook`.
`areas/content/altego/performance.jsonl` = 0 rows on 10-19, so every audience number is UNMEASURED.

## Why these three
- The 10-16 stress test (`marketing/2026-10-16-reel-stress-test/REPORT.md`) ranked format A (identity quiz) first and C (identity + product angle) best single cut. It also noted that A and C had no spare cut.
- Reels 1 and 2 are those spare cuts. Reel 3 carries C's question onto Kenneth's personal IG.
- **Timing:** Reels 1 and 2 are RESERVES. Post them after the 10-day @altdotego test reads (day 13), or tag them on their own and leave them out of the read. They are not for use mid-test.

| # | Slug | Continues | Lane | Length |
|---|---|---|---|---|
| 1 | bad-week | `2026-10-08b-which-one` (format A) + `shadow-pairs` lines | @altdotego | 15.0s |
| 2 | warrior-hired-for | `2026-10-14-angle-b-magician` (format C) | @altdotego | 15.0s |
| 3 | did-it-get-me-right | angle-b's question + founder scripts 01/21 | Kenneth personal IG | ~30s |

---

## Reel 1: "bad week" (format A, identity quiz)

**Continues:** which-one has the same build-up list, "comment your number" beat and end line. Which-one ran 18.0s and lost points for length (H04b), so this one is 15.0s (les-00001). It uses the four archetypes no reel has used yet.

**Frame 1** (native caption, black pill): `four people on a bad week. one of them is you. pick a number before the last card.`
SEGS (30fps, 450f): hook 105 / row 60 x4 / all 45 / end 60.

| Time | Segment | On screen |
|---|---|---|
| 0.0-3.5 | hook | Caption centered at top:640, light grade (#EEEAE2) |
| 3.5-5.5 | row 1 | Kicker "ASTRA · SHADOW MAP". Circle "1": THE WARRIOR, "Skips the rest day. Calls it discipline." |
| 5.5-7.5 | row 2 | Row 1 dims to 0.28. THE HERO, "Hits the goal. Moves the line that night." |
| 7.5-9.5 | row 3 | THE LOVER, "Chases the feeling. Loses the person." |
| 9.5-11.5 | row 4 | THE JESTER, "Makes it a joke so nobody asks." |
| 11.5-13.0 | all | All four lit. Pill at y 1300: "comment your number. tag your 3." |
| 13.0-15.0 | end | "Find out which one you are. Not which one you'd pick." Mark + ALT. EGO + "take the free read, link in bio" |

Each row line paraphrases that archetype's `shadow_watch` text:
- Warrior: "punishing yourself in the name of discipline"
- Hero: "mistaking the next milestone for arrival"
- Lover: "chasing the feeling instead of the relationship"
- Jester: "deflecting truth with a joke"

**Build (no filming, about 15 min + render):**
- Copy `2026-10-08b-which-one/` to `2026-10-19-bad-week/`.
- In `scene.mjs`, change DATA.rows, SEGS, the hook and the kicker. Keep the 4-row layout (top 430 + i*215).
- Run `build.sh`, which regenerates `out/timeline.json` so the kicks land on the new cuts.
- Reuse which-one's `audio.json`.
- LEDGER checks: 1080x1920, -14 ±0.3 LUFS, true peak ≤ -2.5 dBTP, copy inside y 330-1450 / x 90-990.

**Caption:**
```
four people on a bad week. one of them is you.
comment your number. tag the friend who's a 4.
the free read tells you which one you are, not which one you'd pick. link in bio.

#archetypes #shadowself #selfawareness #altego
```
- **First comment:** "be honest. which number showed up this week?"
- **Tag:** `?via=altdotego-ep<N>`, the next unused N per POST-PACK. plan-14d uses ep1-28 and the stress test reuses ep1-10.
- **End card:** "link in bio". Never a URL.

---

## Reel 2: "what a Warrior gets hired to do" (format C)

**Continues:** angle-b-magician scored highest in the stress test (index 10.0, intent 2). This reel keeps its SEGS, its three-ring "hired" component, the shadow beat that goes cold, and the House end card. The Warrior hasn't been used in a reel yet.

**Frame 1:** `what a Warrior actually gets hired to do, if you're the one they hand it to when it's due tonight.`
SEGS: hook 105 / forward 90 / hired 90 / shadow 72 / end 93 (same as magician).

| Time | Segment | On screen |
|---|---|---|
| 0.0-3.5 | hook | Caption over a ghosted row of 9 grey dots (y ~1150, opacity 0.12) |
| 3.5-6.5 | forward | "THE WARRIOR". "You move forward / when others freeze." (essence, verbatim). At frame 18 one dot turns violet and steps forward. Bell SFX. |
| 6.5-9.5 | hired | "WHAT A WARRIOR GETS HIRED FOR". "Roles where high-pressure / delivery is the job." (career blurb, verbatim). Rings EXECUTION / SALES / OPERATIONS light at k = 8/26/44. |
| 9.5-11.9 | shadow | "THE SHADOW · THE DESTROYER". "Until you start mistaking / grinding for growth." (shadow_watch, verbatim fragment). The dot goes cold. |
| 11.9-15.0 | end | "HOUSE OF THE STANDING SPEAR". *Carry the weight.* (Fraunces). "take the free read, link in bio" |

**Build:**
- Copy `2026-10-14-angle-b-magician/build/`.
- In `scene.mjs`, swap the SVG network for a row of 9 dots and reuse the `halo` ring on the dot that steps forward. Keep `#rings` with the Warrior track labels, and change the kicker, line and END_HTML strings.
- Audio: magician `audio.json`, with the bell at `SFX[0] = (105+18)/30`.
- The grade stays dark violet so this is a true repeat of C (one variable). PLAYBOOK rule 4 says dark ran 0.37x on showcase cuts, so Kenneth may prefer light.
- Don't put Kenneth's own career block in this reel: it shows his tracks, not the Warrior's.
- **Gate:** the end card points at a House, so ship it only AFTER `e5e2b25` is live. Before that, anyone who taps through to Brotherhood sees "47 active members".

**Caption:**
```
what a Warrior gets hired to do.

roles where delivering under pressure is the job. the tracks: execution, sales, operations.

the catch: grinding isn't the same as growing.

the free read names your archetype. link in bio.

#warriorarchetype #archetypes #selfawareness #altego
```
- **Tag:** `?via=altdotego-ep<N>`.

---

## Reel 3: "did it get me right?" (founder, Kenneth's personal IG)

**Continues:** it answers angle-b's question with Kenneth's own result, and puts the fit check ("Did we get you right?") on screen through his own run. Founder on camera is the 3.09x lever (startup-reels lab v2). It needs no friend's consent and no user number.

**Frame 1** (his face, IG native text): `my app tells you what kind of work your type gets pulled toward. I'm a math finance major. did it get me right?`

| Time | Shot | Spoken |
|---|---|---|
| 0:00-0:05 | Selfie at a window, eye level | "I built a personality test, and it gives your type career tracks. I'm a math finance major. Let's see if it got me right." |
| 0:05-0:08 | Screen rec A: his reveal, archetype name | "It says I'm a [YOUR ARCHETYPE]." |
| 0:08-0:13 | Screen rec B: Higher-Self career outlook, slow scroll to "Career tracks:" | "And for my type the tracks are [T1], [T2] and [T3]." Read them off the screen, word for word. |
| 0:13-0:17 | Selfie, jump cut | "[TRACK THAT FITS]: yeah. That's [one real, specific thing you do]." |
| 0:17-0:21 | Selfie, jump cut | "[TRACK THAT DOESN'T]: not really. [one honest sentence why]." If all three fit: "All three, honestly. The one I didn't expect was [X]." It must be true. |
| 0:21-0:25 | Screen rec C (optional): the "Did we get you right?" card, else selfie | "When you finish, it asks one thing: did we get you right? That's how the test gets more accurate." |
| 0:25-0:30 | Selfie | "Take it, and tell me if it's wrong about you. Link's in my bio." Native text "Link in bio" on the last 2s. |

**Shot list (~15 min, one phone):**
- **Before (3-5 min):** on www.alt-ego.org, signed in, record at 1x: the reveal (4s), then the Higher-Self career outlook scrolled to "Career tracks:" (5s). Blur the account email.
- **Shoot (~10 min):** selfie at a window, natural light. Hook in 3 takes, each beat in 1, CTA in 2. Jump-cut each sentence so shots run 2-3.5s. Original voice, no dark grade.
- **Gates:**
  - Real archetype and tracks, verbatim.
  - The fits / doesn't-fit lines must be true.
  - If the live block says "No career-outlook recommendations available yet" or the tracks line doesn't render, don't shoot beat B. PRISM has not verified that this block renders live.
  - Nothing on screen from the internship, the fund or any client.
- The fit-check card shows once, after a fresh reveal. If he has already answered it, use the selfie fallback.

**Caption:** `Built a test that gives your type career tracks. Checked mine against what I actually do. Tell me if yours gets you wrong. Link in bio.`
- **Tag:** `?via=kenneth-ep24` (founder scripts 01-23 are taken; filed here as script 24). Point the personal bio link at it before posting.
- **Register after posting:** `python -I os/altego/cadence/daily.py post --lane founder --account kenneth --via kenneth-ep24 --hook "<frame-1 text>" --duration <s>`
- Different account from @altdotego, so never pool it with Reels 1-2 as a format test.

## Open items
- Reel 2 grade (dark as a clean repeat vs light per PLAYBOOK): Kenneth's call.
- Reels 1-2 are mostly text, so IG's "majority text" demotion is a confound if reach comes back low.
