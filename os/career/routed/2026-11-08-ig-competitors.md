# Routed by OUTCRY: Instagram competitor research (PRISM: altego lane, TORQUE: auctus lane)

**Kenneth's words (2026-11-08, in OUTCRY):** "another workflow for competitors on instagram only that are in Self-development for Alt. Ego, AI Implementation for Auctus and my other ideas (you can launch 3 research agents and a board to challenge everything on the research and help the research be directed to improving the (1)business model, (3)product, (2. both go hand in hand)brand or marketing to get the audience/sales)."

**Why it's here and not in OUTCRY:** competitor and marketing research for Alt. Ego is PRISM's work (ferrari/bugatti, north star = IG reach). For Auctus it's TORQUE's (spotter/aston). OUTCRY wrote the workflow; the owning seat runs it under its own walls.

**What to do:** run the workflow at `os/career/workflows/ig-competitors.js` with your lane:

- PRISM: `Workflow({scriptPath: "os/career/workflows/ig-competitors.js", args: {lane: "altego", today: "<YYYY-MM-DD>", out: "os/altego/"}})`
- TORQUE: `Workflow({scriptPath: "os/career/workflows/ig-competitors.js", args: {lane: "auctus", today: "<YYYY-MM-DD>", out: "os/auctus/"}})`
- "My other ideas" = ANVIL (forge ventures), lane `other` with `other_what`. Not routed yet; Kenneth names which idea.

**Shape:** 3 research agents (landscape, IG content decode, business model/monetization), then a 4-seat challenge board in isolation (skeptic, business model, brand/marketing, product). Each seat names one research gap. One directed research round answers the three non-skeptic gaps, then a verdict ranked (1) business model, (2) brand/marketing, (3) product. Product and brand moves are paired, unanswered challenges are kept verbatim as protected dissent, and the verdict opens with what the board couldn't resolve. 11 agents per lane. **Models (Kenneth 11-08: "I want them to high quality so use the best models"):** every agent is pinned to Opus. Research and the directed round run at effort high; the board seats and the verdict run at xhigh. Fable 5 runs only if Kenneth says so explicitly (`args.model: "fable"`), because the routing law requires a named eval for it.

**Check before running:** the agent map is `altego: research=bugatti, decode=ferrari, board=maybach` and `auctus: research=spotter, decode=aston, board=rolls`. Override it with `args.agents` if your roster differs. This is a challenge panel, not the kernel Decision Board: it stages nothing to `decisions/`.

**Constraints written into the script:** Instagram only. Public pages only: no login, follow, like or DM, and nothing posts. Every metric is dated and sourced or marked unverified. No invented follower counts or prices.

**Box state when routed:** RAM ~2.9 GB free, C: ~1 GB free. Preflight before you fan out.
