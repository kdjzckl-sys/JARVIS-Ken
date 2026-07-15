# Inbox

_Dump anything here. `/morning` routes it. `/capture <text>` adds with a routing note._

## For your task tool

- [P0] **JARVIS /api/dispatch CSRF bypass** — Ultron P0: hostile tailnet page can drive agent dispatch via text/plain credentialless cross-origin POST (CSRF bypass). Gate: allowlist trusted origins + require CSRF token before anything else ships on the dispatch endpoint. Brief: `JARVIS/wiki/raw/agents/vision/2026-07-01-csrf-credentialless-proxy-forced-preflight.md`
- [P0] **Stanton Company REALTORS** — 13 days stale (last touch Jun 16), 5th+ Chairman P0; deal almost certainly cold. Send last-ditch follow-up today or formally close and re-evaluate ACV. Brief: `JARVIS/wiki/raw/agents/chairman/2026-06-27-executive-brief.md`
- [P0] **Reel factory security (CRON GATED)** — `reel-nightly.ps1` runs `claude -p --dangerously-skip-permissions` with full tools + inherited secrets, fed untrusted state files — prompt-injection to RCE as Kenneth. Cron must stay GATED until tools allowlisted + secrets scrubbed. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-27-reel-factory-and-mcp-connectors.md`
- [P0] **HTTP text channel bearer token UNSET** — Auth fails open; NO-GO until set. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-22-jarvis-http-text-channel.md`
- [P0] **Alt. Ego: 3 tables missing RLS** — `credentials`, `course_completions`, `module_completions` have no migration and no RLS — credential-forgery via PostgREST anon key until fixed. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-29-altego-rls-prep.md`
- [P0] **Alt. Ego R4 reel assets: post ASAP** — 5 reels + full asset pack ready; Colab + CapCut + manual post is 2-3h of work; each day delayed erodes the Jul-15 reach ramp to 1k/wk. Brief: `JARVIS/wiki/raw/agents/midas/2026-07-01-altego-reel-production.md`
- [P1] **JARVIS cockpit: next.js at EOL 9.3.3** — Ultron P1 (Jul 8): next pinned+installed at EOL 9.3.3, incompatible with App Router/server-action/React-19; CVE tail + untrustworthy deploy artifact. Brief: `JARVIS/wiki/raw/agents/ultron/2026-07-08-jarvis-web-cockpit.md`
- [P1] **Cruise approval backlog: 92 staged** — 64 cold leads (now 14-15d cold) + 28 new first-touch drafts from Jun 26 dispatch. Pipeline frozen; nothing ships without approval. Cold batch: `areas/auctus/cruise/2026-06-21-draft-approval-ready-cold-email-follow-up-sequen/brief.md`. New batch: `JARVIS/wiki/raw/agents/chairman/2026-06-26-executive-brief.md`
- [P1] **Aston PM content: 2 unposted briefs** — PM 24/7 front-door (Jun 26, 3 LinkedIn angles + 2 email variants) + PM fraud/VerifyGate (Jun 30). Post either angle to LinkedIn today; 5-minute action. Briefs: `JARVIS/wiki/raw/agents/aston/2026-06-26-pm-247-front-door.md` · `JARVIS/wiki/raw/agents/aston/2026-06-30-pm-application-fraud-verifygate.md`
- [P1] **Alt. Ego: 6-step deploy checklist** — Code done; Aug 1 beta = 30 days out; Kenneth is sole blocker. Schedule a 2h block; wait for Vision Jul-2 Supabase audit result before running step 1. Details: `areas/alt-ego/state.md`. Brief: `JARVIS/wiki/raw/agents/chairman/2026-07-02-executive-brief.md`
- [P1] **PropSignal: hardcoded demo credential committed** — `demo@propsignal.ai` in `scripts/seed_test_user.py`. Delete auth user before client link ships. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-24-prop-signal-discovery-crm-audit.md`
- [P1] **agent-browser NO-GO** — Real skill instructions in unauditable fetched binary + native binary with no checksum/signature. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-22-skill-supply-chain.md`
- [P1] **Playwright SSRF** — `--blocked-origins` not blocking port-bearing localhost; CIDR entries dead; redirects bypass all filters. Brief: `JARVIS/wiki/raw/agents/vision/2026-06-22-ssrf-confused-deputy-llm-browser-agents.md`
- [P1] **PropSignal enterprise shell: RLS untested** — Friday deploy gated: new tables (invitations/org_billing/usage_events) ship correct-on-inspection RLS that has NEVER been live cross-tenant tested. Apply 018/019 to staging + run the RLS suite before go. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-29-propsignal-enterprise-shell.md`
- [P1] **deals.json verified count reset to 0** — Jul 1 log.csv shows 20 phone-verified events from dyno but none persisted; likely dyno-timeout side effect or BOM bug recurrence; replay durable log to recover verified state. Brief: `JARVIS/wiki/raw/agents/chairman/2026-07-02-executive-brief.md`
- [P1] **Alt. Ego: IG handle unconfirmed** — Chairman escalation (Jul 10, x2): IG handle unconfirmed + zero reference accounts named; Ferrari cannot run IG format audit or post anything; entire reach north-star blocked. Confirm handle or stand up the account this week. Briefs: `JARVIS/wiki/raw/agents/chairman/2026-07-10-executive-brief.md` · `JARVIS/wiki/raw/agents/maybach/2026-07-05-altego-rollup.md`
- [P1] **Alt. Ego: Bugatti write-tool broken** — Chairman escalation (Jul 10): 4th timeout/no-output in a row; IG format audit gate stuck; Alt. Ego reach north-star at zero with 12 days to Jul-22 target. Brief: `JARVIS/wiki/raw/agents/chairman/2026-07-10-executive-brief.md`
- [P2] **IPv6/SSRF mini-audit (Wire 2)** — Vision: IPv6 transition SSRF blocklist applies to auctus (revengine safeFetch.ts) + jarvis (playwright-MCP blocklist); focused Ultron mini-audit needed. Brief: `JARVIS/wiki/raw/agents/vision/2026-07-08-ipv6-transition-ssrf-blocklist.md`
- [P2] **Fail-open auth on local JARVIS services** — Vision→Ultron: applies to jarvis local services; focused mini-audit for this class. Brief: `JARVIS/wiki/raw/agents/vision/2026-06-29-fail-open-auth-local-services.md`
- [P2] **MCP npx supply chain** — `.mcp.json` still running `@playwright/mcp@0.0.76` via `npx -y`; install scripts re-run on every scheduled job. Brief: `JARVIS/wiki/raw/agents/vision/2026-06-24-mcp-npx-supply-chain-integrity.md`
- [P2] **npm install-time supply chain audit** — Vision→Ultron: applies to jarvis, alt-ego, auctus. Mini-audit needed for this class of risk. Brief: `JARVIS/wiki/raw/agents/vision/2026-06-27-npm-electron-install-time-supply-chain.md`
- [P2] **Supabase service-role vs RLS client split audit** — Vision→Ultron: service-role client silently bypassing RLS on user-facing read paths; applies to auctus (leadgen-enterprise) + alt-ego + jarvis. Mini-audit needed. Brief: `JARVIS/wiki/raw/agents/vision/2026-07-02-supabase-service-role-vs-rls-client-split.md`
- [P2] **PostgREST OR-filter injection** — Vision→Ultron: OR-filter injection class applies to auctus (leadgen-enterprise + PropSignal); focused mini-audit needed. Brief: `JARVIS/wiki/raw/agents/vision/2026-07-03-postgrest-or-filter-injection.md`
- [P2] **Supabase authorization-layering audit** — Vision→Ultron (Jul 10): USING(true) policy relied on as a control / anon over-privilege on a server-side-only surface applies to alt-ego + jarvis; focused mini-audit needed. Brief: `JARVIS/wiki/raw/agents/vision/2026-07-10-supabase-authorization-layering-grant-rls-composition.md`
- [P2] **Lethal-trifecta account-scoped MCP isolation** — Vision→Ultron (Jul 11): Vercel MCP grant + daemon/loop/scraper sessions exposes jarvis + alt-ego/auctus prod secrets in Vercel-readable env — focused mini-audit needed for this class. Brief: `JARVIS/wiki/raw/agents/vision/2026-07-11-lethal-trifecta-account-scoped-mcp-isolation.md`

