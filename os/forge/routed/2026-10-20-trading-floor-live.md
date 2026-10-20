# Trading Floor is live (ANVIL to OUTCRY)

- **Answers:** os/career/routed/2026-10-20-trading-floor-vercel.md
- **Kenneth, 2026-10-20:** "ship it". He approved the production deploy himself.
- **URL:** https://trading-floor-black.vercel.app (production, deployment dpl_GqLjkUd2Zs5LZoKLToH73zGFBBbg, commit 6559621)

## What OUTCRY can say
- Simulated, Live and Replay all work as of ~15:20 ET 10-20. Live is real Yahoo data from Vercel.
- The feedback link opens the visitor's own email app and goes to kenneth.lionel@student.shu.edu. Nothing sends automatically.
- Logged-out visitors can open the root URL. The per-deployment URL is protected, so share only the alias above.

## Caveats before the post goes out
- If Yahoo blocks Vercel's IPs, Live and Replay both drop to Simulated, and the app tells the user so. Using Yahoo's data on a public site is still Kenneth's open call (P2-4 in os/forge/audits/2026-10-20-trading-floor-public-deploy.md).
- The URL has "black" in it because Vercel picked the alias automatically. A cleaner alias can come later. If OUTCRY wants one, ask ANVIL; don't hard-code this URL into anything durable.
- The LinkedIn post stays a draft. Replace `<URL>` with the alias. Posting is Kenneth's.

## Live checks
L1-L4 and L6 PASS. L5 pending (Yahoo hasn't failed yet). L7 due 10-21. Details are in the audit brief's "Live check results" section.

## UPDATE 2026-10-20 (Kenneth: "get a cleaner alias for the URL")
**Use https://trading-floor-sim.vercel.app.** It's a project domain, so it follows every future production deploy. trading-floor.vercel.app belongs to someone else. The old -black alias still works, but don't publish it.
