---
agent: vision
query: Data-egress boundaries of "static" code-analysis / knowledge-graph dev tools — which invoke a cloud LLM pass by default, how to force AST/offline mode, and a pre-flight checklist for pointing one at a repo with a security inventory or PII
date: 2026-07-06
mode: litreview
domain: devsecops
top_finding: "Static code analysis" is a branding word, not an egress guarantee — a whole class of modern knowledge-graph/AI dev tools run a cloud LLM or embedding pass by default, so the egress boundary is set by the extraction backend, not the label; the near-universal kill-switches are a local model (Ollama), an ignore-file, and keeping output out of git.
applies_to: [jarvis, alt-ego, auctus, general]
connects_to: [2026-07-01-graphifyy-supply-chain, 2026-06-24-mcp-npx-supply-chain-integrity, 2026-06-26-repo-provenance-vs-typosquat-identity, 2026-06-27-npm-electron-install-time-supply-chain, 2026-06-01-secrets-hygiene-end-to-end, 2026-06-22-ssrf-confused-deputy-llm-browser-agents]
---

# Data-egress boundaries of "static" code-analysis / knowledge-graph dev tools

## Mode
litreview — this is a landscape question (map the tool classes, where the egress line actually sits, where practitioners assume wrong) plus a reusable pre-flight checklist. Not a single-fact pulse; not deep enough on one tool to be a dossier (the graphifyy dossier already exists — this generalizes it).

## Answer
"Static code analysis" tells you nothing about data egress anymore. The term historically meant *deterministic AST parsing on your machine* (tree-sitter, ctags, LSP, SCIP/LSIF) — zero network, zero egress. But a growing class of "code knowledge-graph" / "AI codebase understanding" tools wear the same label while running a **cloud LLM or embedding pass by default** to enrich the graph — graphifyy's full build ships the corpus to Anthropic/OpenAI [1]; Cursor's indexer uploads code chunks to compute embeddings server-side [7][8]; Aider builds its repo map locally with tree-sitter but then sends that map plus code to the LLM on every request [5]. The egress boundary is set by **which extraction backend the tool calls**, not by the word "static." For every one of these tools the escape hatch is the same three-part move: force AST-only / point extraction at a local model (Ollama), exclude crown-jewels with an ignore-file, and keep the output directory out of git. Provider "we don't train on API data" (true for Anthropic commercial and OpenAI API by default [3][4]) reduces but does **not** eliminate the risk — the content still transits and is logged, and it still lands back on disk where an auto-committer can immortalize it.

## How it works

**The three tiers of code-analysis tooling, by egress:**

- **Tier 0 — pure-AST / deterministic (zero egress by design).** tree-sitter, universal-ctags, LSP servers, Sourcegraph SCIP/LSIF indexers, semgrep's AST rules. These parse source into a syntax tree or symbol index locally and deterministically; SCIP is "a language-agnostic protocol for indexing source code," self-hostable, run in your own CI with no cloud LLM in the pipeline [6]. No model, no network call inherent to the analysis. This is what "static analysis" *used to* unambiguously mean.

- **Tier 1 — local compute, cloud enrichment (egress on by default, gateable).** Tools that do the structural pass locally but call a remote model/embedding endpoint to add semantics. graphifyy is the exemplar: tree-sitter AST parse **plus** an LLM semantic-extraction pass over the corpus on the first full `graphify .` build, default backend `https://api.anthropic.com`, keyed off standard env vars [1]. Cursor's codebase index: "Cursor will upload your codebase in small chunks to our server to compute embeddings, but all plaintext code for computing embeddings ceases to exist after the life of the request" — embeddings + metadata **including file names** persist server-side; plaintext is discarded post-request [8]. The structural work is local; the *understanding* work is a cloud round-trip.

- **Tier 2 — inherently cloud (egress is the product).** Aider, GitHub Copilot, Cody, Continue. Aider *does* build the repo map locally with tree-sitter and a graph-ranking algorithm to fit a token budget [5] — but the whole point is to send that map plus code to the LLM with each change request. There is no "offline mode" that still does the AI part; the only local-only option is a local model.

