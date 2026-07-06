# Inbox

_Dump anything here. `/morning` routes it. `/capture <text>` adds with a routing note._

## For your task tool

- [P0] **JARVIS /api/dispatch CSRF bypass** — Ultron P0: hostile tailnet page can drive agent dispatch via text/plain credentialless cross-origin POST (CSRF bypass). Gate: allowlist trusted origins + require CSRF token before anything else ships on the dispatch endpoint. Brief: `JARVIS/wiki/raw/agents/vision/2026-07-01-csrf-credentialless-proxy-forced-preflight.md`
- [P0] **Stanton Company REALTORS** — 13 days stale (last touch Jun 16), 5th+ Chairman P0; deal almost certainly cold. Send last-ditch follow-up today or formally close and re-evaluate ACV. Brief: `JARVIS/wiki/raw/agents/chairman/2026-06-27-executive-brief.md`
- [P0] **Reel factory security (CRON GATED)** — `reel-nightly.ps1` runs `claude -p --dangerously-skip-permissions` with full tools + inherited secrets, fed untrusted state files — prompt-injection to RCE as Kenneth. Cron must stay GATED until tools allowlisted + secrets scrubbed. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-27-reel-factory-and-mcp-connectors.md`
- [P0] **HTTP text channel bearer token UNSET** — Auth fails open; NO-GO until set. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-22-jarvis-http-text-channel.md`
- [P0] **Alt. Ego: 3 tables missing RLS** — `credentials`, `course_completions`, `module_completions` have no migration and no RLS — credential-forgery via PostgREST anon key until fixed. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-29-altego-rls-prep.md`
- [P0] **Alt. Ego R4 reel assets: post ASAP** — 5 reels + full asset pack ready; Colab + CapCut + manual post is 2-3h of work; each day delayed erodes the Jul-15 reach ramp to 1k/wk. Brief: `JARVIS/wiki/raw/agents/midas/2026-07-01-altego-reel-production.md`
- [P1] **Cruise approval backlog: 92 staged** — 64 cold leads (now 14-15d cold) + 28 new first-touch drafts from Jun 26 dispatch. Pipeline frozen; nothing ships without approval. Cold batch: `areas/auctus/cruise/2026-06-21-draft-approval-ready-cold-email-follow-up-sequen/brief.md`. New batch: `JARVIS/wiki/raw/agents/chairman/2026-06-26-executive-brief.md`
- [P1] **Aston PM content: 2 unposted briefs** — PM 24/7 front-door (Jun 26, 3 LinkedIn angles + 2 email variants) + PM fraud/VerifyGate (Jun 30). Post either angle to LinkedIn today; 5-minute action. Briefs: `JARVIS/wiki/raw/agents/aston/2026-06-26-pm-247-front-door.md` · `JARVIS/wiki/raw/agents/aston/2026-06-30-pm-application-fraud-verifygate.md`
- [P1] **Alt. Ego: 6-step deploy checklist** — Code done; Aug 1 beta = 30 days out; Kenneth is sole blocker. Schedule a 2h block; wait for Vision Jul-2 Supabase audit result before running step 1. Details: `areas/alt-ego/state.md`. Brief: `JARVIS/wiki/raw/agents/chairman/2026-07-02-executive-brief.md`
- [P1] **PropSignal: hardcoded demo credential committed** — `demo@propsignal.ai` in `scripts/seed_test_user.py`. Delete auth user before client link ships. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-24-prop-signal-discovery-crm-audit.md`
- [P1] **agent-browser NO-GO** — Real skill instructions in unauditable fetched binary + native binary with no checksum/signature. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-22-skill-supply-chain.md`
- [P1] **Playwright SSRF** — `--blocked-origins` not blocking port-bearing localhost; CIDR entries dead; redirects bypass all filters. Brief: `JARVIS/wiki/raw/agents/vision/2026-06-22-ssrf-confused-deputy-llm-browser-agents.md`
- [P1] **PropSignal enterprise shell: RLS untested** — Friday deploy gated: new tables (invitations/org_billing/usage_events) ship correct-on-inspection RLS that has NEVER been live cross-tenant tested. Apply 018/019 to staging + run the RLS suite before go. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-29-propsignal-enterprise-shell.md`
- [P1] **deals.json verified count reset to 0** — Jul 1 log.csv shows 20 phone-verified events from dyno but none persisted; likely dyno-timeout side effect or BOM bug recurrence; replay durable log to recover verified state. Brief: `JARVIS/wiki/raw/agents/chairman/2026-07-02-executive-brief.md`
- [P2] **Fail-open auth on local JARVIS services** — Vision→Ultron: applies to jarvis local services; focused mini-audit for this class. Brief: `JARVIS/wiki/raw/agents/vision/2026-06-29-fail-open-auth-local-services.md`
- [P2] **MCP npx supply chain** — `.mcp.json` still running `@playwright/mcp@0.0.76` via `npx -y`; install scripts re-run on every scheduled job. Brief: `JARVIS/wiki/raw/agents/vision/2026-06-24-mcp-npx-supply-chain-integrity.md`
- [P2] **npm install-time supply chain audit** — Vision→Ultron: applies to jarvis, alt-ego, auctus. Mini-audit needed for this class of risk. Brief: `JARVIS/wiki/raw/agents/vision/2026-06-27-npm-electron-install-time-supply-chain.md`
- [P2] **Supabase service-role vs RLS client split audit** — Vision→Ultron: service-role client silently bypassing RLS on user-facing read paths; applies to auctus (leadgen-enterprise) + alt-ego + jarvis. Mini-audit needed. Brief: `JARVIS/wiki/raw/agents/vision/2026-07-02-supabase-service-role-vs-rls-client-split.md`
- [P2] **PostgREST OR-filter injection** — Vision→Ultron: OR-filter injection class applies to auctus (leadgen-enterprise + PropSignal); focused mini-audit needed. Brief: `JARVIS/wiki/raw/agents/vision/2026-07-03-postgrest-or-filter-injection.md`

