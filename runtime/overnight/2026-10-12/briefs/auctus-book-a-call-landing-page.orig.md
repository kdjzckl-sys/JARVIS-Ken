<!-- Original brief of agent ac106879f11281c0e (Auctus book-a-call landing page), launched by session 1c3b253d on 2026-10-12, died 23:09 ET when that session ended. Extracted verbatim. -->

Context: Auctus Systems & Ops is Kenneth's AI-ops consulting business. Its #1 goal right now is BOOKED CALLS: it has missed its weekly target for 10 straight weeks at 0 calls/week. Kenneth asked tonight, 2026-10-12, for a brand-new landing page: a headline, what Auctus does for them, testimonials or his work as proof, and book a call. He's away until about 21:30 ET.
Rules:
- Never `cd`; use absolute paths.
- Don't use claude-in-chrome tools; use the playwright MCP for screenshots.
- DISK: C: has ~3 GB free, shared. Check (PowerShell Get-PSDrive C) before npm install or builds; under 1.5 GB, skip the build and report it. Never delete anything.

Read first (memory dir C:\Users\lionelke\.claude\projects\C--Users-lionelke-Downloads-JARVIS\memory\): project_auctus_website.md (the site repo is OUTSIDE JARVIS; live price $2,500), project_auctus_client_portal.md, project_auctus_pipeline_composition.md (61% RE brokerage), feedback_auctus_call_days_fri_sat.md (calls Fri+Sat only, Calendly 12h notice), project_production_stack_checklist.md. Also read the current Auctus positioning in C:\Users\lionelke\Downloads\JARVIS\os\auctus\ and areas/auctus/aston/, and the latest mercedes/aston briefs in JARVIS/wiki/raw/agents/.

BUILD, in the existing site repo and its existing stack and brand, as a new route (e.g. /book) or a homepage variant on a branch:
- Hero: a specific outcome headline for the real ICP, a subhead, and a primary "Book a 20-min call" CTA.
- What we do: 3 concrete outcomes plus 3-step "how it works".
- PROOF, real only. Use systems Kenneth actually shipped (the live client portal and the others on disk), described accurately. TESTIMONIALS ONLY if a real quote with attribution exists on disk. Never write, paraphrase into existence, or placeholder a testimonial. If none exists, leave the section out and report that a real client quote is the single biggest missing asset.
- Pricing: consistent with the live site.
- Booking: a Calendly inline embed using the existing event link. Find it with the Calendly MCP read tools (calendly_list_event_types / whoami) or the current site. Don't create or modify event types.
- Short FAQ. Mobile-first, fast, accessible (WCAG AA), with a UTM/?via= capture if the site already has one.

SHIP:
- Build green.
- Screenshot with playwright at 390px and 1440px.
- Deploy to a Vercel PREVIEW only (CLI; per memory the Vercel MCP may 403). Do NOT promote to production or touch the live domain: promoting is Kenneth's click.
- Commit on a branch.

FINAL MESSAGE (≤12 lines):
- the preview URL
- screenshots
- the headline used
- what proof is shown and its source
- the promote command for Kenneth
- missing assets