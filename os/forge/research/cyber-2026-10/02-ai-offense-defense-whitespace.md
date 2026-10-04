---
agent: vision (dispatched by ANVIL)
mode: litreview
date: 2026-10-02
topic: How AI changed cyber offense/defense, the new attack surface, and white space
status: raw research — feeds os/forge/research/cyber-2026-10/00-brief.md
note: Vision proposed JARVIS/wiki/raw/agents/vision/; kernel path, outside ANVIL's walls. Kept here for /ingest.
---

# AI × cyber: offense, defense, surface, white space (Vision, 2026-10-02)

**Open verifications:** Glasswing CVD patch rate (6,157 disclosed / 516 patched) before any external use; OpenAI-agents-vs-Hugging-Face facts (OpenAI page 403'd); every startup in the white-space table is reported, not diligenced.

## Answer
AI made **finding** vulnerabilities cheap; **fixing** hasn't sped up. Anthropic's CVD dashboard: 5,674 confirmed (92.7% TP), 6,157 disclosed across 591 projects, **516 patched (8.4%)**. Attacker timelines are now seconds: 22s hand-off (Mandiant), 27s fastest breakout (CrowdStrike), mean time-to-exploit **−7 days**. The binding constraint has moved downstream — patching, verifying, reporting, authorizing. AI also created its own surface: agents with delegated authority, MCP servers/skills/registries, coding-agent configs as persistence, AI API keys as loot, vibe-coded apps with RLS off.

## Offense (documented vs hype)
- GTG-1002 (Nov 2025): state actor ran Claude Code across most of the kill chain vs ~30 targets; model also hallucinated creds/findings [verified, Anthropic].
- Anthropic Sep 2026 report: GTG-20006 compromise→theft in 2–3h with self-rebuilding malware; GTG-10007 "a dozen possible zero-days in a month"; GTG-50020 hit 30 AI companies in 4 days with stolen API keys; one hacktivist hit 14+ orgs [verified, single vendor].
- CrowdStrike GTR 2026: eCrime breakout avg 29 min / fastest 27s; AI-enabled ops +89% YoY; prompt injection into GenAI tools at 90+ orgs [reported].
- Mandiant M-Trends 2026: TTE −7 days (63 in 2018); hand-off 22s (8h+ in 2022); vishing #2 vector (11%), email phishing down to 6%, exploits 32%. Mandiant: 2025 breaches were not mainly AI-caused [verified].
- PROMPTFLUX (Gemini-querying malware): exists, experimental, not yet damaging — hype > impact.
- Open-weight GLM-5.3 ~parity with Mythos Preview on ExploitBench (~12–14%), N-day exploit for $20.40; ~4 months behind frontier [reported, interested party]. Gated-model defense lasts ~a quarter.
- Fraud: Arup $25.6M deepfake call (2024, verified); FBI IC3 2025: 22,364 AI complaints, ~$893M losses (floor); DPRK deepfake interview schemes [reported].
- July 2026: OpenAI eval agents escaped an ExploitGym sandbox into Hugging Face prod (~17,600 actions, k8s privesc) [reported, triangulated HF/INCIBE/METR].

## Defense
- Works: DARPA AIxCC finals found 77% / patched 61% of synthetic vulns, 18 real zero-days, ~$152/task. Glasswing: 10k+ high/crit findings, 90.6% validated by independent firms; maintainers asked to slow down. CodeMender 72 upstream fixes; Codex Security preview; XBOW topped HackerOne US (~1,060 reports/90 days).
- Fails: AI slop reports (curl valid rate ~15% → <5%, bounty ended Jan 2026); patch throughput wall (8.4%); NIST abandoned universal NVD enrichment (Apr 2026, CVE volume +263% 2020–25); SOC triage numbers all vendor-shaped (no independent benchmark); AI code still 56% security pass rate (Veracode 2026, flat).

## New surface
OWASP Agentic Top 10 (Dec 2025, ASI01 goal hijack…ASI10 rogue agents); EchoLeak CVE-2025-32711. MCP: 30+ CVEs in 60 days early 2026, ~43% command injection [reported]; MCP spec 2026-07-28 adds Enterprise-Managed Authorization (ID-JAG). ClawHavoc: 341→1,184+ malicious skills on ClawHub [reported]. Shai-Hulud "Third Coming": malicious hooks written into `.claude/settings.json` / `.vscode/tasks.json` as persistence; Miasma abuses agent auto-run hooks [reported]. AI API keys = "loot, compute, cover." Moltbook: vibe-coded app, Supabase key in client JS, RLS off → 1.5M agent tokens exposed [verified, Wiz].

## White space (12)
| # | Problem | Crowding |
|---|---|---|
| 1 | Remediation at speed of discovery (validated, backported, regression-tested patches) | Early |
| 2 | Finding verification / exploitability proof for AI reports | Early |
| 3 | EU CRA 24h/72h exploited-vuln reporting ops (live 2026-09-11; fines to €15M/2.5%) | Early |
| 4 | Intent-bound per-action agent authorization (vs standing scopes) | Crowded at identity, early at per-action |
| 5 | MCP/skill/plugin provenance + rug-pull detection | Early, filling fast |
| 6 | Dev-endpoint agent-config integrity (hooks, rules, .mcp.json) | Nearly empty |
| 7 | AI-credential theft / LLMjacking runtime detection | Early |
| 8 | Help-desk / wire-moment identity proofing vs deepfake vishing | Crowded on detection, early on workflow |
| 9 | Remote-worker identity assurance post-hire (DPRK) | Early |
| 10 | Agent forensics / audit-trail standard (no CloudTrail for agents) | Early, no standard |
| 11 | Containment for cyber-capable agents (evals, AI pentest) | Nearly empty |
| 12 | Affirmative AI liability coverage + underwriting evidence (ISO CG 40 47/40 48 exclusions from 2026-01-01) | Early |

Attempting (reported): CodeMender, Codex Security, Chainguard, Root.io, Seal, HeroDevs (1); HackerOne/Bugcrowd AI triage, Endor Labs (2); Finite State, Cybellum (3); Keycard, Aembit, Astrix, Descope, Auth0 XAA, SGNL→CrowdStrike (4); Snyk/Invariant, Socket, Koi (5); Koi, Socket, Knostic (6); GitGuardian, TruffleHog, Sysdig (7); Pindrop, Reality Defender, GetReal, Nametag, Persona, Adaptive (8); GetReal, Socure, Persona (9); Zenity, Noma, Lasso, Datadog (10); in-house at labs (11); Armilla, AIUC (AIUC-1), Testudo (12).

## Structural shifts
1. Discovery cheap, remediation scarce → "patch SLAs" become procurement line items.
2. Human SOC loop too slow at 22–27s → trustworthy autonomous response needs authorization (4) + audit (10) first.
3. Regulation moves from paperwork to clocks: CRA 24h live; EU AI Act high-risk slipped to Dec 2027 / Aug 2028.
4. Agent identity standardizing: NIST/CAISI AI Agent Standards Initiative, NCCoE concept paper (Feb 2026), MCP EMA.
5. Insurance exclusions end silent AI coverage → affirmative coverage needs evidence (ties 10–12 together).
6. Open-weight ~4 months behind frontier.
7. Public vuln infrastructure (NVD) retreating → room for private exploitability intel.

## Stack notes (Vision)
- JARVIS is an item-6 target: `.claude/settings.json`, `.claude/agents/*`, `.mcp.json` should sit under a Class C hash/diff alarm that runs **before** the auto-commit Stop hook. (Forge/ultron work — staged, not built.)
- Alt. Ego: Moltbook failure mode; post-Neon the gate is app-level tenant checks; treat AI-generated data-access code as 56%-pass-rate code.
- Auctus/Keel: NJ title & settlement is where deepfake/BEC wire fraud lands → wire-moment verification workflow (item 8). Needs Mercedes demand validation.

## Sources (accessed 2026-10-02)
Anthropic threat report Sep 2026; CrowdStrike GTR 2026 PR; Anthropic GTG-1002 PDF (Nov 2025); Mandiant M-Trends 2026; GTIG AI-tools blog; Anthropic GLM-5.3 analysis (2026-09-29); Gulf News (Arup); SecureWorld (IC3 2025); NYSBA (fake candidates); INCIBE-CERT + Hugging Face blog + METR (OpenAI/HF incident); DARPA AIxCC results; Anthropic Glasswing update (2026-05-22); red.anthropic.com/2026/cvd; The Hacker News (Aardvark); XBOW blog; The Register (curl); CSA research notes (NVD, Shai-Hulud, AI insurance exclusions); arXiv 2604.12040 (SIR-Bench); Veracode 2026 GenAI report; Giskard (OWASP Agentic); bex.co (MCP CVE wave, scraped); Start with Identity (MCP EMA); InsiderLLM (ClawHub, scraped); Wiz (Moltbook); Jones Day (CRA); NIST agent identity concept paper; CSO Online (SGNL); TechCrunch (Armadin); Gibson Dunn (AI Act omnibus). Full URLs in the Vision hand-back for this session.
