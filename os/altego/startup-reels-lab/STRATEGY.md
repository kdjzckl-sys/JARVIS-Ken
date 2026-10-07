# Alt. Ego short-form strategy, from the startup-reels lab (2026-10-07)

Evidence: `corpus.jsonl` (69 posts, 12 startup accounts, TikTok + YT Shorts, public metadata) scored by `analyze.py` against each account's own median of its last ~35 posts. Read `FINDINGS.md` for the tables. Limits up front: n is small (most cells 5-15), labels come from the cover frame + caption, and there's no Instagram data (counts are login-walled). Treat everything below as the first hypotheses to test, then let our own posts overrule it.

## What the data says, in one paragraph

Posts that tell the viewer who they are win. Identity hooks ran 16.5x their account's normal (n=8, 75% broke out), POV hooks 4.0x (n=11, 73%). Short wins: 15s or under ran 4.4x (n=20); every longer bucket sat at or under 1.0x. Faceless footage with a text overlay beats faces on the cover (3.3x vs 1.0x). Showing the product UI (0.36x, n=7) and talking heads (1.2x) lag, and street interviews are the weakest format with real n (1.0x, 29%). Reach without resonance is a trap: Opal's 411x post earned a 0.2-0.6% like rate, while Co-Star's identity meme ran 60x with a 17.5% like rate.

**Co-Star is the closest analog to Alt. Ego**, and its breakouts are all sign-specific identity memes ("leo venuses rise" 1.6M, "Aries as perfume notes" 618K with 974 comments of people tagging their sign). Alt. Ego has the same lever with something Co-Star doesn't: 12 archetypes plus a shadow, earned from an intake rather than a birthday.

## Three lanes

| Lane | Job | Format (from the data) | Who makes it | Share of posts |
|---|---|---|---|---|
| **1. Archetype memes (reach)** | Strangers see themselves and send it to a friend | ≤15s, faceless atmosphere footage or a list graphic, one identity overlay ("POV: you're a Sovereign and someone says 'relax'", "the Rebel's shadow at 2am", "each archetype as a gym split"). No UI, no CTA on screen | Agents draft overlays + stills (auto-approved briefs); Kenneth cuts and posts | ~60% |
| **2. Chasing Greatness (brand)** | Set the tone: ambition, athletes, the leap | 12s montage, title overlay, no UI. Reel #1 already fits the winning profile | Kenneth, as now | ~15% |
| **3. Founder episodes (trust)** | Make people root for the builder; convert followers who already care | Numbered series, Cluely-style: "Building Alt. Ego, Ep 1: 39 people took the test this week". Talking head is fine here; it's for trust, not cold reach | Kenneth on camera | ~25% |

Why the archetype lane leads: it's the only format where the post itself does what the product does (names who you are), so a viewer who likes the post is already pre-sold on the intake. It also gives a content matrix that never runs dry: 12 archetypes × shadows × situations (texting, the gym, money, a fight, Sunday night).

## Rules for every reach post

1. One identity line in the first frame, readable in under a second. No questions as hooks (1.0x).
2. 15 seconds or less.
3. No app screens and no "link in bio" on screen. The bio and the pinned post do the converting.
4. Post every hook **twice**, a few days apart, with different footage or audio. Gizmo posted the same hook two days apart: 170.8K vs 1.95K. One post per idea tells us nothing.
5. Score each post on **reach ratio (views ÷ our own median)** and **like rate**. Keep a hook only if both hold up.

## The first 4 weeks

- **Week 1:** post Chasing Greatness (v7 once the HD files are in, v6 if not). Register it with `/posted`. Create the LinkedIn page (`os/altego/linkedin-page/PAGE.md`) and cross-post the reel there natively.
- **Weeks 1-4:** 4 archetype memes a week = 8 hooks × 2 posts. Pick the 8 from the archetypes people actually got in the beta (the dashboard will show it once there are completions to count).
- **Weekly:** 1 founder episode, numbered, using the real Pulse numbers.
- **Week 4 readout:** 20+ posts is enough for our own median. Rerun the lab on our own posts (same scoring) and cut whatever lane is below 1.0x.

## Don't lose the visitors the reels bring

The dashboard shows the leak sits after the click: 14 started the intake in 7 days and 6 quit at the birth-chart step. A reel that works will send cold traffic into that step. Before the archetype lane scales, fix the birth step (make time of birth optional and say why the chart matters). It's an app change, so it's a separate job; say the word and I'll scope it.

## Next for the lab itself

- Retry the 8 accounts that rate-limited (jayhoovy, thedankoe, sabrina_ramonov, rizz.app, replika, calai, superpower, isobellorna_), one at a time after a cooldown. That roughly doubles n.
- Add `repost_count` (shares) to `build_corpus.py`. Sends are the signal that matters most for an identity product.
- Once our own posts exist, add them as account `altego` so the same table scores us.
