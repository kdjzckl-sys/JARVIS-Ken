<!-- Original brief of agent a46db56e5ac4872f2 (Desk products deep-dive PDF), launched by session 1c3b253d on 2026-10-12, died 23:09 ET when that session ended. Extracted verbatim. -->

Context: JARVIS repo at C:\Users\lionelke\Downloads\JARVIS. Kenneth is a Seton Hall sophomore in Math Finance, targeting an S&T seat. He's away until about 21:30 ET tonight, 2026-10-12. Work autonomously.
Rules:
- Never `cd`; use absolute paths.
- Don't use claude-in-chrome tools.
- No fabrication: cite primary or authoritative sources (CME, ICE, ISDA, BIS, Fed/NY Fed, SEC, Hull's *Options, Futures and Other Derivatives*, Gregory on XVA). Label every worked example ILLUSTRATIVE.
- DISK: C: has ~3 GB free, shared with other jobs. Check free space (PowerShell Get-PSDrive C) before the PDF render. If it's under 1.5 GB, ship the HTML and report the render as skipped. Never delete anything.

TASK: a very detailed learning guide (PDF) on four trading-desk businesses and what they trade. Write it so a strong sophomore understands everything: intuition first, then mechanics, then math.

0. One-page executive breakdown: each desk in 5 lines (what it does, clients, how it makes money, main risk, the one product to know cold).
1. Primer:
   - sell side vs buy side. Kenneth had these flipped: JPM/GS/MS/Citi are SELL side (dealers); BlackRock/Blackstone/PIMCO/hedge funds are BUY side. Say it plainly.
   - flow vs structured
   - forwards vs futures vs swaps vs options
   - OTC vs exchange-traded, CCP clearing, margin, ISDA/CSA
   - the SOFR transition
   - Greeks; DV01/CS01
2. CONVERTIBLES: bond floor, conversion ratio/price, parity, premium, call/put features; delta/gamma/vega/credit; convertible arbitrage; new-issue flow; asset swaps; binomial pricing with Tsiveriotis–Fernandes; the 2005 and 2008 convert-arb drawdowns.
3. XVA: CVA/DVA/FVA/ColVA/KVA/MVA; EE/PFE/EPE; CVA = (1−R)·Σ EE(t)·ΔPD(t), with a worked example; how the charge enters a client price; hedging (CDS, rates); CSA terms; why the desk exists post-2008; Basel III CVA charge, SA-CCR and FRTB-CVA at a high level.
4. EXOTICS: barriers (and in-out parity), digitals, Asians, lookbacks, autocallables/structured notes, quantos, variance swaps, rates exotics (callable range accruals, CMS). Closed form vs MC vs PDE; correlation and vol-surface risk; pin risk and gamma near the barrier.
5. RATES: Treasuries, SOFR futures, Treasury futures (CTD, basis), vanilla IRS (valuation, bootstrapping), basis and cross-currency swaps, FRAs, caps/floors (Black-76), swaptions, steepeners/flatteners/butterflies, DV01 hedging. Clients: corporates, pensions/LDI, asset managers, GSEs.
6. For each desk:
   - a typical day
   - P&L attribution (carry, roll-down, delta, gamma, vega, new-deal)
   - one famous loss or lesson (cited)
   - 10 interview questions with model answers
7. Glossary, plus a one-page formula sheet.

Length is whatever it needs (likely 30–50 pages). Use tables, and simple inline SVG payoff and cash-flow diagrams where they help.

OUTPUT:
- HTML: os/career/desks/2026-10-12-desk-products-guide.html
- PDF: os/career/desks/2026-10-12-desk-products-guide.pdf. Render with headless Chrome using its OWN --user-data-dir (otherwise it hangs while desktop Chrome is open). Use static fonts. Check page breaks for clipping.
- os/career/desks/product-spec.json, listing per desk: instruments, inputs, pricing model, Greeks. Another agent building these into the trading game reconciles against it, so write it EARLY (within your first 30 minutes) and refine it later.
- Vault brief: JARVIS/wiki/raw/agents/kenny/2026-10-12-desk-products.md, pointing to the PDF.
- Verify: page count, extract text, spot-check 3 pages.

FINAL MESSAGE: ≤12 lines with paths, page count, and anything you couldn't source.