---

[DECIDE] **Alt. Ego Brotherhood positioning** — Maybach: Rosebud now owns solo "know-yourself" axis; proposed: lock Brotherhood as load-bearing beta differentiator (identity made social + provable), promoting it from "third world, later" to must-ship beta. Bugatti Jun-27 confirms "become best version of yourself" is category wallpaper and the creator/community loop is genuinely uncontested — Brotherhood = must-ship differentiator; ferrari/midas content direction is architecturally blocked until this is decided. **Update (Jul 2):** Ferrari prove-ritual-decode landed — gives the concrete 4-beat mechanical model; this IS the Brotherhood Prove spec. Answer at `runtime/agent-replies/20260621-183459-maybach-0.md` so Midas can build the Prove layer into Week 2 content. Candidate `/compass refresh`. Briefs: `JARVIS/wiki/raw/agents/maybach/2026-06-21-altego-rollup.md` · `JARVIS/wiki/raw/agents/bugatti/2026-06-27-momo-first-voyage-deep-map.md` · `JARVIS/wiki/raw/agents/ferrari/2026-07-02-prove-ritual-decode.md`

[DECIDE] **AV driver-state paper clip** — Clipper flagged: "Risk-Aware Selective Multimodal Driver Monitoring" has zero connection to any existing entity; cannot satisfy §4a without fabricating a link. Discard the raw file or keep as a standalone reference? File: `JARVIS/wiki/raw/web/2026-06-27-risk-aware-selective-multimodal-driver-monitoring-with-drive.md`

