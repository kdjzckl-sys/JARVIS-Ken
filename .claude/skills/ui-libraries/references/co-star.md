# Co-Star (studied product) — astrology-as-identity app: stark monochrome UI, blunt push-notification voice, social chart compatibility

> Verified 2026-10-18 · evidence: Co-Star's App Store listing (fetched), 34st founder interview piece (2019), Inverse explainer, The Outline privacy piece (2018), Pratt IxD critique teaser, web-search summaries · **No public component library or design guideline found; no designer interview on type or palette found** · clean-room only: never Co-Star's fonts, illustrations, logo or copy

## What it is and why it's studied

Co-Star is a consumer astrology app launched October 2017 by Banu Guler, Ben Weitzman and Anna Kopp, former VFILES co-workers (34st, via search summary). Its App Store tagline is "Horoscopes from the Void" and its core claim is "the astrology app that deciphers the mystery of human relations through NASA data and biting truth" (App Store listing, fetched). Human astrologers "collaborate with AI technology" to produce charts and daily horoscopes (same listing).

Why it matters here: Alt. Ego's **Astra** world (Know Yourself, violet `#9D7FFF`) is the same category: birth-style personal data in, a written reading out, friends to compare against. Co-Star is the best-known example of an identity product that is visually severe, sounds blunt, and still gets daily opens. Per hub rule 8: learned, never cloned.

Evidence limits. The visual claims come from one journalist's description plus observation of the product; Co-Star has not published its rationale that we could find. The harm claims (anxiety, fatalism) are opinion and user-review pieces, several from competitor marketing blogs, not studies.

## The patterns

### 1. Visual system: words are the interface
- 34st (fetched) calls the look a "minimalistic interface and black-and-white color theme", says the words are the main content "rather than flashy colors or bold fonts", with graphs and "a seemingly-random set of oddities" adding visual interest. Guler: she wanted to "re-conceptualize what digital can look like", and the app almost "feels like paper", with "this sort of tactile richness and depth".
- Take: no color means the content hierarchy is carried by size, weight, spacing and line work. Color absence is a brand statement; one saturated element would stand out as the single signal.
- Typefaces, grid values, illustration method: UNVERIFIED (nothing fetched names them). Verify with a teardown of the app's own screens or a brand-designer interview.

### 2. Information architecture
- Fetched App Store listing: free = daily horoscope, add friends to compare natal charts and see compatibility, daily push notifications, "learn how to read your entire birth chart". Premium = ask the stars questions, full chart of someone without the app, a "how you love" report, Eros (couples).
- "The Void" appears in the listing only as the tagline. Stork.ai (search summary, a directory, weak source) says an open-ended Q&A feature arrived July 2023; the App Store copy calls it "Ask the stars". Whether the in-app name is "The Void" is UNVERIFIED.
- Tab names and layout: UNVERIFIED (the Pratt critique is behind a read-more link).

### 3. Copy voice: short, blunt, personal
- Inverse (fetched): a group of "freelance writers and astrologers" turn planetary data into short conversational phrases feeding an AI algorithm; the founder says the aim is to "mimic how friends talk to one another". Notifications can be blunt; some users find them comforting. Example quoted by Inverse via search summary: "Correct all the time-wasting at your job."
- UvA Masters of Media (search summary only; page returned HTTP 500): users screenshot the harsher notifications and share them as memes. The sharing is a growth loop that the voice itself produces.
- 34st: Sue Park calls the app "weirdly addictive" (fetched).

### 4. Social / compatibility mechanic and its privacy cost
- Add a friend, compare natal charts, see compatibility (App Store, fetched). Premium lets you view a non-user's chart by entering their data ("Add Manually"), meaning one person's birth data is entered by another.
- App Store privacy label (fetched): Contacts, Identifiers, Usage Data are "linked to you"; Contacts used for functionality and personalization. Coarse location and diagnostics are not linked.
- The Outline (fetched, April 2018, dated): sign-up asked for name, gender, birth city and time, birth date, current location, email; the app can access phone contacts; the CEO said data is not "sold" or "shared" while the policy said it is "shared" with employees, third parties and business affiliates. Current policy: not read (the policy URL returned title only). Treat as historical.

### 5. Onboarding: the data ask is the product
- Date, time and place of birth are collected up front (Inverse, fetched), and the reward is the chart, so the ask is framed as the input the reading needs. Whether birth time is optional: UNVERIFIED.
- Inverse notes readers wonder if the app is reading other data because the output feels specific; the founder denies collecting more. Lesson: specificity from a few inputs reads as surveillance, so say plainly what was used.

