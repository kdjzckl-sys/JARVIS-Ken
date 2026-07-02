---
agent: ultron
mode: audit
surface: other
date: 2026-07-01
scope: Static supply-chain review of graphifyy v0.9.4 (PyPI, installed site-packages) before pointing it at the JARVIS repo — no binary execution
p0_count: 0
p1_count: 1
p2_count: 2
p3_count: 3
vision_topics: 1
top_finding: LLM semantic-extraction phase ships JARVIS repo contents (incl. security-ledger.md — the full open-vuln map of Kenneth's stack) to a third-party LLM API on the first full build
---

# graphifyy v0.9.4: supply-chain audit — 2026-07-01

## Scope

Static source review only, no execution, of the installed package at
`C:\Users\lionelke\AppData\Roaming\Python\Python314\site-packages\graphify\`.
The `graphify` / `graphify-mcp` binaries are blocked by the harness classifier by
design; I did not run them. I read the four concern surfaces you named:
install/config-mutation path (`__main__.py` install(), `hooks.py`, `always_on/*.md`),
network/exfil surface (`llm.py`, `google_workspace.py`, `serve.py`), code-exec/injection
surface (grep of the whole package for exec/eval/subprocess/shell, `cargo_introspect.py`,
`extract.py` cpp path, `security.py`), and vault blast-radius (`export.py`, `detect.py`
corpus walk + ignore rules, `paths.py`).

Not verified: runtime behavior, the actual PyPI download vs. this on-disk copy (no
hash pin performed this pass — see Not checked), transitive dependency tree
(networkx, tree-sitter grammars, openai/anthropic SDKs), and the `.dist-info`
RECORD/signature.

## Threat model

Realistic adversaries at Kenneth's stage, not APTs:
1. **A malicious or compromised release** (typosquat-adjacent — the package name is
   deliberately double-y `graphifyy`; the import name is `graphify`; author Safi Shamsi,
   MIT). Attack = phone-home / config-tamper / corpus-side file exfil baked into the code.
2. **Kenneth's own crown jewels leaking outward** through a legitimate feature — the
   LLM extraction pass and the export/auto-commit interaction. This is the higher-probability
   risk and it needs no attacker: JARVIS auto-commits every turn (Stop hook), and
   `security-ledger.md` is a complete inventory of every open vuln in his stack.
3. **A hostile file already in the corpus** (e.g. a crafted source file that tries to
   inline `~/.ssh/id_rsa` via a preprocessor include) getting shipped to an LLM.

## Findings

**Bottom line on the code itself: this is a diligently, security-aware package.**
No `exec`, `eval`, `os.system`, `shell=True`, `pickle.load`, or `__import__`-of-user-input
anywhere in the tree. Every `subprocess` call uses list-args (no shell) and is defensively
coded. `security.py` is genuinely strong. The findings below are almost entirely about
*how it interacts with the JARVIS repo specifically*, not about malice in the package.

### P1 — fix this week (before the run)

#### [P1-1] LLM semantic-extraction ships JARVIS repo contents — including the security ledger — to a third-party LLM API
- **Where:** `llm.py` (backends table L60-165; `_get_backend_api_key` L859; `_call_claude` L1036; OpenAI-compatible client L901-926). The first full `/graphify .` build runs tree-sitter AST parse **plus an LLM semantic-extraction pass** over the corpus.
- **What:** To build the semantic graph, graphify sends source/doc content to whichever backend is configured (Anthropic default `https://api.anthropic.com`, or OpenAI/Gemini/DeepSeek/Moonshot/Azure/Bedrock/Ollama, keyed off standard env vars — `ANTHROPIC_API_KEY`, etc., or the local `claude` CLI subscription). Nothing malicious: these are the real vendor endpoints, no hardcoded key, no telemetry (no posthog/sentry/analytics strings), and `provider_base_url_ok` (L184) explicitly treats a custom `base_url` as an exfiltration channel and structurally validates it. **The exposure is the payload, not the destination.** The JARVIS repo contains `areas/learning/security-ledger.md` — a line-by-line map of every open P0/P1/P2 across PropSignal, Alt. Ego, and JARVIS itself — plus deal data (`lambo/deals.json`), agent configs, and secret-adjacent references. A full build ships that corpus out for extraction.
- **Why it matters:** Even with Anthropic as an already-accepted trust boundary for Claude Code, the security ledger is the single document you least want traversing an extraction pipeline and then **landing back on disk in `graphify-out/`**, where JARVIS's per-turn auto-commit Stop hook will commit it — and if the repo is ever pushed, the extracted-and-summarized vuln map goes with it. If Kenneth points a *non-Anthropic* key at it (OpenAI/DeepSeek/Moonshot), it's a brand-new third party seeing the crown jewels.
- **Fix (pick one):**
  - **AST-only, no LLM:** the incremental path (`graphify update .`, and the git-hook rebuild) is documented AST-only, no API cost. Confirm the initial build can run without the semantic pass, or accept a structurally-shallower graph. `_rebuild_code` in `watch.py` is the AST path.
  - **Self-host the model:** set `OLLAMA_BASE_URL` (local `http://localhost:11434`) so extraction never leaves the box. `GRAPHIFY_ALLOW_LOCAL_PROVIDERS` gating exists for exactly this.
  - **Exclude the crown jewels:** drop a `.graphifyignore` at repo root excluding `areas/learning/security-ledger.md`, `areas/**/deals.json`, `decisions/`, `memory.md`, and any `.env*` before the run. graphify honors `.graphifyignore` with full gitignore last-match-wins semantics (`detect.py` L768-797).
- **Effort:** S

### P2 — fix this month / decide before install

#### [P2-1] Global `graphify install` mutates Kenneth's global `~/.claude/CLAUDE.md` (the RTK file) with an always-on block that affects every project
- **Where:** `__main__.py` install() L770-784. For the `claude` platform (non-`--project`), it appends `_skill_registration(...)` to `Path.home()/.claude/CLAUDE.md` and writes `~/.claude/skills/graphify/SKILL.md`.
- **What:** The injected content is benign — a navigation instruction ("prefer `graphify query` over grep when `graphify-out/graph.json` exists"; see `always_on/claude-md.md`). It is idempotent-ish (skips if the literal string `graphify` already appears, L776) and reversible (`graphify uninstall` strips it, L408-420). **But** it edits the *global* config that governs every Claude Code session in every repo, and it silently rides on top of Kenneth's RTK token-killer instructions. It does **not** touch `.mcp.json`, does **not** register a Claude Code `settings.json` hook, and does **not** install git hooks (the Gemini `settings.json` BeforeTool hook, Codex/Kilo/OpenCode plugins, and git hooks are all *separate* platforms/commands, not triggered by a `claude` install).
- **Why it matters:** Low intrinsic risk, but it's global-config creep on the surface JARVIS's own operating rules live on, for a feature you only need in one repo. Every future project inherits an always-on instruction pointing at a graph that won't exist there (inert, but noise).
- **Fix:** Do **not** run the global install. Either skip `install` entirely (you can run build + export directly — see Verdict B) or, if you want the `/graphify` skill, run `graphify install --project` inside a throwaway repo, never against `~`.
- **Effort:** XS (just don't run it)

#### [P2-2] `graphify-out/` export lands inside the git-tracked tree → JARVIS's auto-commit Stop hook commits the extracted graph into history
- **Where:** `paths.py` (`GRAPHIFY_OUT` default `graphify-out`, L23); `export.py` `to_obsidian` (L913). Default output is `./graphify-out/` relative to cwd.
- **What:** JARVIS auto-commits the whole tree every turn (per memory: "Auto-commit Stop hook"). If `graphify-out/` is written inside the JARVIS repo, the extracted graph (which encodes structure + LLM summaries of the corpus, incl. anything sensitive that wasn't excluded) gets committed automatically, and accumulates in git history — the exact place secrets/maps become unrotatable.
- **Why it matters:** Compounds P1-1 (the ledger summary would be committed) and bloats the repo. Not an active leak unless pushed, but history is forever.
- **Fix:** Set `GRAPHIFY_OUT` to an absolute path **outside** the repo (e.g. a scratch dir), OR add `graphify-out/` to JARVIS's `.gitignore` before the run. Confirm the Stop hook won't force-add ignored paths.
- **Effort:** XS

### P3 — backlog / be aware

#### [P3-1] Git hooks (if `graphify hook install` is ever run) fire a detached rebuild on every commit — with per-turn auto-commit that's constant churn
- **Where:** `hooks.py` — installs `post-commit` + `post-checkout` that launch a detached `_rebuild_code`. The shell is carefully written (interpreter pinned + allowlisted to strip metacharacters, L474-481; `core.hooksPath` validated to stay in-repo, L360-364; Windows-path rejection). No injection issue found. It is a **separate opt-in command**, not part of `graphify install`.
- **Why it matters:** JARVIS commits every turn → every turn would spawn a background graphify rebuild. Operational drag, not a vuln.
- **Fix:** Do not run `graphify hook install` in the JARVIS repo. If already curious, `graphify hook status` / `graphify hook uninstall`.
- **Effort:** XS

#### [P3-2] Symlink auto-follow can pull content from outside the target tree
- **Where:** `detect.py` `_auto_follow_symlinks` (L993) enables `os.walk(followlinks=True)` automatically when the root itself contains symlinks; bounded by a rel-path escape check (L1217). Default `.env`/`.git`/`node_modules`/`venv` dir-excludes apply (L661-662).
- **Why it matters:** If the JARVIS tree (or an Obsidian vault you export near) contains a symlink pointing outside the repo, the walk may follow it and ingest external files. Containment logic exists but the auto-enable is a footgun.
- **Fix:** Pass `follow_symlinks=False` explicitly if the CLI exposes it, or confirm the JARVIS tree has no outbound symlinks before the run.
- **Effort:** XS

#### [P3-3] `.env` is excluded as a *directory* name, not guaranteed as a *file* — rely on `.gitignore`
- **Where:** `detect.py` L661-662 default ignore set is directory names (`.env`, `venv`, `.git`...). A `.env`/`.env.local` **file** is not code and won't be parsed as a source node, but confirm it isn't swept in as a doc.
- **Why it matters:** Low — graphify only extracts recognized types, and it honors `.gitignore` (L768-797), which in JARVIS covers `.env*`. Belt-and-suspenders.
- **Fix:** Verify JARVIS `.gitignore` covers `.env*` (it does, per prior audits) and add explicit `.env*` to a root `.graphifyignore` for the run.
- **Effort:** XS

## What's genuinely clean (no theater — say it plainly)

- **`security.py`** — DNS-rebind-safe SSRF guard (resolve-once, connect-to-validated-IP, re-validate every redirect, block private/reserved/CGN/cloud-metadata), path-traversal containment (`validate_graph_path`), memory-bomb size caps, control-char/HTML label sanitization. This is above the bar for a solo-dev PyPI package.
- **No dangerous primitives** anywhere: zero `exec`/`eval`/`os.system`/`shell=True`/`pickle.load`.
- **`serve.py` MCP server is stdio-only** — no host/port/bind/socket, no network listener, no auth surface to get wrong. The safest MCP transport.
- **Every `subprocess` is list-arg, no shell.** The Fortran preprocessor path (`extract.py` L7344) explicitly passes `-nostdinc -I /dev/null` to block `#include`-based corpus-side file exfiltration — the author threat-modeled exactly the attack in this brief's threat #3.
- **`google_workspace.py` is off by default** (`GRAPHIFY_GOOGLE_WORKSPACE` env gate) and needs a separately-installed, separately-authed `gws` CLI. It answers "why does a code-grapher touch Google Workspace": it converts `.gdoc/.gsheet/.gslides` *shortcut* files found in a tree to markdown sidecars. Dormant for a JARVIS run. No creds read by graphify itself.
- **Obsidian export is defensively built** (`export.py` `to_obsidian` L913): a `.graphify_obsidian_manifest.json` tracks graphify-owned files; `_owned_write` (L944) **refuses to overwrite any pre-existing file graphify doesn't own**, never clobbers a `.obsidian/graph.json` it didn't create (L1187-1200), errors out on a non-empty target dir (L1213), and `backup_if_protected` snapshots before overwrite. Pointing the export at/near an existing vault will **not** silently destroy notes.
- **The `always_on/*.md` injected blocks are benign** — navigation instructions only, no permission/behavior changes, no network calls, no tool grants.

## Not checked

- **PyPI-download vs on-disk integrity:** I reviewed the installed copy, not a hash-pinned download. Before trusting long-term, pin: `pip download graphifyy==0.9.4 --no-deps` and diff/hash against this tree, and check `.dist-info/RECORD`.
- **Transitive dependency tree** (networkx, tree-sitter-*, openai/anthropic SDKs) — not swept for CVEs this pass. Run a `pip-audit` on the resolved env before regular use.
- **Runtime confirmation** that the initial build can be forced AST-only (I inferred it from `watch.py`/docs; verify with `--help` on the build subcommand before relying on P1-1's AST-only mitigation).
- **prs.py** (`gh` CLI subprocess for PR features) — read enough to confirm list-arg/no-shell; the full PR-comment feature surface not audited (not in scope for a graph-build run).

## For Vision (knowledge-gap topics)

- Data-egress boundaries of "static code-analysis" / knowledge-graph dev tools: which local-first tools invoke a cloud LLM extraction pass by default, how to force AST/offline mode, and a pre-flight checklist for pointing any such tool at a repo that contains a security inventory or PII  [ultron other 2026-07-01 P1]

## Next pass

- After Kenneth decides go/no-go, a 10-minute follow-up to hash-pin the download vs. this tree and run `pip-audit` on the dependency closure.
- If he adopts it, re-audit once whether the initial build actually respects an AST-only flag (verify the P1-1 mitigation empirically).

---

## Verdicts

**Scenario A — full `graphify install` (global config injection): NO-GO as global; GO-WITH-CONDITIONS as `--project`.**
The install is benign and reversible, but a *global* install mutates `~/.claude/CLAUDE.md` (your RTK file) and layers an always-on instruction onto every project you touch, for a feature you need in one repo. You do not need `install` at all to get the graph + export. If you want the `/graphify` skill, run it `--project` inside a throwaway repo only — never against `~`.

**Scenario B — scoped run (skip `install`, build + Obsidian-export into an isolated subfolder): GO-WITH-CONDITIONS.**
Conditions, all cheap:
1. **Don't ship the crown jewels to a cloud LLM.** Either run AST-only / point it at local Ollama, or drop a root `.graphifyignore` excluding `areas/learning/security-ledger.md`, `areas/**/*.json` deal data, `decisions/`, `memory.md`, `.env*`.
2. **Keep the output out of git.** Set `GRAPHIFY_OUT` to an absolute path outside the repo, or gitignore `graphify-out/` — otherwise the per-turn auto-commit Stop hook commits the extracted graph into history.
3. **Export into an empty, isolated folder** (its own guard already enforces this, but choose the target deliberately — not the live Obsidian vault root).
4. **Do not run `graphify hook install`** in JARVIS.
5. Confirm no outbound symlinks in the tree; verify `.gitignore` covers `.env*` (it does).

The package earns the scoped GO on code quality. The one thing standing between "fine" and "leaked the vuln map" is the LLM extraction payload + the auto-commit interaction — both of which are in your control, not the tool's.