---

[DECIDE] **Alt. Ego Brotherhood positioning** — Maybach: Rosebud now owns solo "know-yourself" axis; proposed: lock Brotherhood as load-bearing beta differentiator (identity made social + provable), promoting it from "third world, later" to must-ship beta. Bugatti Jun-27 confirms "become best version of yourself" is category wallpaper and the creator/community loop is genuinely uncontested — Brotherhood = must-ship differentiator; ferrari/midas content direction is architecturally blocked until this is decided. **Update (Jul 2):** Ferrari prove-ritual-decode landed — gives the concrete 4-beat mechanical model; this IS the Brotherhood Prove spec. Answer at `runtime/agent-replies/20260621-183459-maybach-0.md` so Midas can build the Prove layer into Week 2 content. Candidate `/compass refresh`. Briefs: `JARVIS/wiki/raw/agents/maybach/2026-06-21-altego-rollup.md` · `JARVIS/wiki/raw/agents/bugatti/2026-06-27-momo-first-voyage-deep-map.md` · `JARVIS/wiki/raw/agents/ferrari/2026-07-02-prove-ritual-decode.md`

[DECIDE] **AV driver-state paper clip** — Clipper flagged: "Risk-Aware Selective Multimodal Driver Monitoring" has zero connection to any existing entity; cannot satisfy §4a without fabricating a link. Discard the raw file or keep as a standalone reference? File: `JARVIS/wiki/raw/web/2026-06-27-risk-aware-selective-multimodal-driver-monitoring-with-drive.md`

[DECIDE] **LeVo 2 clipping (AI music/song generation)** — Clipper could not connect to any existing entity. Ingest as standalone reference or discard? Brief: `queue/clippings/2026-06-30-levo-2-stable-and-melodious-song-generation-via-hierarchical.md`

---

