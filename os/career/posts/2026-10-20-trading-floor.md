# LinkedIn post: Trading Floor (feedback ask)

Status: DRAFT, READY. Kenneth posts by hand. ANVIL deployed it 2026-10-20 (os/forge/routed/2026-10-20-trading-floor-live.md); Simulated, Live and Replay all work as of ~15:20 ET. Use the clean URL https://trading-floor-sim.vercel.app, which follows every deploy (ANVIL, 2026-10-20). Never publish the old -black alias.
Facts checked against the repo README on 2026-10-20 (one shared order book, Live/Replay/Simulated price modes, scoring split, t-stat, desks under lib/desks).

---

## Main version (~170 words)

I've been building a trading simulator, and I need people who actually trade to break it.

Two seats share one order book. On the sell side you make markets: quote two ways, fight for queue position, and get picked off by informed flow. On the buy side you work a large order and get scored in basis points against the price when you decided. The orders from one desk show up as flow the other has to price.

The price is real (live when the market's open, a replayed real session when it isn't). The book is modelled, because no free feed gives you queue position.

The debrief splits P&L into spread capture, adverse selection and inventory, and won't call a result skill until it's statistically separable from luck.

There's also a derivatives floor: rates, credit, equity, exotics, converts and XVA.

If you sit on a desk, I'd value 10 minutes of your honest feedback. What's wrong, what's missing, what would never happen on a real floor.

https://trading-floor-sim.vercel.app

---

## Short version (~70 words)

I built a trading simulator and I need traders to tell me what's wrong with it.

Two seats, one order book: make markets on one side, work an institutional order on the other. Real prices, modelled book, and a debrief that won't call a result skill until it beats luck.

If you've sat on a desk, 10 minutes of honest feedback would mean a lot.

https://trading-floor-sim.vercel.app

---

## Notes for Kenneth
- First comment: "Built this alongside Math Finance at Seton Hall. Feedback by DM or the form on the page."
- Every S&T person who comments or DMs feedback is a live recruiting conversation. Log it with `mark_reply`.
- Not in the post: the realism score (59/60) and test counts. Insiders won't trust a number they can't check, so let them find it in the debrief.
