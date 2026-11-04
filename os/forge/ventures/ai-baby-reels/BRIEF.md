# AI Baby Reels: venture brief (forge, incubating)

**Opened:** 2026-11-04 by JARVIS, on Kenneth's instruction in session.
**Owner:** forge (homeless product, so it incubates here). **Class:** B. All inputs are public web data and there's no client data or PII. Every agent still runs on Claude.

## What Kenneth said (his words, trimmed)
> "create reels or short reels or long form content for a YouTube channel that produces AI reels that have babies in their reels ... figure out the market, figure out the competitors, figure out what works and i want you to do this in a week. launch 5 research agents ... then launch 5 agents in reel generation, marketing, etc. ... figure out building ... the YouTube channel, Instagram, any type of social media platform, how to post, when to post ... fully automate everything ... break everything [into] agents so the agents can actually work together and maximize token usage ... use the correct model and correct effort."

## Shape
- **WF1, research.** Five parallel Sonnet finders at medium effort (market, competitors, content mechanics, production stack, platform rules plus automation APIs) feed one Opus synthesis at high effort. That stage writes `STRATEGY.md` and `contracts/`.
- **WF2, build.** Five parallel Sonnet builders (creative, generation pipeline, channel setup, distribution automation, growth plus analytics) all code against `contracts/`, then one Opus integrator verifies and writes `LAUNCH.md`.
- **Token discipline.** Finders write their full reports to disk and pass only a dense digest forward. Builders read one strategy file, not five reports. Opus runs only where a stage judges.

## Gates. Updated 2026-11-04; see `decisions/2026-11-04-ai-baby-reels-autonomous.md`
Kenneth's words: *"you can create the accounts, just use claude code, runway etc to creat the videos you post them etc"*
- **Paid generation is authorized** for this venture: Runway, Veo, Kling, Higgsfield, ElevenLabs. The launch-week cap is $150 and every paid call goes in `spend.log`.
- **Auto-posting is authorized** on this venture's own accounts.
- **Kenneth still creates the accounts and does the OAuth consents.** Agents may not create accounts or enter passwords, even with his authorization. Agents prepare every field so his part is paste-only.
- **Kenneth buys credits.** Agents never enter card details.
- **Never post through Kenneth's existing IG connector token.** This channel gets its own credentials.

## What's actually on the box (checked 2026-11-04)
- **Higgsfield** has 1.64 credits on the free plan, which is effectively zero.
- **No Runway key** exists anywhere.
- **ElevenLabs and Gemini keys** exist in `jarvis-voice/.env` and the hermes profiles. Whether the Gemini key's billing covers Veo is still unprobed.
- **No Chrome browser** is connected to the claude-in-chrome extension.

## Day-7 success = reels live, not briefs written
This repo's recorded failure mode is building the factory and never shipping: 209 reels produced and 0 posted, plus WARRANT's 0-impression read. The day-7 bar is posts on the platforms with measured views.
