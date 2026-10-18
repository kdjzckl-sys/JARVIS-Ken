# Duolingo (studied product) — the most-studied gamified progression UI: a streak counter, a path, leaderboards, and celebration moments tuned by experiment

> Verified 2026-10-18 · evidence: Duolingo's own blog (streak, milestone, widget, home-screen, core-tabs, time-spent-learning posts), Rive's blog on Duolingo, First Round Review interview, Lenny's Newsletter episode page, web-search summaries · **No public component library; the brand site design.duolingo.com 301-redirects to blog.duolingo.com/hub/design/ (fetched, not readable as a guideline)** · clean-room only: never Duolingo's green, owl, fonts or names

## What it is and why it's studied

A language-learning app whose growth is credited by its own people to a handful of mechanics: streak, path, XP and leaderboards, a mascot, and well-timed notifications. Lenny's episode page calls streaks Duolingo's "most important and innovative growth lever" and says there were "600+ experiments" on streak-related features (episode page, description; the page carries no transcript, so these are the host's framing, not measured by us).

Why it matters here: Alt. Ego's **Higher-Self** world (cyan `#6FE2FF`) is build-yourself, with progression and quests. Duolingo is the most documented example of the UI grammar for that: one daily action, a visible counter, a map of what's next, a celebration at the milestone. The same documentation shows where the grammar turns into compulsion, which Alt. Ego's identity brand must not do. Per hub rule 8 this is learned, never cloned.

Evidence limits: nearly every result below is company-reported with no methodology or sample size. Sound, haptics, exact animation durations, and the brand guideline's color/type rules could not be fetched (see UNVERIFIED list).

## The patterns

### 1. The streak counter (one rule, one number)
- **Definition:** "the feature that tracks the number of days in a row you've completed a lesson" (blog: how-duolingo-streak-builds-habit). One lesson a day is the whole rule. Lenny's page says an early design tied streaks to XP and that "confused users"; simplifying to completing one lesson a day made streaks more effective.
- **Ownership:** letting users choose streak duration ("opt-out" framing) "gave users a sense of ownership and significantly increased retention"; changing a button from "continue" to "commit to my goal" made users "feel more invested" (Lenny page, no figures).
- **Early week is the target:** "if they could get users to stick around for that critical week, their chances of long-term retention went way up" (Lenny page).
- **Extension screen:** after the lesson, an animation shows the mascot and the new day count; a new animation appears on select milestone days (streak blog).

### 2. Freeze, and what the blog says about repair
- **Freeze:** "allows you to hit pause on your streak for a day"; up to two equipped; the refill prompt reads "Protect your 3 day streak!" with "0 of 2 equipped" and a "Refill streak freezes" button priced at 400 gems (streak blog screenshot). Freeze costs in-game currency, so it's also a monetization surface.
- **Framing:** the blog cites research that "slack" can be more motivating than rigid rules.
- **Streak repair:** the fetched streak blog does **not** mention repair. First Round says the team checked whether a DAU gain "cost revenue from streak repair" (Weekend Amulet test). So repair exists and earns money; its UI is UNVERIFIED here.
- **Admitted downside:** First Round: losing a streak "could be demoralizing and drive some users to quit". The streak blog says the same and notes loss aversion is what keeps long-streak users coming back, and that fear of losing one "may stop some learners from starting."

### 3. The streak-saver notification and the widget
- The widget started as an iOS 14 hackathon project, took over a year to ship, iOS launch July 2022 (widget blog). Purpose: "drive action", tap it and finish a lesson to protect the streak. Showing only the streak and whether it is at risk was "hugely valuable".
- Mascot mood is the UI: he "gets more and more desperate as it nears midnight", and looks "relaxed and happy" once the day's lesson is done. Illustration styles are described as "panicked", "sweaty and scared", "angry and threatening" (widget blog). The team's framing is urgency resolving to relief.
- Notification copy and timing: the widget blog says "perfectly-timed" pushes and that learners found the widget "just as effective" as push. No send-time data is published. Specifics of notification copy are UNVERIFIED.

### 4. The milestone celebration
- Milestones: week, month, 100-day, one-year, with 50/100/365 balloon variants of the original art (milestone blog).
- Process: research found some new learners didn't understand the streak; the team hypothesized the "on fire" metaphor doesn't translate across cultures. Concepts (s'more, candle, beaker over a flame) were dropped as not scalable or universal. The chosen idea: milestones as video-game "power ups" that physically transform the mascot, a phoenix.
- "Multiple passes of rough animation" tested variations before refining "the overall rhythm and energy"; timing is "central", but **no durations are published**. A share card lets users save or post the achievement without leaving the app.
- Result: "early metrics" said more people keep streaks alive and celebrate milestones; no figures.

### 5. The path (home progression map)
- Launched November 1, 2022 for all learners (home-screen blog). One path level equals one old crown level. Reason given: learners weren't sure they were using the app the "correct" way, so it gives "a clear path to follow."
- Learning-science framing: spaced repetition, interleaving, "Practice is also forward progress."
- Visual: levels are pebble-shaped circles; unfinished are gray, completed are gold; Stories get a book icon on their pebble; characters appear along the path. Units are smaller with descriptive headers ("get directions", not "City 3"), tips live in a guidebook at the unit's top right.
- A floating arrow in the bottom-right returns you to your current spot; the team admits long courses are hard to navigate ("exploring ways to improve").
- The post reports **no test results or metrics** for the redesign.

### 6. XP, leaderboards, and the documented downsides
- Leaderboards are "one of our most popular features" (time-spent-learning blog). XP grinding made competition feel "unfair" for learners focused on content, so XP along the path was raised to be "proportionate to effort and learning outcomes." The XP rebalance chart caption claims about +1.1M minutes/day (partial) and +1.8M minutes/day (full).
- The metric lesson is the useful one: Total Sessions favored short easy grinding, Total Time was skewed by a small group, so they optimize "a higher percentage" of learners at 15+ minutes/day. They accept some drop in their metric to avoid burnout: "they can't learn if they churn."
- Core-tabs refresh (Feb post, four explored directions: Punchy, Soft, Modular, Flat): each tab gets its own accent color, soft rounded cards on a light-gray background, whitespace instead of forced containers, a prominent "Celebrate" button in the friends feed. Which direction shipped is not stated.
- Documented downsides of leaderboards specifically: only the XP-grind unfairness above. Wider harms (rank anxiety, league demotion stress) are UNVERIFIED here; no source fetched.

### 7. Character system and copy voice
- The mascot is the emotional layer: mood tracks the user's state (widget blog), and milestones transform him (milestone blog). In the largest courses, path characters' voices are used in speaking and listening exercises (home-screen blog). Rive's blog adds phonetic lip-sync work (see Motion).
- Copy voice: the fetched sources show the voice only through two data points ("Protect your 3 day streak!", "commit to my goal"). A full voice guide is UNVERIFIED.

### 8. Onboarding before signup (deferred account creation)
- First Round: users could try a lesson and browse skills before registering; "Simply moving the sign-up screen back a few steps led to about a 20% increase in DAUs." About three years later, optimizing the soft and hard sign-up walls "have yielded an 8.2% increase in DAUs", and hard walls "perform significantly worse" without soft walls first. Sample size and test design are not published.
- A web-search summary of a teardown says the flow starts with a quick translation exercise before asking for signup (secondary, UNVERIFIED).

### 9. Color, shape, type
- From a search snippet quoting design.duolingo.com (the page itself redirected away when fetched, so treat as UNVERIFIED): Feather Green `#58CC02`, Mask Green `#89E219`, Eel `#4B4B4B` (main text), Snow `#FFFFFF`; "Feather Bold" is the custom logotype; body font is disputed across third-party sources.
- The 3D pressable button (flat fill, darker solid bottom edge, pushes down on press) is visible in the app; no fetched source documents its spec. Treat it as an observed pattern, values UNVERIFIED. The recipe below chooses its own numbers.
- Core-tabs post: type system evolved to "a minimal number of styles", left-aligned titles in a fixed position, header size tiered by tab purpose (no pixel values).

### 10. Motion (Rive)
- Rive blog (July 2024): Duolingo started with reward effects (a chest shaking, gems bursting out), then phonetic lip-sync; animators build in Rive including the State Machine; "creative technologists" handle advanced state machines and write input specs for engineers; assets are templatized across courses; "if you create less complexity for engineers, your animations will more likely be performant." No file-size or frame-rate figures are published.
- Alt. Ego bans WebGL/canvas engines. Rive's runtime would be a canvas/WebGL engine, so it is out; the replicable part is the *structure*: named states and inputs (idle, earned, celebrating), reusable per-milestone templates, and a spec for each. CSS keyframes plus a state attribute do this (recipe 2).

## Numbers (fetched only, all company-reported)

| Claim | Value | Source |
|---|---|---|
| Milestone animation, new-learner 7-day retention | +1.7% | streak blog |
| Two-Freeze equip limit, daily active learners | +0.38% (relative) | streak blog |
| 7-day streak vs course completion | 3.6x more likely | streak blog |
| Users on a 7+ day streak (January 2022) | over 6 million | streak blog |
| Streak Freeze refill price | 400 gems; up to 2 equipped | streak blog screenshot |
| Delayed sign-up | about +20% DAU | First Round |
| Later soft/hard wall tuning | +8.2% DAU | First Round |
| Widget users with a 6+ month streak | half of installers | widget blog |
| Path launch | 2022-11-01; 1 level = 1 crown level | home-screen blog |
| XP rebalance | about +1.1M / +1.8M minutes/day | time-spent-learning blog chart caption |
| Healthy-use target | 15 min/day | time-spent-learning blog |
| Business scale | "$14 billion", "almost 600 million users" | Lenny page (host framing) |

Caution: the +1.7% and +0.38% come from the 2022-era streak post with no methodology. The widget stat is selection-biased by the post's own admission (widget users "tend to be more committed"). The 3.6x is a correlation.

## Replicate without the dependency (clean-room, Alt. Ego Higher-Self)

Original code and values. No Duolingo green, owl, flame art, font, or name. Dark text on the cyan accent. Targets ≥ 48px, focus ring, reduced motion handled. The deep-edge color `#3FA9C9` is this file's own choice for a bottom edge on `#6FE2FF`, not a ratified token. iOS 15 safe: no `color-mix`, no `@starting-style`.

**1. Pressable button (CSS-only press state)**

```html
<button class="press" type="button">Begin today's step</button>
<style>
:root { --w-accent: #6FE2FF; --w-accent-deep: #3FA9C9; --on-accent: #0B0B12; }
.press {
  min-height: 52px; min-width: 48px; padding: 0 24px;
  font: 700 16px/1 system-ui, sans-serif; letter-spacing: .02em;
  color: var(--on-accent); background: var(--w-accent);
  border: 0; border-radius: 16px;
  box-shadow: 0 4px 0 var(--w-accent-deep);       /* the "edge" */
  transform: translateY(0);
  transition: transform .08s ease-out, box-shadow .08s ease-out;
  -webkit-tap-highlight-color: transparent; touch-action: manipulation;
}
.press:active { transform: translateY(4px); box-shadow: 0 0 0 var(--w-accent-deep); }
.press:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
@media (forced-colors: active) { .press { border: 2px solid ButtonText; } .press:focus-visible { outline-color: Highlight; } }
@media (prefers-reduced-motion: reduce) { .press { transition: none; } }
.press[disabled] { opacity: .45; box-shadow: 0 4px 0 var(--w-accent-deep); }
</style>
```

The button's real box stays 52px; the 4px edge is a shadow, so layout doesn't shift on press. Keyboard: native `<button>` fires on Enter/Space; `:active` also triggers on Space press in Chromium, and WebKit's keyboard `:active` is UNVERIFIED, so the pressed look is not relied on for feedback there.

**2. Streak counter plus milestone celebration (CSS-only, state via data attribute)**

```html
<div class="streak" data-state="idle" role="status" aria-live="polite">
  <span class="gem" aria-hidden="true"></span>
  <span class="n">12</span><span class="u"> day streak</span>
</div>
<button class="press" id="done" type="button">Complete step</button>
<style>
.streak { display:flex; align-items:center; gap:10px; min-height:48px; padding:0 16px;
  color:#E8F7FC; font:700 20px/1 system-ui,sans-serif; border-radius:999px; background:#14161D; }
.gem { width:18px; height:18px; background:var(--w-accent); transform:rotate(45deg); border-radius:4px; }
.u { font-weight:500; opacity:.7; }
.streak[data-state="earned"] .gem { animation: pop .4s cubic-bezier(.2,1.6,.4,1) 1; }
.streak[data-state="earned"] .n   { animation: tick .3s ease-out 1; }
.streak[data-state="milestone"]   { animation: glow 1.2s ease-out 1; }
.streak[data-state="milestone"] .gem { animation: spin .9s cubic-bezier(.2,1,.3,1) 1; }
@keyframes pop  { 0%{transform:rotate(45deg) scale(1)} 50%{transform:rotate(45deg) scale(1.5)} 100%{transform:rotate(45deg) scale(1)} }
@keyframes tick { 0%{transform:translateY(8px);opacity:0} 100%{transform:none;opacity:1} }
@keyframes spin { 0%{transform:rotate(45deg) scale(1)} 100%{transform:rotate(405deg) scale(1)} }
@keyframes glow { 0%{box-shadow:0 0 0 0 #6FE2FF99} 100%{box-shadow:0 0 0 24px #6FE2FF00} }
@media (prefers-reduced-motion: reduce) { .streak *, .streak { animation: none !important; } }
</style>
<script>
const s = document.querySelector('.streak'), n = s.querySelector('.n');
const MILESTONES = [7, 30, 100, 365];                 // our own choice, not Duolingo's
document.getElementById('done').addEventListener('click', () => {
  const v = +n.textContent + 1; n.textContent = v;
  s.dataset.state = '';  void s.offsetWidth;          // restart animation
  s.dataset.state = MILESTONES.includes(v) ? 'milestone' : 'earned';
  if (navigator.vibrate) navigator.vibrate(MILESTONES.includes(v) ? [20, 40, 20] : 10); // Android only; iOS WKWebView has none
});
</script>
```

Notes: `role="status"` announces the new count; under reduced motion the number still changes, only motion is dropped. Haptics on iOS in Capacitor need the native Haptics plugin (UNVERIFIED here); `navigator.vibrate` is a no-op there. Keep the whole sequence under ~1.2s; Duolingo's own durations are unpublished, so these are ours.

## Gotchas / don't-copy

- **Don't copy guilt.** The widget blog documents a mascot that gets "desperate" and "angry and threatening" as midnight nears. Third-party writers call this a dark pattern; no peer-reviewed study was found (search), so the harm claim is opinion, but the design intent is on Duolingo's own record. Alt. Ego sells identity, not compulsion.
- **Don't make loss the only motive.** The streak blog admits loss aversion drives long-streak users and that fear of loss can stop people starting. Alt. Ego: frame streaks as evidence of who you are becoming; missing a day shows history, not a penalty.
- **Don't sell the safety net as a core loop.** Freeze costs gems (400); repair earns revenue. If Alt. Ego has a grace mechanic, make it free and visible (a flexible weekly target instead of a daily fragile chain).
- **Rank only on effort that matters.** Duolingo had to rebalance XP because grinding beat learning. Any Higher-Self score needs a design against farming.
- **Optimize a healthy-use metric, not time.** Duolingo explicitly picked "% of learners at 15+ min/day" over total time and accepted a metric drop to avoid burnout.
- **Don't clone the look:** green `#58CC02`, the owl, Feather Bold, DIN-like rounded type, the phoenix transformation, the pebble path in gold. Alt. Ego uses its ratified violet / cyan / gold with its own forms.
- **Deferred signup is a fit only if the first value moment is real.** The +20% DAU result is single-interview, no sample size. Alt. Ego's identity quiz is a natural "try before account" step; test it, don't assume the lift.
- **Rive/Lottie/canvas are out for Alt. Ego** (no WebGL/canvas engines). CSS state attributes cover the micro-celebrations; anything larger needs a ratified exception.
- **Don't trust the stats.** Every number above is company-reported with no method.

## Use / don't use per surface

| Surface | Use | Don't |
|---|---|---|
| Alt. Ego Higher-Self | pressable button; one-rule daily counter; milestone state template; path-style "what's next" map with a "you are here" return control; deferred account creation | guilt copy or mascot menace; pay-to-protect streaks; XP leaderboards that reward grinding |
| Alt. Ego Astra, Brotherhood | button press feel, retinted by `--w-accent`; Brotherhood: friend progress as shared effort | leagues with demotion; public streak shaming |
| Next.js prod (Auctus, PropSignal, WSO) | none of the gamification; maybe the button press feel for one primary CTA | streaks, celebration confetti in a financial tool |
| Internal cockpits | none | anything with notifications designed to pull you back |
| Marketing | try-before-signup sample as a conversion test | fake-urgency counters |

## UNVERIFIED (what would verify it)

Sound design and haptics (no source fetched; Duolingo engineering/design posts or Duocon talks); animation durations; notification copy and send-time logic; streak repair UI; league tiers, promotion/demotion rules and their harms; brand guideline colors, type, button spec (design.duolingo.com redirects; try the Wayback copy); the full copy-voice rules; the 3D button's exact numbers; the translation-first onboarding step.

## Sources (URLs actually fetched or searched, 2026-10-18)

Fetched:
- https://blog.duolingo.com/how-duolingo-streak-builds-habit/
- https://blog.duolingo.com/streak-milestone-design-animation
- https://blog.duolingo.com/widget-feature/
- https://blog.duolingo.com/new-duolingo-home-screen-design/
- https://blog.duolingo.com/core-tabs-redesign/
- https://blog.duolingo.com/time-spent-learning-well/
- https://blog.duolingo.com/hub/design/ (index; no guideline content)
- https://review.firstround.com/the-tenets-of-a-b-testing-from-duolingos-master-growth-hacker
- https://lennysnewsletter.com/p/behind-the-product-duolingo-streaks (episode page, no transcript)
- https://rive.app/blog/creative-technologists-duolingo-s-solution-to-the-designer-to-developer-handoff
- https://design.duolingo.com/ and /identity/color, /identity/typography (all 301 to the blog design hub; not readable)

Web-search summaries only (not fetched; claims marked UNVERIFIED): design.duolingo.com/identity/color snippet (hex values), Taplytics/Appcues onboarding teardowns, Desirability Lab, Screenwise, terms.law critiques.