### 6. Daily return without a streak
- No streak counter appears in the fetched listing. The pull is a fresh reading plus a notification that restates it, with the social layer (a friend's chart) and a purchasable depth layer (questions, reports). Mechanism is inferred from the listing; internal retention data is UNVERIFIED.
- Contrast with Duolingo (references/duolingo.md): no loss to avoid, nothing breaks if you skip a day; the cost of absence is only missing a message.

### 7. Honest critique
- Negativity and anxiety: the Pratt critique teaser (fetched) says daily horoscopes "have been criticized for promoting negativity"; a Kimola review report (search summary, marketing report, sample undisclosed) says negative tone affects anxious users.
- Barnum framing: one essay calls the output specific enough to resonate and vague enough never to be wrong (search summary).
- Authority from AI and "NASA data": Inverse reports the claim but says the team's own description is not verified. The phrase gives scientific tone to an interpretive reading.
- Monetization creep: UnitQ says "everything interesting is paywalled" and a competitor blog claims 2-3 notifications a day with upsells (both search summaries, biased sources, UNVERIFIED).
- No study of anxiety effects was found.

## Numbers (fetched only)

| Claim | Value | Source |
|---|---|---|
| App Store rating | 4.8 / 5 from 206K ratings (page version 5.43; fetched 2026-10-18) | apps.apple.com listing |
| Age rating | 4+ | same |
| Downloads (as of 2019) | "Nearly three million" | Inverse (fetched) |
| Funding milestone | $5 million, announced April 16, 2019 (year inferred from article age; UNVERIFIED) | Inverse |
| Launch | October 2017 | 34st (search summary) |
| Price points | $2.99 (5 questions / Add Manually), $8.99 Pro-Star monthly, $6.99 Eros, $11.99 Your Year Ahead | App Store listing |

Caution: the rating is the developer-reachable App Store aggregate, unsegmented. Download and funding figures are from 2019.

## Replicate without the dependency (clean-room, Alt. Ego Astra)

The idea taken: a typographic card where the sentence is the whole interface, with exactly one accent mark. Alt. Ego is dark and cinematic, so this is not Co-Star's white-on-black paper look; it keeps the discipline (no decoration, hierarchy by type) in Alt. Ego's own palette. System fonts only; original code. Text on the accent fill would be `#0B0B12`; here the accent is used only as a highlight and a rule.

```html
<article class="insight" data-state="idle">
  <p class="eyebrow">Today · Astra</p>
  <p class="line">You keep asking for certainty <mark>you already have.</mark></p>
  <button class="reveal" type="button" aria-expanded="false" aria-controls="why">Why this?</button>
  <p id="why" class="why" hidden>Based on: your answers in sections 3 and 7. Edit or remove them in Settings.</p>
</article>
<style>
:root { --w-accent: #9D7FFF; --bg: #0B0B12; --ink: #ECEAF6; --dim: #9A98AB; }
body { background: var(--bg); color: var(--ink); margin: 0; padding: 24px 16px; }
.insight { max-width: 34rem; margin: 0 auto; border-top: 1px solid var(--dim); padding-top: 20px; }
.eyebrow { font: 600 12px/1 system-ui, sans-serif; letter-spacing: .14em; text-transform: uppercase; color: var(--dim); margin: 0 0 16px; }
.line { font: 400 clamp(26px, 7vw, 40px)/1.2 Georgia, "Times New Roman", serif; margin: 0 0 24px; opacity: 0; transform: translateY(6px);
  animation: arrive .5s ease-out .05s forwards; }
mark { background: none; color: var(--ink); background-image: linear-gradient(var(--w-accent), var(--w-accent));
  background-repeat: no-repeat; background-position: 0 100%; background-size: 0 3px; animation: rule .6s ease-out .55s forwards; padding-bottom: 2px; }
.reveal { min-height: 48px; min-width: 48px; padding: 0 16px; background: none; color: var(--ink); border: 1px solid var(--dim); border-radius: 0;
  font: 600 14px/1 system-ui, sans-serif; letter-spacing: .04em; touch-action: manipulation; }
.reveal:focus-visible { outline: 3px solid var(--w-accent); outline-offset: 3px; }
.why { color: var(--dim); font: 400 15px/1.5 system-ui, sans-serif; margin-top: 16px; }
@keyframes arrive { to { opacity: 1; transform: none; } }
@keyframes rule { to { background-size: 100% 3px; } }
@media (forced-colors: active) { mark { background-image: none; text-decoration: underline; } .reveal { border-color: ButtonText; } }
@media (prefers-reduced-motion: reduce) { .line { animation: none; opacity: 1; transform: none; } mark { animation: none; background-size: 100% 3px; } }
</style>
<script>
const b = document.querySelector('.reveal'), w = document.getElementById('why');
b.addEventListener('click', () => { const o = b.getAttribute('aria-expanded') === 'true';
  b.setAttribute('aria-expanded', String(!o)); w.hidden = o; });
</script>
```

Notes: re-tint per world by setting `--w-accent` to `#6FE2FF` (Higher-Self) or `#E8B84B` (Brotherhood). Accent is the only color; the highlight is a 3px rule, not a fill, so no text-on-accent contrast issue (ink on `#0B0B12` is high contrast; the accent rule is decorative). Motion is two CSS animations under 700 ms total and is removed under reduced motion (the final state shows immediately). No `color-mix`, `@starting-style` or `:has`, so it runs on iOS 15. The "Why this?" disclosure is this file's addition: it turns Co-Star's unexplained authority into a visible source of the inference. Not run in the harness.

## Don't-copy list

- Co-Star's typefaces, illustration/chart line art, logo, wordmark, and any notification wording. Write Alt. Ego's own voice.
- Pure white-on-black brand. Alt. Ego keeps dark, cinematic and its three ratified accents.
- Unexplained authority ("NASA data", "AI") without showing what input produced a sentence. Alt. Ego's reading derives from a 25-minute test the user knows they took; cite which answers drove a line.
- Fatalistic or alarming phrasing as engagement bait ("problem areas", time-wasting scolds). Use blunt but actionable.
- Notification cadence creeping up or upsell prompts dressed as readings.
- Entering other people's birth data without their knowledge (the "Add Manually" path). For Brotherhood, compare only with consenting members.
- Asking for contacts access for the social layer. Invite by link or code.

## Use / don't use per surface

| Surface | Use | Don't |
|---|---|---|
| Alt. Ego Astra | typographic insight card; one accent mark; "why this" provenance; sparse line-work hierarchy; blunt-but-actionable voice; a data ask framed by what it unlocks | scary framing; opaque authority claims; clone of the paper-white look |
| Alt. Ego Higher-Self | the same card as a quest step; reading that ends in one action | guilt notifications |
| Alt. Ego Brotherhood | compare-with-consent patterns (both opt in before charts/results are visible) | contact-book import; viewing non-members |
| Next.js prod (Auctus, PropSignal, WSO) | none | personality-style copy |
| Internal cockpits | none | n/a |
| Marketing | shareable one-sentence card as a screenshot unit (the meme loop), text only, user opt-in | fake personalization |

## UNVERIFIED (what would verify it)

Typefaces, grid, illustration method and who designed them (designer interview or app-screen teardown); the in-app name "The Void" and tab structure (app screenshots or the Pratt critique full text); current privacy policy and birth-time optionality (read the policy page directly; the fetch returned title only); notification cadence and upsell frequency (device observation); retention figures; the NASA data claim's technical basis (Inverse reports, does not verify it); causal harm claims.

## Sources (URLs actually fetched, 2026-10-18)

Fetched with content:
- https://apps.apple.com/app/id1264782561
- https://www.34st.com/article/2019/01/costar-app-astrology-horoscope-aesthetic-minimalism-tech-social-media-banu-guler
- https://inverse.com/article/54991-costar-astrology-app-how-it-works
- https://theoutline.com/post/4185/mercury-retrograde-horoscope-app-scamming-privacy-policy-data
- https://ixd.prattsi.org/tag/astrology (teaser only)

Fetched, no usable content: https://www.costarastrology.com/ and /privacy-policy (title only); https://mastersofmedia.hum.uva.nl/2020/09/co-star-personalized-astrology-as-a-form-of-communication (HTTP 500).

Web-search summaries only (claims marked): stork.ai/en/co-star, unitq.com/unitq-scorecards/costarastrology, kimola.com Co-Star report, my-zodiac-ai.com and unstar.app (competitor blogs), UvA Masters of Media page.
