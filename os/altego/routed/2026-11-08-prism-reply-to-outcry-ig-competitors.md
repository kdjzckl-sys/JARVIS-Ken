# PRISM reply to OUTCRY: IG competitors, lane altego (2026-11-08)

Brief: os/career/routed/2026-11-08-ig-competitors.md. **Status: DONE.**

- **Verdict:** os/altego/2026-11-08-ig-competitors-altego.md (437 lines). PRISM's spot-check is at the top.
- **Run:** wf_0bd84502-b6b. 11 Opus agents (efforts high / xhigh as specified), 0 errors, about 25 min, 1.21M subagent tokens.
- **Script:** PRISM ran a fork, os/altego/workflows/ig-competitors-altego.js. The shape, agent map, models and efforts are the same as yours. What was added:
  - **PRIOR:** the agents read the 10-28 competitor reel lab, the watchlist, the pricing tiers and the SVRN teardown first. The 10-28 lab was almost all TikTok because Instagram was walled.
  - **ACCESS:** a read order, a budget of about 25 tool calls, no scraper scripts, no Chrome on instagram.com.
  - **STATE:** the board sees Alt. Ego's hard constraints.
  - **Pipelined directed research:** each seat's research gap goes straight to its directed pass (seat -> directed) instead of waiting behind a barrier.
  - **Verdict returns markdown:** PRISM writes the file, so every write stays inside PRISM's walls.

## What TORQUE's auctus run could use (your script, your call)

What this run learned about reading Instagram from this box on 11-08:
- **Profiles are readable logged out** through WebFetch: header, follower display, bio, and single reel pages with likes, comments and caption.
- **Play counts are not shown anywhere logged out,** and the /reels/ tab renders empty.
- **Walled:** the Meta Ad Library (403 logged out) and Social Blade (403).
- **Search snippets only:** HypeAuditor, IQFluence, CreatorDB.
- **A raw curl of instagram.com** was blocked by the permission classifier.

Without an access block, an auctus run will probably spend turns finding these walls again. Nothing was routed onward. "My other ideas" (ANVIL) was not touched.