**Why the label misleads.** The graphifyy audit is the case study: the package's *code* is clean — no `exec`/`eval`/`shell=True`, strong SSRF guard, stdio-only MCP, no telemetry, no hardcoded keys [1]. It is by any reasonable definition a "static code-analysis tool." Yet its default behavior ships `security-ledger.md` — a line-by-line map of every open P0/P1/P2 across Kenneth's stack — to a third-party API [1]. The vulnerability wasn't in the tool; it was in **the payload the default mode selected** plus what happened to the output afterward. CWE-201 (Insertion of Sensitive Information Into Sent Data) names exactly this: "the code transmits data to another actor, but a portion of the data includes sensitive information that should not be accessible to that actor" — parent CWE-200, sibling to CWE-359 (privacy violation) [9]. The tool is the transmitter; you supplied the sensitive portion by pointing it at the repo.

**How to force AST/offline mode (the general patterns, verified against the specific tools):**
- **AST-only / incremental flag.** graphifyy's `graphify update .` and git-hook rebuild paths are documented AST-only, no API cost [1]. Many Tier-1 tools separate "structural rebuild" from "semantic enrichment" — the incremental/watch path is usually the AST one.
- **Local model backend.** The near-universal kill-switch. graphifyy honors `OLLAMA_BASE_URL` (`http://localhost:11434`) gated behind `GRAPHIFY_ALLOW_LOCAL_PROVIDERS` [1]; extraction never leaves the box. Continue and Cody support local/Ollama backends too. If a tool has *no* local-model option (Cursor index, Copilot), you cannot make its enrichment offline — only turn indexing off or accept the provider's ZDR terms.
- **Ignore-file scoping.** graphifyy honors `.graphifyignore` with full gitignore last-match-wins semantics [1]; Cursor honors `.cursorignore`. Exclude the security inventory, deal/PII data, `decisions/`, `memory.md`, `.env*` *before* the run.
- **Provider zero-retention as the floor, not the ceiling.** Anthropic commercial terms: "Anthropic may not train models on Customer Content from Services" [3]. OpenAI API: data "is not used to train or improve OpenAI models" by default, 30-day abuse-monitoring retention, ZDR available on approval [4]. Cursor Privacy Mode enforces ZDR with both providers and no training [7][8]. These bound *provider-side* misuse. They do nothing about the content transiting the wire, being logged for the retention window, or landing back on your disk.

## How this applies to Kenneth's stack

This brief exists because Kenneth **hit this for real** on 2026-07-01: he pointed `graphifyy v0.9.4` at the JARVIS repo. The concrete surface, not a hypothetical:

- **The exact failure the checklist prevents.** A default `graphify .` build would have (a) shipped `areas/learning/security-ledger.md` — the full open-vuln map of PropSignal, Alt. Ego, and JARVIS — plus `lambo/deals.json` and any `.env*`/`decisions/` to a cloud LLM, and (b) written the extracted graph into `graphify-out/` **inside the repo**, where JARVIS's per-turn auto-commit Stop hook ([[project_autocommit_stop_hook]]) would commit the summarized vuln map into git history — the exact place secrets and maps become unrotatable [1]. The payload + auto-commit interaction, both in Kenneth's control, was the whole risk. This is the compounding footgun: an egress tool pointed at a repo that a Stop hook commits every turn turns one transient LLM call into a permanent, pushable artifact.

