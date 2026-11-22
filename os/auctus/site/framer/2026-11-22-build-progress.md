# Framer homepage build: progress (TORQUE, 2026-11-22)

Brief: `2026-11-21-framer-homepage-brief.md` (same folder).

## Kenneth's answers this session
- New project "Auctus Systems & Ops (draft)": https://framer.com/projects/HOkUXaMfEbADnhxs9Ad3 (workspace "Kenneth's Workspace", FREE plan). Not the "Framer SaaS Website Kit (copy)"; "Alt. Ego Brand Lab" is PRISM's.
- GO on exec for draft canvas/content edits. Publish, domain, page/CMS deletes and custom code (other than the calculator) stay his.
- GO on the calculator as a code component (unpublished).
- Audit = source + remote screenshots now; screenshot pass on the draft later.

## Facts gathered
- Live homepage, Framer remote screenshot (api.screenshot, full page): desktop 1440x9,944 px, phone 390x14,446 px. Targets: under 7,500 and 10,000.
- Live Bottleneck band already shows issues 12 / 11 / 10 (built by the newsletter pipeline). Issue 13 publishes Tue 11-24.
- Calculator math (live): revenue leaking = inquiries x 12 x cold x value; won back = that x close x win-back; hours back = people x hours x 48 weeks x AI share; upside = won back + hours back x cost. Defaults give $172,800 leaking, $51,840 won back, 432 h, $71,280 upside.
- Fonts in Framer: Fraunces (opsz, wght, SOFT, WONK axes), Instrument Sans, JetBrains Mono. All available.
- JSON-LD carries a street address (923 Garden St, Hoboken) and phone. JSON-LD in Framer = custom code = Kenneth's go. Flag the address before carrying it.
- Remote screenshots (api.screenshot in exec) cost no local RAM. Use them for the per-page audit instead of local Playwright.
- LESSON: api.guides.load dumps ~25k tokens of example JSON. Don't load guides.

## Done
- [x] Project created + opened (home page id augiA20Il, Desktop breakpoint WQLkyLRf1).

## Next
- [ ] Tokens + text styles + breakpoints (1200 / 810 / 390)
- [ ] Sections 1-13
- [ ] Calculator code component
- [ ] Screenshots 1440/768/390, grade, write <date>-framer-rating.md
- [ ] Design audit file, switch plan
