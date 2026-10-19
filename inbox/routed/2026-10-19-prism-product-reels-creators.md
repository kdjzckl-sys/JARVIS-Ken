# Routed to PRISM: 1-hour sprint on product feel, reels, creator distribution (2026-10-19, ~07:40 ET)

**Kenneth said (voice, verbatim):** "for alt ego slash prism, what we're going to be working on is the engineering side, more so the product, worrying about the product. I want you to worry about the features, how they feel, how they look, etc., because I want it not to be AI slop. And on top of that, we're going to be making reels or continue making more reels from two weeks ago ... And I want you to figure out how exactly we can get creators on this. That means we can get them to distribute it ... figure out what other things we have been working on ... check previous chats, etc., and you can continue working on them."

## Deliverables (timebox 60 min, in this order)
1. **Product feel (the main one).** Run the four-screen taste pass (start, intake question, reveal, Origin Card) that Kenneth put ahead of account deletion. For each screen: what reads as AI slop today (generic copy, fake state, stock gradients, template motion), the fix, and a mock or diff. Use the `ui-libraries`, `apple-design` and `webview-ui` skills, iOS 15.0 floor, Zag as the single dialog engine. Build fixes on a branch off `e5e2b25` (`fix/no-fabricated-state`). Never push to live; Kenneth ships.
2. **Reels.** Continue the series in `os/altego/reels/` in Alt. Ego's OWN format, never Reel Studio templates (memory: feedback_altego_reels_own_format). Kenneth builds; agents support. Deliver 3 ready-to-record scripts + shot lists in the existing format, and say which past reels they continue.
3. **Creator distribution.** Turn `os/altego/csuite/ugc-creators/` (10-17 map + drafts) into a program: the offer (founding-creator / rev-share / free access, $0 budget until ~10-29), the creator tiers, a 10-name first wave with a verified handle per name and why they fit, outreach drafts that pass `/slop`, and the measure (completions per creator link). Drafts only. IG DMs never cold-open (memory: instagram connector).
4. **Open threads.** Read `os/altego/HANDOFF-2026-10-18-csuite.md` and `inbox/routed/2026-10-18-resume-prism-csuite-ugc.md`. Advance anything you can without Kenneth, and list what's still his.

Write a status to `os/altego/sprints/2026-10-19/README.md`: what's done, file paths, and Kenneth's decisions, one line each.

## Constraints (verbatim; do not compress)
- "47 active members" is still live and wrong. The fix is `e5e2b25`, waiting on Kenneth's ship call. Re-surface it; don't push it.
- Honest counts only: 14 started / 5 finished. Never invent a user, number or testimonial in UI, reels or creator copy.
- Nothing sends, nothing posts, nothing deploys. Draft and stage only.
- Engineering work that belongs to ANVIL (stark/ultron build queue) gets routed with a brief, not done around their queue.
