STATUS: DONE

## Done
- [x] Read rules + both briefs; reviewed product-spec.json (rev 1)
- [x] Worked examples computed: _build/calc.py -> _build/calc-out.txt (all ILLUSTRATIVE)
- [x] Source verification (JPM FVA $1.5bn Q4'13 SEC 8-K; BCBS 2/3 CVA losses 2011; GM/Kerkorian 2005; Sept 2008 convert arb -11.25% Hennessee; Natixis EUR259-260m 2018; BoE LDI GBP65bn Sept 2022; CME SR3 $25/bp; SEC UST clearing Dec-2026/Jun-2027; synthetic LIBOR end 30-Sep-2024; BCBS d507 Jul-2020; dealer SHORT correlation on worst-ofs)
- [x] HTML written in 8 chunks (_build/parts/00..07), assembled
- [x] PDF rendered (build lock taken/released twice, own --user-data-dir, disk checked: 2.84 GB before render)
- [x] Verified: 51 pages; 0 replacement chars; 74 sigma glyphs extracted; 31 ILLUSTRATIVE tags; all 4 SVG figures present; chapter starts p3 exec (one page), p4 primer, p10 converts, p19 XVA, p28 exotics, p37 rates, p46 glossary, p49 formula sheet (one page), p50 sources. Spot-checked p3, p4, p16, p22, p36.
- [x] product-spec.json -> revision 2 (valid JSON, keys unchanged)
- [x] Vault brief written
- [x] Removed own Chrome profile dir (_build/chrome-profile)

## Files
- C:/Users/lionelke/Downloads/JARVIS/os/career/desks/2026-10-12-desk-products-guide.pdf (51 pp, 1.27 MB)
- C:/Users/lionelke/Downloads/JARVIS/os/career/desks/2026-10-12-desk-products-guide.html
- C:/Users/lionelke/Downloads/JARVIS/os/career/desks/product-spec.json (revision 2)
- C:/Users/lionelke/Downloads/JARVIS/JARVIS/wiki/raw/agents/kenny/2026-10-12-desk-products.md
- C:/Users/lionelke/Downloads/JARVIS/os/career/desks/_build/ (calc.py, calc-out.txt, verify.py, render.log, parts/00..07)

## Next
Nothing. Optional: /ingest the vault brief; rerun calc.py with live SOFR/UST levels before a superday.

## Notes for Kenneth
- Read order: p3 exec page, then the primer (p4-9), then one desk per sitting. Each desk ends with 10 interview Q&As.
- Fix for the trading-floor game: product-spec rev 1 had the dealer LONG correlation on worst-of autocallables. That was wrong; the dealer is SHORT (Risk.net). Rev 2 fixes the value and keeps every key.
- Every worked number is ILLUSTRATIVE (made-up inputs, script in _build/calc.py), not a market quote.
- Not sourced: current US Basel III endgame / CVA-framework status; BoE's final 2022 gilt purchase total; Q1 2020 dividend-cancellation loss amounts; real CME conversion factors (the CTD example simplifies them).
- Nothing was sent or published, and nothing was pushed.