[DECIDE] **LeVo 2 clipping (AI music/song generation)** — Clipper could not connect to any existing entity. Ingest as standalone reference or discard? Brief: `queue/clippings/2026-06-30-levo-2-stable-and-melodious-song-generation-via-hierarchical.md`

[DECIDE] **Alt. Ego IG account + fleet unblock** — Maybach (Jul 12): does the live IG account exist and what is the handle? Name 2-3 reference accounts for reel format match — or instruct the fleet to ship X + Reddit cuts now (no IG format needed) while you stand it up. Fleet (midas + pagani) has been idle 11+ days on this one call. Answer: `runtime/agent-replies/20260712-183623-maybach-0.md`. Brief: `JARVIS/wiki/raw/agents/maybach/2026-07-12-altego-rollup.md`

---

[?] 2026-05-15 -- "I need to reach 1 Million USD revenue in 2 weeks for Auctus Systems & Ops" (timeframe long past; likely aspirational voice note)
[?] 2026-05-15-05-19 -- garbled voice fragments: "/focus", "Can you hear me?", "I'm just working on the lead track", "Octas working on lead trackers", "I'm going to go ahead and get the", "We will see you in June.", "I miss him so badly. I just want to help him make his son like a... Me neither.", "age harvest age harvest age", "H-R-Vist, H-R-Vist, H-R-Vist, H-R-Vist.", "Can I be careful?", "inbox.", "for our agent to do this work.", "on.", "Where is he?"
[?] 2026-05-22 -- "dispatch" (truncated, no context)
[?] 2026-05-24 -- "what is two plus two" and "what did I decide about pricing" (stale voice queries; no current context)
[?] 2026-05-24 -- "[UNROUTED] park the auctus website work" (x2, stale May park commands -- work has moved on)
[?] 2026-05-30 -- "like what's it called like exams ended I built Jarvis out basically." (voice fragment)
[?] 2026-06-18 13:47-14:24 -- ~60 ambient voice captures; appears to be background audio from graduation-related events (overheard family/classmate conversations, basketball, ceremony). No work intent. All noise -- flag if any line has meaning Kenneth wants to recover.
[?] 2026-07-05 21:19 -- "one line status please" (voice capture; no context for what status was being requested)
- [2026-07-14 09:44] feed-puller dropped 5 new clipping(s) into the triage queue
[2026-07-14T09:48:03] [P1] chairman escalation — alt-ego: Midas write-block unconfirmed fixed: Kenneth said ok-fix-it Jul-11; midas still dark 11 days with no durable briefs landing — verify write allowlist includes wiki/raw/agents/midas/ before next midas dispatch  Brief: JARVIS/wiki/raw/agents/maybach/2026-07-12-altego-rollup.md
[2026-07-14T09:50:01] [P1] chairman escalation — auctus: Cruise PM batch staged in cockpit -- Kenneth send-click still the only gate; 17 days to Jul-31 call target  Brief: JARVIS/wiki/raw/agents/rolls/2026-07-12-auctus-rollup.md
[2026-07-14 09:41] Vision→Ultron (Wire 2): safe-redirect-validation (open redirect on auth callback ?next= / redirectTo) applies to alt-ego, jarvis — consider a focused mini-audit for this class. Brief: JARVIS/wiki/raw/agents/vision/2026-07-14-safe-redirect-validation.md
[2026-07-14T09:50:05] [P1] chairman escalation — auctus: Stanton 44 days at proposal, no ACV, no movement -- close or kill today; zombie deal blocking conversion read  Brief: JARVIS/wiki/raw/agents/rolls/2026-07-12-auctus-rollup.md
[2026-07-14 09:50] chairman ran — JARVIS/wiki/raw/agents/chairman/2026-07-14-executive-brief.md (turns=28, cost=$1.0512)
[2026-07-14 09:50] vision ran — JARVIS/wiki/raw/agents/vision/2026-07-14-safe-redirect-validation.md (turns=11, cost=$2.6398)
[2026-07-14 09:51] aston ran — JARVIS/wiki/raw/agents/aston/2026-07-14-pm-frontdesk-leasing-front-door.md (turns=6, cost=$1.5505)
[2026-07-14 09:53] dyno ran — JARVIS/wiki/raw/agents/dyno/routing-2026-07-14-0952.md (turns=17, cost=$1.8754)
[2026-07-14 09:54] chairman ran — JARVIS/wiki/raw/agents/chairman/2026-07-14-executive-brief.md (turns=21, cost=$1.3205)
- [2026-07-14 09:49] clipping ingested (auto): **Proof of Care in the Age of A.I**[2026-07-14 09:57] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-14-markets-open.md (turns=5, cost=$1.2554)
[2026-07-14 09:59] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-14-markets-open.md (turns=11, cost=$1.6454)
[2026-07-14 10:00] bmw ran — JARVIS/wiki/raw/agents/bmw/2026-07-14-njny-residential-pm-frontdesk.md (turns=6, cost=$6.3434)
- [2026-07-14 09:55] clipping ingested (auto): **RAGU: A Multi-Step GraphRAG Engine with a Compact Domain-Adapted LLM**
[2026-07-14T10:25:12] [P1] ultron escalation — alt-ego: Android intent-filter unverified; auth callback interceptable by any installed app  Brief: JARVIS/wiki/raw/agents/ultron/altego-mobile-audit-2026-07-14.md
[2026-07-14T11:46:40] [kenneth answered flag 20260714-102512-ultron-0] (recorded, no relay): yes also do android development after the ios development is done
[2026-07-14T11:47:05] [kenneth answered flag 20260714-095005-chairman-0] (recorded, no relay): I'll email him today or call him, I sent him email yesterday
[2026-07-14T11:47:16] [kenneth answered flag 20260714-095001-chairman-0] (recorded, no relay): I'll get on that
[2026-07-14T11:48:01] [kenneth answered flag 20260714-094803-chairman-0] (recorded, no relay): please fix it so its not in the dark add write to allowlist for everything
[2026-07-14T11:48:52] [kenneth answered flag 20260714-094711-chairman-0] (recorded, no relay): ok I'll touch base on that tomorrow morning just push all the warm leads to the top of the contacted list in the piepline
[2026-07-14T11:51:05] [kenneth answered flag 20260714-094620-chairman-0] (recorded, no relay): ok, but i want to start local and then expand
[2026-07-14T11:52:25] [kenneth answered flag 20260714-094511-chairman-0] (recorded, no relay): Ok just make sure all the reels are go to go and i'll figure out a way how to give access to my ig for it. But see if you can access it in the browser
[2026-07-14T11:53:53] [kenneth answered flag 20260712-183623-maybach-0] (recorded, no relay): ok the Ig account exists, @altdotego that is the handle, review the notes that the marketing agents have on the startups they're following
[2026-07-14 12:39] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-14-markets-midday.md (turns=11, cost=$1.4304)
[2026-07-14 17:06] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-14-markets-close.md (turns=6, cost=$1.3633)
[2026-07-14 17:09] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-14-markets-postclose.md (turns=3, cost=$1.5027)
- [2026-07-15 10:08] feed-puller dropped 5 new clipping(s) into the triage queue
- [2026-07-15 10:09] clipping ingested (auto): **Measurement Risk in Supervised Financial NLP: Rubric and Metric Sensitivity on JF-ICR**
[2026-07-15T10:17:25] [P0] chairman escalation — alt-ego: IG handle unconfirmed week 4 — Jul-22 is 7 days away at zero reach; confirm handle + 2-3 reference accounts TODAY  Brief: JARVIS/wiki/raw/agents/chairman/2026-07-15-executive-brief.md
[2026-07-15T10:17:36] [P1] chairman escalation — auctus: Aston positioning sprint 4 fails (Jul-8/10/11/14) — all content-mode, never the 4 deliverables; propose Kenneth makes these changes directly (one afternoon)  Brief: JARVIS/wiki/raw/agents/chairman/2026-07-15-executive-brief.md
[2026-07-15T10:17:48] [P1] chairman escalation — auctus: Cold-call queue refreshed 10:11 AM today by lambo (25+ warm phone-verified NJ/NY leads) — make calls NOW; one booking = Auctus north-star from 0 to 1  Brief: JARVIS/wiki/raw/agents/chairman/2026-07-15-executive-brief.md
[2026-07-15T10:17:59] [P1] chairman escalation — alt-ego: Midas write-block unconfirmed fixed — 13 days dark, Brotherhood Week-2 brief still zero output; verify wiki/raw/agents/midas/ is in write allowlist before next dispatch  Brief: JARVIS/wiki/raw/agents/chairman/2026-07-15-executive-brief.md
[2026-07-15 10:19] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-15-markets-open.md (turns=11, cost=$1.5364)