[?] 2026-05-15 -- "I need to reach 1 Million USD revenue in 2 weeks for Auctus Systems & Ops" (timeframe long past; likely aspirational voice note)
[?] 2026-05-15-05-19 -- garbled voice fragments: "/focus", "Can you hear me?", "I'm just working on the lead track", "Octas working on lead trackers", "I'm going to go ahead and get the", "We will see you in June.", "I miss him so badly. I just want to help him make his son like a... Me neither.", "age harvest age harvest age", "H-R-Vist, H-R-Vist, H-R-Vist, H-R-Vist.", "Can I be careful?", "inbox.", "for our agent to do this work.", "on.", "Where is he?"
[?] 2026-05-22 -- "dispatch" (truncated, no context)
[?] 2026-05-24 -- "what is two plus two" and "what did I decide about pricing" (stale voice queries; no current context)
[?] 2026-05-24 -- "[UNROUTED] park the auctus website work" (x2, stale May park commands -- work has moved on)
[?] 2026-05-30 -- "like what's it called like exams ended I built Jarvis out basically." (voice fragment)
[?] 2026-06-18 13:47-14:24 -- ~60 ambient voice captures; appears to be background audio from graduation-related events (overheard family/classmate conversations, basketball, ceremony). No work intent. All noise -- flag if any line has meaning Kenneth wants to recover.
[2026-07-04 11:13] inbox-processor ran — (no wiki brief — see C:\Users\lionelke\Downloads\JARVIS\runtime\agents\inbox-processor\2026-07-04T11-05-14.log) (turns=11, cost=$0.6068)
[2026-07-04 11:13] bugatti ran — `JARVIS/wiki/raw/agents/bugatti/2026-07-04-status-ai-encroachment-recheck.md (turns=8, cost=$2.2874)
[2026-07-04 11:15] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-04-markets-postclose.md (turns=6, cost=$1.308)
[2026-07-04 11:15] vision ran — JARVIS/wiki/raw/agents/vision/2026-07-04-rls-execute-security-definer-linter.md (turns=9, cost=$2.27)
[2026-07-04T05:00:00] [P1] chairman escalation — alt-ego: Both Jul-15 ramps formally unreachable (11d, 0 sends, 0 posts) -- propose /compass refresh: Auctus 2 calls/wk by Jul-31, Alt.Ego 1k reach/wk by Jul-22  Brief: JARVIS/wiki/raw/agents/chairman/2026-07-04-executive-brief.md
[2026-07-04T05:00:00] [P1] chairman escalation — alt-ego: Ultron RLS bounded retry ran inline Jul 3 -- gate status UNKNOWN; Kenneth must confirm credentials/course_completions/module_completions RLS before starting 6-step deploy checklist  Brief: JARVIS/wiki/raw/agents/ultron/2026-06-29-altego-rls-prep.md
[2026-07-04T05:00:00] [P1] chairman escalation — alt-ego: Brotherhood positioning 13d unanswered -- Ferrari 4-beat prove-ritual model is the spec; answer runtime/agent-replies/20260621-183459-maybach-0.md unlocks Midas Week-2 content  Brief: JARVIS/wiki/raw/agents/ferrari/2026-07-02-prove-ritual-decode.md
[2026-07-04 11:16] chairman ran — JARVIS/wiki/raw/agents/chairman/2026-07-04-executive-brief.md (turns=20, cost=$0.8886)
[2026-07-04 11:18] chairman ran — JARVIS/wiki/raw/agents/chairman/2026-07-04-executive-brief.md (turns=21, cost=$1.0579)
[2026-07-04 11:20] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-04-markets-midday.md (turns=6, cost=$1.6689)
[2026-07-04 12:42] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-04-markets-midday.md (turns=5, cost=$1.7922)
[2026-07-04 15:09] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-04-markets-preclose.md (turns=5, cost=$1.4521)
[2026-07-04 16:20] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-04-markets-close.md (turns=4, cost=$0.9875)
[2026-07-04 22:02] kenny SKIPPED — daily budget $7 hit (today: $7.20859685)
- [2026-07-05 13:57] feed-puller dropped 2 new clipping(s) into the triage queue
[2026-07-05 15:12] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-05-markets-preclose.md (turns=6, cost=$1.8996)
[2026-07-05 16:05] aston ran — JARVIS/wiki/raw/agents/aston/2026-07-05-pm-frontdesk-afterhours-leasing.md (turns=5, cost=$1.8092)
[2026-07-05 16:05] autoresearch improved aston: 15/20 -> 19/20 (1 iters, $1.81)
[2026-07-05 16:26] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-05-markets-close.md (turns=5, cost=$1.8582)
[2026-07-05 17:36] kenny ran — JARVIS/wiki/raw/agents/kenny/2026-07-05-markets-postclose.md (turns=7, cost=$1.3264)
[2026-07-05 18:04] rolls ran — JARVIS/wiki/raw/agents/rolls/2026-07-05-auctus-rollup.md (turns=23, cost=$2.2079)
- [2026-07-05 20:12] feed-puller dropped 3 new clipping(s) into the triage queue
- [2026-07-05 21:19] one line status please
- [2026-07-06 09:35] feed-puller dropped 5 new clipping(s) into the triage queue
