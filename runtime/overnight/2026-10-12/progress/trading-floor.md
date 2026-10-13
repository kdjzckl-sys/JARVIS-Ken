STATUS: DONE

## Done
- [x] Derivatives Desks mode shipped at http://127.0.0.1:3043/desks — rates, exotics, convertibles, XVA; sell-side (JPM, GS, MS, Citi, BofA) vs buy-side (BlackRock, Blackstone, PIMCO, Citadel, Bridgewater, corporate treasurer) seats; AI fills the other seat
- [x] Full RFQ cycle per desk: client RFQ → dealer quote (mid ± bid/offer ± CVA/FVA) → accept/walk with cover shown → dealer hedge → simulated days → live P&L + risk panel (DV01, delta, gamma, vega, CS01, CVA)
- [x] Live rates via /api/rates (NY Fed SOFR/EFFR + FRED H.15, keyless, each leg dated); dated snapshot 2026-10-08 labelled amber; never shown as live
- [x] Product card (5 lines + payoff sketch) for all 20 instruments; instruments reconciled with os/career/desks/product-spec.json
- [x] Tests on the committed branch: 310/310 (183 engine + 127 new), tsc clean, next build green — all verified in a clean worktree, not just the dirty tree. Kenneth's dirty tree: 345/345. npm run realism: 59/60 (unchanged baseline)
- [x] Browser click-through on every desk, both seats, at 1440 and 390 (Playwright)
- [x] Commits on derivatives-desks: 9d07d1b (a lib), 1a4a777 (b rates), acda17b (c-g), b4fc5ab + 4c36b8d (README). master fast-forwarded locally to 4c36b8d (old master 4973672; repo has no remote, nothing pushed)
- [x] Dev server killed (own PID tree), build lock released, temp worktrees removed (node_modules intact)

## Files
- Repo C:/Users/lionelke/Downloads/trading-floor: lib/desks/{math,curve,env,equity,rates,exotics,credit,converts,xva,products,quote,cards,game}.ts; components/desks/{DeskFloor,Waterfall,RiskPanel,XvaDesk,ProductCard,LineChart,ParamFields}.tsx + fmt.ts; app/desks/page.tsx; app/api/rates/route.ts; data/rates-snapshot.json; test/desks/{pricing,products,game}.test.ts; README.md
- Screenshots C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/trading-floor-out/: desks-setup-1440, rates-dealer-1440, rates-dealer-after-hedge-1440, rates-dealer-390, rates-client-1440, rates-client-390, exotics-dealer-1440, exotics-dealer-hedged-1440, convertibles-dealer-1440, convertibles-dealer-hedged-1440, xva-desk-1440, xva-desk-390 (.png); logs build.log, clean-build.log, clean-test.log, realism.log

## Next
Nothing. Launch: `npm run dev` in C:/Users/lionelke/Downloads/trading-floor, open http://127.0.0.1:3043/desks

## Notes for Kenneth
- Your ~1,700 lines of UNCOMMITTED 09-08 work (Campaign, Scenarios, Terminal, player.ts…) are untouched and still uncommitted; my commits add only my own paths. That's also why I did not add a /desks link to the home page (app/page.tsx is in that dirty set) — add one when you commit it.
- master fast-forwarded per the brief (all gates green on the clean branch). Undo: `git -C C:/Users/lionelke/Downloads/trading-floor branch -f master 4973672` (from another branch).
- SOFR curve is a labelled PROXY (no free SOFR swap curve): SOFR fixing + UST curve shifted by SOFR − 1M bill (−27bp on 10-08). Equity index, convertible issuer, all vols and institution CDS spreads are ILLUSTRATIVE.
- Known limits: trades don't age (no theta/carry in P&L); one-factor parallel-shift exposure, no wrong-way risk; TY basket illustrative, delivery options ignored; autocall KI at maturity only; Asian/autocall/lookback XVA uses the martingale bound. Not built from the spec: MVA, KVA, ColVA, variance swaps, CMS, range accruals, xccy swaps, quanto in the UI (quanto is in the lib + tested).
- Security: no auth/secrets/user data — public keyless rate fetches via a server route with timeouts. No Ultron gate needed for a local paper-trading tool; route it to /audit if this is ever deployed.
