# Content brief: every post is about the viewer, never about the app

ferrari for PRISM, 2026-10-12. **Staged.** PRISM applies it after Kenneth's call. It's a filter on the plan of record (`2026-10-09-to-15-slate.md`: three lanes; D2C and meme on @altdotego, founder on Kenneth's personal IG; kill check 2026-10-25), not a new plan. Lanes, accounts, tags, lengths and the grade test don't change. Evidence and the queue audit are in `2026-10-12-matching-audit.md`.

## Why

- **What Instagram says (primary):** most Reels come from accounts you don't follow. The system "first source[s] reels we think you might like, then order[s] them" (Mosseri, about.instagram.com, 2023). Candidates are reels "similar to those you've recently engaged with" (Meta Reels Chaining card, updated 2025-11-11). Each viewer carries an AI-built list of "topics we think you're interested in", and recommended posts are labeled by interest, e.g. "From Running" (Your Algorithm, 2025-12-10 to 2026-06-10). For non-followers, "sends are slightly more important" (Mosseri, 2025-01-21).
- **Where the creators overreach:** ranking didn't stop. Matching picks the roughly 100 candidates, and ranking still orders them. "Product posts reach nobody" is an inference, not something Instagram says. The inference holds for a 0-follower account, though: nobody's history matches "Origin Card", while millions of histories match "personality type".
- **Our lab agrees on hooks, and limits the claim on product and founder.** Identity hooks run 7.88x (H01, n=14/8 accts). Product UI runs 1.07x vs 2.51x (H06, n=15, open). A product reveal at 2-5s runs 0.31x (showcase rule 3, n=18/9). But founder on camera is 3.09x (H12, n=113), and contrarian hooks, which are about the viewer, still lose at 0.29x (H18, n=13). All of it comes from TikTok and Shorts; there are 0 own posts.

## The viewer

An identity-curious 18-24 year old (ICP.md H-ICP-1 says 17-24, someone who keeps score on themselves). They already watch archetype, MBTI and astrology content, plus self-improvement content: the gym, discipline, "locked in". They remember their type from a test and never did anything with it (H-ICP-5). They don't know what Astra, Higher-Self, the Hexagon, the Origin Report or a House is (ICP.md, curse of knowledge).

## The 1.5-second test: every hook passes all four

1. **The first clause is about the viewer.** It's "you" or "your", or a type or group they'd recognize themselves in ("people who still haven't started", "the friend who says 'starting Monday'", "every group chat has a Sage"). It's never the brand, a feature, "my app", or Kenneth.
2. **They'd claim it, not defend against it.** "You're a Creator if your camera roll is 4,000 unfinished ideas" passes. "You don't know yourself" and "stop being X" fail (H18, 0.29x).
3. **It names an interest they already have,** such as personality type, MBTI, the gym, Sunday night, the group chat, or quitting a program. It never uses a product noun. (Assumption: Instagram doesn't say whether on-screen text feeds the topic model. The rule costs nothing either way.)
4. **Frame 1 carries 15+ words of native text** (showcase rule 1, 6.17x, n=9/6). Read it out loud: if the viewer hasn't shown up by word 6, rewrite it.

## What the product is allowed to do

- **Appear late, as the answer.** That means after 5s (lean 1.8x, n=27/12), or on the end card. Never at 2-5s (0.31x). Never on frame 1 of @altdotego (H06).
- **Feature names stay out of the hook, the first card and caption line 1.** That covers Astra, Higher-Self, House, Council, Feed, Standing, Origin Card, Power Hexagon and Shadow Map. They may appear from caption line 2 on, and on the end card.
- **The only line that sells is the CTA:** "take the free read. link in bio." on @altdotego, and "Link's in my bio." on the founder account.
- **Founder lane:** Kenneth is the presenter, and the viewer is the subject. "I built / my app / [N] people used my test" hooks get turned around so that "if you / you" comes first and "I" second.
- **Instagram-specific:** the 2023 explainer makes "reels that are majority text" and "reels that have already been posted" less visible. Put identity lines over footage, not over a flat card. Treat a "second pass" as a new cut, not a re-upload.

## Profile

- **@altdotego bio** (staged; `instagram-profile/PROFILE.md` is unchanged). Line 1 of the current bio is already about the viewer, but lines 2-3 are product. Proposed (116 chars):
  `You know your type. Now find out who you turn into on a bad week.`
  `12 archetypes. Your shadow. Your plan.`
  `Free read ↓`
  - Keep the name field `Alt. Ego | Know Yourself`. It's the search-indexed keyword.
- **The pin is the one surface allowed to be product-forward,** because it serves profile visitors who were already matched. Its caption line 1 still flips to the viewer (audit row D2C-1).
- **Kenneth's personal bio, if he wants it:** one line on who it's for before what he's building, e.g. "for people who keep score on themselves", then the `?via=kenneth-ep<N>` link.

## The metric

- **Sends per reach at 72h** = `shares / reach` from the 72h `daily.py metrics` snapshot (`--shares`, `--reach`).
  - The readout prints share % against views, not reach. Divide by hand until PRISM changes it (staged ask, not applied).
  - Unverified: whether IG's "Shares" insight equals Mosseri's DM "sends".
- **72h reach** (`--reach`). It's the north-star read.
- **Unchanged:** D2C still owns `?via=` starts per 1k views at 7d. Under 5 paired days is not evidence. A lean needs P ≥ 0.90.
- **A post that wins reach but loses sends** is a matched-but-not-claimed hook. Rewrite the first clause and keep the footage.