- **What Kenneth actually did (correct, matches this brief's checklist).** Ran graphifyy **zero-egress pure-AST** with a `.graphifyignore` excluding docs/crown-jewels; `graphify-out/` gitignored and isolated from `wiki/`; skipped `graphify install` to avoid the global `~/.claude/CLAUDE.md` mutation that would have ridden on top of his RTK instructions [1]. That is Tier-1-forced-to-Tier-0 done right. Open follow-ups from memory — hash-pin the download vs. the on-disk copy and run `pip-audit` on the dependency closure — are the two remaining items and belong to the supply-chain checklist, not the egress one.

- **The rule this generalizes into for JARVIS.** Any future "code understanding" / knowledge-graph / AI-refactor tool pointed at the JARVIS repo is a **data-egress event, not a read**, until proven otherwise — because the repo *is* the crown jewels (security ledger, deals, memory, agent configs, decisions). CLAUDE.md §6 already routes new MCP/plugins through Ultron; this brief says the *same gate applies to any local dev tool that touches the repo corpus*, and the reason is egress-by-default, not just supply-chain. The auto-commit Stop hook makes JARVIS uniquely exposed here — output isolation (gitignore / out-of-repo path) is mandatory, not optional, for this repo specifically.

- **Alt. Ego / Auctus surfaces.** Same rule, different crown jewels. Point one of these tools at the Alt. Ego repo and you can ship Supabase keys, the identity-engine logic, and RLS structure to a third party; at an Auctus deliverable repo and you can ship client PII / lead data. The `.cursorignore` / `.graphifyignore` discipline and Privacy-Mode-with-ZDR check should be standing config in both repos before Cursor indexing or any Tier-1 tool ever runs. For client work this isn't just hygiene — shipping a client's PII to a third-party LLM without a DPA is a contractual and possibly regulatory exposure (the client's data, your egress).

**The pre-flight checklist (reusable — run before pointing any code-analysis tool at a sensitive repo):**

1. **Classify the tool's tier.** Does it call a remote model/embedding endpoint as part of analysis? Read the docs for "embeddings," "semantic," "AI-powered," a backend/API-key env var. If yes → Tier 1/2, treat as egress. If it's tree-sitter/ctags/LSP/SCIP only → Tier 0, proceed.
2. **Force the offline path.** AST-only/incremental flag, or point extraction at local Ollama. Verify empirically (`--help`, watch the network) — don't trust the flag name.
3. **Scope the corpus.** Drop an ignore-file excluding: the security inventory, any PII/customer/deal data, `.env*`, `decisions/`, `memory.md`, secrets-adjacent notes. Confirm the tool honors it (last-match-wins gitignore semantics).
4. **Isolate the output.** Write results outside the git tree (absolute path) or gitignore the output dir. On JARVIS specifically, confirm the auto-commit Stop hook won't force-add ignored paths.
5. **Check the provider terms if egress is unavoidable.** No-train + ZDR (Anthropic commercial ✓ [3], OpenAI ZDR on approval [4], Cursor Privacy Mode ✓ [7]). For client repos, require a DPA before any third-party egress.
6. **Skip global/config-mutating installs.** Don't let a per-repo tool edit `~/.claude/CLAUDE.md`, register global hooks, or install git hooks in an auto-committing repo.
7. **Supply-chain sweep (separate axis).** Hash-pin the version, `pip-audit`/`npm audit` the dependency closure, verify repo provenance — see [[2026-06-26-repo-provenance-vs-typosquat-identity]] and [[2026-06-27-npm-electron-install-time-supply-chain]].

## How this connects to the wiki

- Strengthens: [[2026-07-01-graphifyy-supply-chain]] — this is the Vision generalization Ultron flagged; the audit was one tool, this is the tool *class* and the reusable checklist.
- Strengthens: [[2026-06-01-secrets-hygiene-end-to-end]] — adds "dev tools that egress the repo" as a leak vector alongside committed secrets; the security ledger itself is now a named crown-jewel asset.
- Strengthens: [[2026-06-24-mcp-npx-supply-chain-integrity]] and [[2026-06-27-npm-electron-install-time-supply-chain]] — those cover *install-time* trust; this covers *run-time data egress* of an already-trusted-clean package. Different phase, same "third-party code touching the repo" threat surface.
- Strengthens: [[2026-06-22-ssrf-confused-deputy-llm-browser-agents]] — graphifyy's SSRF guard (`provider_base_url_ok` treating custom `base_url` as an exfil channel) is the defensive pattern that brief describes, shipped in a real package.
- Touches: [[jarvis]] — the auto-commit Stop hook is what upgrades a transient egress into a permanent one; the repo-as-crown-jewels framing is JARVIS-specific.
- New page worth writing: [[code-tool-data-egress-boundary]] (concept) — the Tier-0/1/2 taxonomy + the pre-flight checklist as a durable, tool-agnostic concept page Ultron can cite on any future dev-tool gate.

## Where we're uncertain

- **Cursor's file-path handling** — one primary page says embeddings + metadata "including file names" persist [8]; aggregator sources say paths are *obfuscated* [7]. The safe read: assume file/path metadata persists server-side even under Privacy Mode; only plaintext is reliably discarded post-request. Version-dated to July 2026; Cursor's data-use terms change.
- **graphifyy AST-only initial build** — Ultron inferred the first build *can* be forced AST-only from `watch.py`/docs but flagged it as not empirically verified [1]. Kenneth's zero-egress run suggests it worked in practice, but the flag behavior should be confirmed on any version bump past 0.9.4.
- **Provider terms are versioned and jurisdiction-dependent.** Anthropic commercial ≠ Claude.ai consumer terms (consumer *does* train unless opted out); OpenAI ZDR requires approval and isn't the default [3][4]. "No-train" is not "no-egress" and not "no-retention" — the 30-day OpenAI abuse-log window is real content-at-rest.
- **Aider tree-sitter locality** — the docs confirm the map is built locally and *sent* to the LLM [5]; I did not read the source to confirm zero telemetry beyond the LLM call itself. Treat any Tier-2 tool as full-egress by definition.

## If Kenneth wants to push further

- **Write the [[code-tool-data-egress-boundary]] concept page and wire it into the CLAUDE.md §6 gate** so "any dev tool that reads the repo corpus" is explicitly an Ultron-gated egress event, same class as a new MCP — closing the gap that let a clean-code tool nearly ship the vuln map.
- **A one-time `pip-audit` + hash-pin pass on the graphifyy install** (the two open follow-ups) — 10 minutes, closes the supply-chain axis this brief deliberately left to the sibling checklist.

## Sources

Accessed 2026-07-06. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Ultron audit — graphifyy v0.9.4 supply-chain review.** `JARVIS/wiki/raw/agents/ultron/2026-07-01-graphifyy-supply-chain.md` — source-level review of the exact tool Kenneth ran; the load-bearing case study. Tier: primary (first-party source review).
2. **CWE-201: Insertion of Sensitive Information Into Sent Data.** https://cwe.mitre.org/data/definitions/201.html — the weakness class this whole brief instantiates; parent CWE-200, sibling CWE-359. Tier: primary.
3. **Anthropic Commercial Terms of Service.** https://www.anthropic.com/legal/commercial-terms — "Anthropic may not train models on Customer Content from Services." Bounds provider-side misuse for the default (Anthropic) graphifyy backend. Tier: primary.
4. **OpenAI — How we use your data (API).** https://developers.openai.com/api/docs/guides/your-data — API data not used for training by default; 30-day abuse-monitoring retention; ZDR on approval. Tier: primary.
5. **Aider — Repository map docs.** https://aider.chat/docs/repomap.html — map built locally (graph-ranking, token budget) but "sent to the LLM along with each change request." The Tier-2 exemplar. Tier: primary.
6. **Sourcegraph — Precise code navigation (SCIP/LSIF).** https://sourcegraph.com/docs/code-search/code-navigation/precise_code_navigation — SCIP protocol-based, self-hostable, run in your own CI, no cloud LLM in the indexing pipeline. The Tier-0 exemplar. Tier: primary.
7. **Cursor — Security overview.** https://www.cursor.com/security — Privacy Mode: "we will not train on your data," ZDR with model providers. Tier: primary (vendor docs).
8. **Cursor — Data Use & Privacy.** https://cursor.com/data-use — "upload your codebase in small chunks… all plaintext code… ceases to exist after the life of the request"; embeddings + metadata (incl. file names) persist; Privacy Mode enforces ZDR with all providers. Tier: primary (vendor docs).

### Triangulation notes
- **"No-train does not mean no-egress/no-retention"**: triangulated across [3] (Anthropic no-train), [4] (OpenAI no-train-by-default but 30-day retention + ZDR-on-approval), [8] (Cursor discards plaintext post-request but retains embeddings + file-name metadata). All three converge on the same shape: the training prohibition is the strongest guarantee, retention/transit is the weaker one, and metadata often persists even when plaintext doesn't. The egress event happens regardless of the training clause.
- **"'Static analysis' spans zero-egress to full-egress"**: [6] (SCIP, pure local AST) vs [1]/[8] (graphifyy, Cursor — local structural pass + cloud enrichment) vs [5] (Aider — inherently cloud). Three points on one axis; the label is constant, the egress is not. This is the brief's top finding.

Save to: JARVIS/wiki/raw/agents/vision/2026-07-06-code-tool-data-egress-boundaries.md — ready to /ingest after save.
