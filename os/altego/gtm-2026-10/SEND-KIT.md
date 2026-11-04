# Send kit: card challenges into SHU networks (council v2.1)

Draft-only. You send every message yourself. Plain and short on purpose: the hook-heavy versions read as AI to real people (10-17 lesson).

## Your link
1. Take your own card's archetype key from your result (one word, lowercase: sovereign, sage, warrior, creator, magician, lover, explorer, rebel, caregiver, hero, innocent, jester).
2. Build the link for the arm you're sending:

| Arm | What the message promises | Group chats | 1:1 texts |
|---|---|---|---|
| A: the full read | "it reads who you are and builds a plan from it" | `alt-ego.org/?c=<key>&via=kenneth-ep121` | `...&via=kenneth-ep111` |
| B: easy start + compare | "it starts with your birthday and one sentence, and at the end you compare cards with friends" | `alt-ego.org/?c=<key>&via=kenneth-ep122` | `...&via=kenneth-ep112` |

Arm B does NOT promise an "early read": that screen (W5) isn't built, so the claim would be false. Both arms only say what the live app does today (since 10-29 it opens with the birth date, then the first question is a one-sentence fill-in; the card + friend link are live).

The `?c=` makes the landing say "Your friend is The <Archetype>. Which one are you?". The `via` tag tells us which arm and channel each finisher came from. These count as **Asked** on the scoreboard, which is right: you asked them.

**Split:** 2-3 group chats total. Alternate arms by chat (chat 1 = A, chat 2 = B, chat 3 = A). For 1:1 texts, alternate by person. Aim (11-02, option A of `os/altego/proposals/2026-11-02-after-nov1-kill-lines.md`): 10 sends total by Sun 11-08, 5 per arm. The 40-per-arm by 10-31 target was never run.

## Group chat (arm A)
> I built a test that reads who you are and turns it into a plan. I got The <Archetype>. Take it and tell me what you got, I'm curious if it's right about you. <link>

## Group chat (arm B)
> Made a thing: it starts with your birthday and one sentence and ends with a card that says who you are. I got The <Archetype>. Guess my shadow side, then see yours and compare. <link>

## 1:1 text (arm A)
> Hey, I built something and want your honest take. It reads who you are from a few answers and builds a plan around it. Takes a bit, but I want to know if it gets you right. <link>

## 1:1 text (arm B)
> Hey, quick one. It starts with your birthday and one sentence and ends with a card that says who you are. I got The <Archetype>, curious what you get. <link>

## When someone finishes
> What did you get? Send me your card. And if it got you wrong, tell me where.

(Their card link has no `via`, so anyone THEY send it to counts as **Unasked**. That's the card loop the council's kill line reads.)

## Sit-along (1 a day until 10 are logged)
Hand them your phone on alt-ego.org. Say nothing after "take this, I want to watch where it's confusing". Watch through prompt 2. Log one line each:

| Date | Who (first name) | Where they hesitated | Where they quit (or "finished") | Their exact words |
|---|---|---|---|---|
| | | | | |

Save rows to `os/altego/csuite/interviews/sit-alongs.md` (PRISM reads them; nothing leaves the box).

## Read
`node os/altego/csuite/scoreboard.mjs` shows Asked vs Unasked and the card loop. Per-arm finishers: the CHANNELS rows for ep111/121 (A) vs ep112/122 (B). At 5 sends per arm (option A, 11-02), arm A vs arm B is NOT a readable comparison: any per-arm difference is noise. The 11-15 read is the pooled one: **fewer than 3 of the 10 start -> change the offer**. A per-arm read needs about 40 sends per arm.

**New since 11-04 (live bf11507):** finishers now see a "Coming next" card under Enter Your Worlds (Core $19.99 / Circle $49.99, "nothing is charged"). The kit's messages don't mention price, and shouldn't. The scoreboard's price_view / price_tap counts are a side read on the same 10 sends, not a second kill line.
