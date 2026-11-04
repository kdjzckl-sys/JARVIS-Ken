# AI Baby Reels: venture brief (forge, incubating)

**Opened:** 2026-11-04 by JARVIS, on Kenneth's instruction in session.
**Owner:** forge (homeless product, so it incubates here). **Class:** B. All inputs are public web data and there's no client data or PII. Every agent still runs on Claude.

## What Kenneth said (his words, trimmed)
> "create reels or short reels or long form content for a YouTube channel that produces AI reels that have babies in their reels ... figure out the market, figure out the competitors, figure out what works and i want you to do this in a week. launch 5 research agents ... then launch 5 agents in reel generation, marketing, etc. ... figure out building ... the YouTube channel, Instagram, any type of social media platform, how to post, when to post ... fully automate everything ... break everything [into] agents so the agents can actually work together and maximize token usage ... use the correct model and correct effort."

## Shape
- **WF1, research.** Five parallel Sonnet finders at medium effort (market, competitors, content mechanics, production stack, platform rules plus automation APIs) feed one Opus synthesis at high effort. That stage writes `STRATEGY.md` and `contracts/`.
- **WF2, build.** Five parallel Sonnet builders (creative, generation pipeline, channel setup, distribution automation, growth plus analytics) all code against `contracts/`, then one Opus integrator verifies and writes `LAUNCH.md`.
- **Token discipline.** Finders write their full reports to disk and pass only a dense digest forward. Builders read one strategy file, not five reports. Opus runs only where a stage judges.

## Gates (Kenneth's, not the fleet's)
- **Accounts.** Kenneth creates the YouTube, IG, TikTok and FB accounts himself, along with their OAuth tokens. The fleet never creates accounts.
- **Spend on generation.** Kenneth decided on 2026-06-20 to take Higgsfield out of the Alt. Ego stack, so any paid video tier needs his yes.
- **Never post through Kenneth's existing IG connector token.** It belongs to his own account. This channel gets its own credentials.
- **Posting.** Kenneth asked for full automation of this channel. The 2026-10-26 proven-template rule covers @altdotego and Auctus only, so it doesn't apply here. The poster ships dry-run by default and goes live once the accounts and tokens exist.

## Day-7 success = reels live, not briefs written
This repo's recorded failure mode is building the factory and never shipping: 209 reels produced and 0 posted, plus WARRANT's 0-impression read. The day-7 bar is posts on the platforms with measured views.
