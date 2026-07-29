---
agent: vision
query: CI/CD secrets and the risks of running untrusted code in your pipeline — GitHub Actions (OIDC, fork PRs, action pinning, token scoping, environments) and the local analogue in JARVIS's scheduled agents and hooks
date: 2026-07-28
mode: litreview
domain: devsecops
top_finding: A CI/CD pipeline is a machine that runs attacker-influenceable code with your credentials attached, and the only controls that actually hold are structural — short-lived federated identity instead of stored secrets, ephemeral isolated execution, immutable (SHA-pinned) third-party code, and explicitly-scoped tokens; every "be careful" control (secret masking, review, policy notes) fails under adversarial pressure, which is why GitHub itself says redaction "is not guaranteed" and Anthropic says bypassPermissions is for containers only — and Kenneth's ~32 Task Scheduler tasks plus bin/loops `claude -p` runners are a non-ephemeral self-hosted runner with full env inheritance and no isolation boundary.
applies_to: [jarvis, auctus, alt-ego]
connects_to: [jarvis, propsignal-ai, auctus-systems-and-ops, alt-ego, supabase-auth-model, 2026-06-01-secrets-hygiene-end-to-end, 2026-07-15-dependency-supply-chain-lockfile-scanners, 2026-06-24-mcp-npx-supply-chain-integrity, 2026-06-27-npm-electron-install-time-supply-chain, 2026-07-11-lethal-trifecta-account-scoped-mcp-isolation, 2026-06-30-channel-aware-authorization-multi-entrypoint, 2026-06-22-ssrf-confused-deputy-llm-browser-agents]
---

# CI/CD Secrets and Untrusted Code in the Pipeline

## Mode
**litreview** — this is Kenneth entering a sub-field he has real exposure to but no mapped model of. It spans build-integrity frameworks (SLSA, NIST SP 800-204D), a risk taxonomy (OWASP CI/CD Top 10), a platform's concrete controls (GitHub Actions), two real CVEs, and Anthropic's own permission/hook semantics. 15 sources; the goal is the map, not one lookup. Where practitioners genuinely disagree I say so.

## Answer

A CI/CD pipeline is a **credential-holding machine that executes code an outsider can influence**. That's the whole threat model, and every risk below is a corollary. The two structural fixes that actually hold are (a) **replace stored long-lived secrets with short-lived federated identity** — GitHub OIDC mints a token "valid only for a single job" [2], eliminating the duplicate-the-credential-into-a-secret-store step; and (b) **make execution ephemeral and isolated** — SLSA Build L3 is defined precisely as a platform that can "prevent runs from influencing one another, even within the same project" and "prevent secret material... from being accessible to the user-defined build steps" [10].

Everything else is damage control on the gap between those two. Secret masking is explicitly **not** a security control — GitHub states "automatic redaction is not guaranteed" and that "structured data can cause secret redaction within logs to fail, because redaction largely relies on finding an exact match" [1]; base64 or a split `echo` defeats it trivially. Fork PRs are safe by default only because GitHub withholds secrets — "With the exception of `GITHUB_TOKEN`, secrets are not passed to the runner when a workflow is triggered from a forked repository," and that token "has read-only permissions in pull requests from forked repositories" [3]. `pull_request_target` re-exposes both, which is why GitHub's own warning names "cache poisoning and granting unintended access to write privileges or secrets" [3]. And SHA-pinning third-party actions is not paranoia: CVE-2025-30066 was a real, CISA-KEV-listed attack in which tj-actions/changed-files **tags v1 through v45.0.7 were repointed to a malicious commit** that dumped secrets into workflow logs, CVSS 8.6 [7].

**The load-bearing transfer for Kenneth**: all of this describes his JARVIS box more accurately than it describes his GitHub repos. GitHub's sentence on self-hosted runners — they "do not have guarantees around running in ephemeral clean virtual machines, and can be persistently compromised by untrusted code in a workflow" [1] — is a literal description of ~32 Windows Task Scheduler tasks running `claude -p --permission-mode bypassPermissions` in his home directory, inheriting his whole environment, against agent- and web-influenced input files. "It runs on my own box" is the *absence* of an isolation boundary, not the presence of one. Anthropic says so directly: bypassPermissions should "only [be used] in isolated environments like containers or VMs where Claude Code can't cause damage" [12].

## How it works

### 1. The core asymmetry: secrets are ambient, code is variable

A pipeline's credentials are attached to the *runner*, not to the *code*. Change the code, keep the credentials. That single sentence generates OWASP's **CICD-SEC-4: Poisoned Pipeline Execution (PPE)** [9], which comes in three flavors worth naming because they're distinguishable defenses:

- **Direct PPE** — attacker modifies the pipeline definition itself (a workflow YAML, a `Makefile` target CI calls). Defense: branch protection + required review on `.github/workflows/**` specifically. GitHub's fork-approval doc tells reviewers to be "especially alert to any proposed changes in the `.github/workflows/` directory" [5].
- **Indirect PPE** — attacker modifies something the pipeline *reads and executes* without it being the pipeline config: a test file, a `package.json` `postinstall`, a lint plugin. GitHub Security Lab: "npm packages may have custom preinstall and postinstall scripts" [6].
- **Public PPE** — the above, reachable by anyone via a fork PR.

The mental hook: **anything the pipeline reads is code if the pipeline can be made to run it.** In Kenneth's world the analogue is `state.md` — a markdown file is not "data" to an LLM agent with tools; it is executable instruction unless framed otherwise.

### 2. Fork PRs: why the default is safe and what breaks it

`pull_request` from a fork is the safe default *by withholding*, not by sandboxing: no secrets, read-only `GITHUB_TOKEN` [3]. Plus, fork PR runs from unknown contributors can require manual maintainer approval, configurable at repo/org/enterprise level [5].

`pull_request_target` inverts all three properties at once. GitHub Security Lab: it "runs in the context of the target repository of the PR, rather than in the merge commit," giving "write permission to the target repository" and "access to target repository secrets" [6]. The trigger exists so you can label/comment on fork PRs. The catastrophic pattern is `pull_request_target` **plus an explicit checkout of the PR head** — which drags untrusted code into a privileged context. GitHub's hardening doc is unambiguous: "Workflows that use these triggers must not explicitly check out untrusted code, including from pull request forks" [1].

Two escalation details most people miss:
- Even without running the code, `actions/checkout` **persists credentials to disk by default**: "if checkout doesn't disable `persist-credentials`, any running code can simply read the stored repository token from the disk" [6]. Set `persist-credentials: false`.
- Privileged triggers "share the same cache of the main branch with other privileged workflow triggers" [1] — so a poisoned cache entry from one privileged run is restored into the next. That's **CICD-SEC-9 (Improper Artifact Integrity Validation)** [9] materializing inside a single repo.

**The correct pattern** (GitHub Security Lab's recommendation, and the consensus position): a two-workflow split — an unprivileged `pull_request` workflow that builds untrusted code and writes results to an artifact, then a privileged `workflow_run` workflow that downloads the artifact and does the writing [6]. Even then, "workflows triggered on `workflow_run` should treat artifacts uploaded from other workflows with caution" [1] — the artifact is attacker-controlled *data*, so parse it defensively; never `eval` it, never use it as a shell argument unquoted.

### 3. Long-lived secrets vs OIDC federation

The old model: create a credential at the cloud provider, copy it into GitHub Secrets. GitHub names the flaw: "Using hardcoded secrets requires you to create credentials in the cloud provider and then duplicate them in GitHub as a secret" [2]. Duplication means two revocation surfaces, no expiry, and no binding to *which* workflow used it.

OIDC replaces it with a token exchange: "Every time your job runs, GitHub's OIDC provider auto-generates an OIDC token," the job presents it to the cloud provider, and "once the cloud provider successfully validates the claims presented in the token, it then provides a short-lived cloud access token" [2]. Three properties fall out — no cloud secret stored in GitHub, provider-side fine-grained authorization, and automatic rotation because each token is "valid only for a single job and automatically expires when complete" [2].

**The part that decides whether OIDC is actually secure: the `sub` claim in the trust policy.** The token's subject encodes repo *and* context, e.g. `repo:octo-org/octo-repo:environment:prod` [2]. If the cloud-side trust policy matches on `repo:org/repo:*`, then **any branch, any PR, any environment in that repo** can assume the role — you've traded a long-lived secret for a long-lived role assumable by anyone who can push a branch. The scoped form (`:environment:prod` or `:ref:refs/heads/main`) is the whole value. GitHub's docs do not explicitly warn about wildcard subjects [2], which is a documentation gap worth knowing about — this is where practitioners consistently get burned.

**Where OIDC does not apply**: providers that don't support workload identity federation. Supabase, RentCast, PropertyRadar, BatchData — all API-key providers. For those, the long-lived secret is unavoidable and the compensating controls are environment scoping, rotation cadence, and narrowest-possible key scope. Be honest about this rather than pretending OIDC is universal.

### 4. Token scoping: `GITHUB_TOKEN` and the permissions block

`GITHUB_TOKEN` is an automatically-minted, job-scoped credential — good design, frequently over-privileged. GitHub's hardening guidance: "It's good security practice to set the default permission for the `GITHUB_TOKEN` to read access only for repository contents" [1]. The phrasing matters: it's advice to *change a setting*, which means **you cannot assume the default is restrictive**. The default is a repo/org-level toggle, and legacy repos skew permissive.

The reliable move is to stop depending on the setting: declare `permissions:` explicitly in every workflow. `permissions: contents: read` at the top level is the baseline; add narrower grants per-job where a job genuinely needs to write (e.g. `id-token: write` is *required* to request an OIDC token, `contents: write` for a release job). Declaring the block in-file makes the grant reviewable in the diff instead of buried in repo settings — which is the same principle as [[2026-06-30-channel-aware-authorization-multi-entrypoint]]: authorization stated at the entrypoint, not inherited from ambient config.

This maps to **CICD-SEC-5 (Insufficient Pipeline-Based Access Controls)** [9] — the pipeline's identity is more powerful than the job's task.

### 5. Third-party actions: pinning, and the tj-actions class

`uses: someone/action@v4` resolves a **mutable git tag**. The owner (or anyone who compromises the owner) can repoint that tag at any commit, at any time, silently, and every consumer picks it up on the next run. GitHub: pinning to a full commit SHA is "currently the only way to use an action as an immutable release," and "pinning to a particular SHA helps mitigate the risk of a bad actor adding a backdoor to the action's repository, as they would need to generate a SHA-1 collision" [1].

**This is not hypothetical.** Two NVD-confirmed March-2025 events:

- **CVE-2025-30066** (CVSS 8.6 HIGH, `AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N`, CWE-506 Embedded Malicious Code): "tj-actions changed-files before 46 allows remote attackers to discover secrets by reading actions logs." The mechanism was tag rewriting — "malicious code injected into tags v1 through v45.0.7 that pointed to a compromised commit." CISA added it to the Known Exploited Vulnerabilities catalog on 2025-03-18 with a 2025-04-08 remediation deadline [7].
- **CVE-2025-30154** (CVSS 8.6 HIGH, CWE-506): "reviewdog/action-setup@v1 was compromised March 11, 2025, between 18:42 and 20:31 UTC, with malicious code added that dumps exposed secrets to Github Actions Workflow Logs," cascading to five dependent reviewdog actions [8].

Note the *exploit path* in both: the payload didn't need network egress. It just **printed secrets to the build log** — because on a public repo, logs are public, and masking is bypassable by encoding. That is the cheapest exfiltration channel in CI and it is why §6 matters so much.

Two honest caveats. (i) SHA-pinning would have fully prevented the tj-actions tag-rewrite; it is the correct control. (ii) SHA-pinning is *not* complete: a compromised maintainer can publish a malicious new commit, and you pick it up the moment you bump the pin — same limitation as lockfile pinning in [[2026-07-15-dependency-supply-chain-lockfile-scanners]] and [[2026-06-24-mcp-npx-supply-chain-integrity]]. Pinning converts a silent compromise into a reviewable diff. That's the real win, and it's enough. Also: the popular claim that the reviewdog compromise leaked the PAT that enabled the tj-actions compromise is *(unverified — NVD asserts no causal link between the two [7][8]; it's widely reported in trade coverage I did not read as primary this session)*.

### 6. Secret masking is a UX feature, not a control

GitHub masks registered secret values in logs. It also tells you why you can't rely on it: "Because there are multiple ways a secret value can be transformed, automatic redaction is not guaranteed," and "Structured data can cause secret redaction within logs to fail, because redaction largely relies on finding an exact match for the specific secret value" [1]. Registering transformed variants is on you: "Registering secrets applies to any sort of transformation/encoding as well" [1].

Concretely, masking is defeated by anything that breaks exact string match: base64/hex encoding, printing character-by-character or in chunks, embedding the value inside JSON that gets re-serialized, reversing it, or gzipping it. **Design rule: assume anything that reaches a log reaches an attacker.** The defense is that the secret never enters a process that logs — not that the log gets scrubbed.

### 7. Environments: the human gate on secrets

GitHub environments are the mechanism for "this credential requires a human." Protection rules include required reviewers (up to 6, one approval suffices, with optional "prevent self-review"), a wait timer, and deployment branch policies limiting which refs may deploy [4]. The load-bearing sentence: "workflow jobs that use this environment can only access these secrets after any configured rules (for example, required reviewers) pass" [4]. So environment secrets are *gated*, whereas repo secrets are *ambient to every workflow on every branch*.

Two gotchas: **administrators can bypass protection rules by default** and you must deliberately turn that off [4]; and required reviewers are incompatible with fully-unattended scheduled jobs — for those, the usable control is the **deployment branch policy** (only `main` may reach this environment), not the human reviewer.

### 8. Self-hosted runners and the "my own box" fallacy

GitHub's statement is the cleanest articulation of the principle in any of these docs: self-hosted runners "do not have guarantees around running in ephemeral clean virtual machines, and can be persistently compromised by untrusted code in a workflow," and therefore "should almost never be used for public repositories on GitHub, because any user can open pull requests against the repository and compromise the environment" [1].

Unpack why: GitHub-hosted runners are destroyed after each job. That destruction *is* the security control — it bounds the blast radius of any single compromised run to that run. A persistent runner has no such bound: a compromise writes to `~/.gitconfig`, installs a shell profile hook, poisons a build cache, drops a scheduled task. **Ephemerality is the isolation.** Remove it and every subsequent job inherits the previous job's compromise. SLSA formalizes this as the L2→L3 boundary: L3 requires the platform "prevent runs from influencing one another, even within the same project" [10].

### 9. The frameworks, briefly, and where they actually bite

- **SLSA v1.0 Build levels** [10]. L1: provenance exists describing "the build platform, build process, and top-level inputs" (may be unsigned/incomplete). L2: "Build platform runs on dedicated infrastructure, not an individual's workstation, and the provenance is tied to that infrastructure through a digital signature" — prevents post-build tampering. L3: run isolation + signing keys inaccessible to build steps — "prevents tampering during the build—by insider threats, compromised credentials, or other tenants." **Note L2's exact wording: "not an individual's workstation."** Everything Kenneth runs locally is definitionally sub-L2. GitHub-hosted Actions gets him to L2 territory largely for free; that is the strongest argument for moving real build steps off the box.
- **OWASP CI/CD Top 10** [9] — the usable checklist: SEC-1 Insufficient Flow Control, SEC-2 Inadequate IAM, SEC-3 Dependency Chain Abuse, SEC-4 Poisoned Pipeline Execution, SEC-5 Insufficient PBAC, SEC-6 Insufficient Credential Hygiene, SEC-7 Insecure System Configuration, SEC-8 Ungoverned Usage of 3rd Party Services, SEC-9 Improper Artifact Integrity Validation, SEC-10 Insufficient Logging and Visibility.
- **NIST SP 800-204D**, *Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines*, February 2024 [11] — the government-blessed framing that ties SLSA, SBOM, provenance/attestation, and repository security into pipeline stages. Useful as the citable standard when an Auctus client asks "whose framework is this."

### 10. The local analogue: env inheritance and the agentic pipeline

Everything above assumes the untrusted code runs *in the pipeline*. For Kenneth the untrusted code runs *as a prompt*. The mapping is exact:

| CI/CD concept | Agentic analogue |
|---|---|
| Untrusted fork PR code | Web/agent-influenced input file (`state.md`, scraped content, an inbox item) |
| Repo secrets on the runner | The user environment the child process inherits |
| `GITHUB_TOKEN` permissions | `--allowedTools` / `permissions.allow`-`deny` / permission mode |
| SHA-pinning an action | Pinning a skill/plugin/MCP version *and its payload* |
| Ephemeral runner | (missing entirely) |
| Environment required-reviewer | Interactive-only MCP gates; `PreToolUse` hook that blocks |
| Log-based exfiltration | Any tool with network or write access |

Two Anthropic-documented facts make this concrete:

- **Permission mode is the token-scoping knob, and prompts are not.** "Permission rules are enforced by Claude Code, not by the model. Instructions in your prompt or `CLAUDE.md` shape what Claude tries to do, but they don't change what Claude Code allows" [12]. `bypassPermissions` "skips permission prompts, including for writes to `.git`, `.config/git`, `.claude`, `.vscode`, ... Only use this mode in isolated environments like containers or VMs where Claude Code can't cause damage" [12]. The circuit breakers that survive are narrow: explicit `ask` rules, org-set connector tools, MCP tools flagged `requiresUserInteraction`, and root/home `rm -rf` [12]. There is a kill switch: `permissions.disableBypassPermissionsMode: "disable"` in any settings file — and it "works from any scope. A user can set it in their own settings to lock themselves out of bypass mode" [12].
- **Hooks are unsandboxed arbitrary code that runs without confirmation and inherits the environment.** Hooks "execute automatically at specific points in Claude Code's lifecycle"; handlers "inherit Claude Code's environment with access to `PATH`, environment variables, and the filesystem"; `SessionStart` "fires on `startup`, `resume`, `clear`, `compact`, and `fork`" with no user prompt; and `additionalContext` from a hook "passes a string from your hook into Claude's context window," wrapped in a system reminder — with only a best-effort note that injection-shaped text may trip Claude's defenses [13]. Project hooks in `.claude/settings.json` are committed to the repo and auto-run when the project is opened [13]. **A `.claude/settings.json` hook is the exact analogue of a workflow file: committed code that executes with ambient credentials.** It deserves the same review treatment GitHub prescribes for `.github/workflows/**` [5].

**Env inheritance, mechanically.** On Windows, a Task Scheduler task runs under Kenneth's account and gets his user-scoped environment; a PowerShell wrapper inherits it; `claude -p` spawned from that wrapper inherits it again; every hook and every `Bash` tool call inherits it a fourth time. There is no step in that chain that drops anything. The cheap correct fix is that `$env:X` assignments in PowerShell are **process-scoped** — modifying or removing them in the wrapper affects the wrapper and its children only, never the persisted user environment. So the wrapper is the enforcement point: strip before you spawn *(inference from documented `$env:` → `[Environment]::SetEnvironmentVariable(..., 'Process')` semantics — smoke-test once before relying on it)*.

## How this applies to Kenneth's stack

### A. `bin/loops/agent-loop.ps1` — bypassPermissions is the default (extends ledger #1)

`agent-loop.ps1:50` reads `$RawPerm = Pick 'permissionMode' 'bypassPermissions'`. That is the **default**, not an opt-in, for every loop config. The in-file comment is honest about why: headless `claude -p` can't answer a prompt, so bypass is required, "and the guard hook below is the deterministic safety net that makes that safe."

Credit where it's due — the design is right in shape. The loop writes a per-run `guard.settings.json` and passes `--settings $guardSettings`, applying a `PreToolUse` guard "WITHOUT editing the target repo's settings.json or affecting any interactive session." Per-run, scoped, non-persistent config is exactly the ephemerality principle applied where it can be. And `PreToolUse` is one of only two true gating points in the hook system [13].

But the shape is a **deny-list layered on an allow-everything base**, which is backwards from the CI lesson. `permissions: contents: read` works because it's an allow-list — you enumerate what's permitted and everything else is `none`. Two upgrades, in order of value:

1. **Add `permissions.deny` rules and `disableBypassPermissionsMode` to the guard settings for read-mostly loops**, and use `--allowedTools` where the loop genuinely only reads (the reel-nightly proposed fix in ledger #1 — `--allowedTools "Read"`, stdout only — is the right template and should generalize). A loop that drafts content does not need `Bash`.
2. **Scrub the environment in the wrapper before spawning.** Ledger #1's core is env inheritance of Stripe / Calendly / Supabase / Groq keys. Do it once, centrally, in the wrapper that Task Scheduler invokes: `Remove-Item Env:STRIPE_*, Env:SUPABASE_SERVICE_*, Env:GROQ_*, Env:CALENDLY_* -ErrorAction SilentlyContinue` before `claude -p`. That is the local implementation of "secrets are not passed to the runner when a workflow is triggered from a forked repository" [3] — withholding, not masking. It's ~5 lines and it closes the P0's most dangerous leg.

### B. `reflect.ps1` / `reflect-gt.ps1` — bypassPermissions with no guard at all (new finding)

`bin/loops/reflect.ps1:105` and `bin/loops/reflect-gt.ps1:102` both call:

```
claude -p $prompt --output-format text --permission-mode bypassPermissions --max-turns 4 --model $Model
```

**No `--settings`, therefore no guard hook.** `agent-loop.ps1` is the only loop that gets the deterministic safety net; the reflect loops run fully unprivileged-of-guardrails against reflection inputs derived from run logs — which are agent-influenced content. This isn't in the security ledger. `reflect` reads and summarizes; it should be `--allowedTools "Read"` or at minimum carry the same `--settings $guardSettings`. Treat as **P2, new** and fix in the same pass as A. Also note `reflect-all.ps1` fans these out — one config change covers all of them.

### C. `goal-runner.ps1` — the owner field is a path, not just a prompt (widens ledger #2)

Ledger #2 correctly identifies CR/LF frontmatter injection letting an arbitrary `owner:` reach `"Act as {owner} subagent"`. Reading `goal-runner.ps1` shows the blast radius is larger. Line 161 builds:

```
"Act as the {agent} subagent (see .claude/agents/{agent}.md). "
```

and line 163 references `bin/loops/lessons/$owner-content.md`, with `agent = $owner` set at line 151 from a raw `Get-Field $text 'owner'` (line 61). So the injected owner string is interpolated into **two file paths** as well as the prompt. An owner value containing `../` redirects which instruction file the spawned agent is told to read — i.e. an attacker-influenced goal title can point the scheduled runner at an arbitrary markdown file as its operating instructions. That is direct PPE (CICD-SEC-4) against the JARVIS pipeline: modify pipeline config, change what executes.

Fix is one line and it's the same fix for both classes: **validate `owner` against the actual fleet roster before use**, `if ($fleet -notcontains $owner) { skip }`, with a regex floor of `^[a-z0-9-]+$`. That both defeats the CR/LF injection (the injected value won't be in the roster) and kills path traversal. Do this before the frontmatter sanitizer, not after — allow-list at the consumption point beats sanitize at the write point, same lesson as §4.

### D. `goal-runner` run-now concurrency (ledger #3) — GitHub has the primitive, copy it

N clicks = N concurrent paid `claude -p` runners is **CI resource abuse**, and GitHub's answer is a documented one-liner: a `concurrency:` group with `cancel-in-progress`, which serializes runs sharing a key *(standard documented Actions feature; not re-verified against docs this session)*. The local equivalent is a lock file or named mutex keyed on the goal slug, checked in **all three** entry points — the Node run route, voice `run_goal()`, and `goal-runner.ps1`/`agent-loop.ps1` themselves. Per [[2026-06-30-channel-aware-authorization-multi-entrypoint]], the check must live at the resource (the runner), not at each channel, or the third entrypoint you add next month bypasses it.

Also add `concurrency:` to PropSignal's workflows while you're at it — `discovery-agent.yml` runs every 4h and `workflow_dispatch` can fire on top of a scheduled run.

### E. Hooks — the Stop auto-commit and SessionStart injection (ledger #4, #6)

`.claude/settings.json` registers `auto-commit.ps1` on `Stop`, firing "on the `Stop` event (end of every turn in this repo)" and staging the whole working tree. Two real properties, one good and one not:

- **Good, and worth keeping:** the script "commits locally only. Never pushes." Per [[2026-06-01-secrets-hygiene-end-to-end]], the compromise event is the *push*, not the commit — so this hook is currently one manual `git push` away from publishing anything that accumulated, but hasn't yet. That's a real containment property, and it's the reason the graphify-out finding (ledger #6) is P1 rather than P0.
- **The gap:** there is no scanning gate between "tool wrote a file" and "file is in git history." Ledger #6 (graphify tool output auto-committed) and the PropSignal committed-credential incident (ledger #5) are the same failure with different sources. The fix is to put a gate in the hook: have `auto-commit.ps1` run `gitleaks protect --staged` and bail (exit 0, leave uncommitted, print a warning) on a hit. `PreToolUse` can block, `Stop` cannot [13] — so a `Stop` hook is the wrong place to *prevent* a write, but the right place to prevent it becoming history. Also add `graphify-out/` to `.gitignore` outright.
- **SessionStart pinning (ledger #4):** `SessionStart` hooks "run again on resume" and inject text straight into context [13]. The runtime-served-payload problem — a SHA-pinned wrapper whose real instructions are fetched at runtime from a compiled binary — is genuinely unfixable by pinning, exactly like a remote MCP in [[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]]: there is no artifact to pin. The only honest controls are (i) don't let that skill load in scheduled/headless sessions, and (ii) `allowManagedHooksOnly` / `allowedHttpHookUrls` exist as documented restriction knobs [13] if you want a hard floor. Practical version: a separate `CLAUDE_CONFIG_DIR` (or a `--settings` file) for scheduled runs that simply doesn't include that plugin.

### F. PropSignal's GitHub Actions — the real CI, and it needs three one-line fixes

`Prop-Signal-AI/.github/workflows/` has three live workflows: `nightly-agents.yml` (daily 07:00 UTC), `discovery-agent.yml` (every 4h), `connector-schema-drift.yml` (weekly). Read against this brief:

**Good, and credit it:** all three are `schedule` + `workflow_dispatch` only. No `pull_request_target`, no fork-triggered runs, so the entire §2 fork-privilege-escalation class does not currently apply. `pip install 'httpx==0.27.2' 'pandas==2.2.3'` is version-pinned with an explicit "P2-2: pinned, not unbounded" comment — good instinct. `timeout-minutes` is set on every job.

**Three concrete gaps:**

1. **No `permissions:` block in any of the three.** `GITHUB_TOKEN` therefore inherits whatever the repo-level default is — which per §4 you cannot assume is restrictive. Fix: add `permissions:\n  contents: read` at the top of each file. Three lines total, zero risk, and it makes the grant reviewable. **Copy the pattern from `JARVIS/.github/workflows/jarvis-ui-lint.yml`, which already does this correctly** — that file is the in-house template: explicit `permissions: contents: read`, path-scoped triggers, `pull_request` (not `pull_request_target`), and a security test suite (the `renderMarkdownSafe` XSS/MXSS tests) wired as a blocking CI step. That's a well-built workflow; propagate it.

2. **`SUPABASE_KEY` is a service_role key stored as an ambient repo secret.** The workflow's own comment says it: "service_role key (bypasses RLS for cross-org operations)." Per [[2026-07-02-supabase-service-role-vs-rls-client-split]] and the Ultron PropSignal P0, that key is the crown jewel — it bypasses every RLS policy. As a repo secret it is available to **every workflow, on every branch, in that repo**, with no gate. Supabase has no OIDC/workload-identity path, so you can't eliminate the long-lived secret; the available controls are: (a) move it into a GitHub **environment** with a **deployment branch policy restricted to `main`** — that blocks the branch-push-plus-`workflow_dispatch` PPE path without requiring a human reviewer that would break scheduling [4]; (b) put it on a rotation cadence; (c) evaluate whether Supabase's newer scoped secret-key model can replace service_role for these specific agents. Do (a) first; it's a settings change, not a code change.

3. **Every action is pinned by mutable tag** — `actions/checkout@v4`, `actions/setup-python@v5`, and in the Auctus repo `codecov/codecov-action@v3`. The GitHub-owned `actions/*` are lower risk, but **`codecov/codecov-action@v3` is third-party and is the tj-actions shape exactly** [7]. Pin all of them to full commit SHAs with a `# v4.2.2` trailing comment, and let Dependabot bump the pins — that converts "silent tag repoint" into "a diff you review." This is the same control as lockfile pinning in [[2026-07-15-dependency-supply-chain-lockfile-scanners]]; the version-pinned-but-not-hash-pinned `pip install` lines have the identical residual gap and should move to a hash-locked requirements file with `--require-hashes` when convenient.

### G. Alt. Ego — the absence is the finding

`Alt.-Ego-/` has a `.git` and a `.claude`, but **no `.github/workflows/`**. Before beta there will be a deploy pipeline holding Supabase keys and whatever Vercel/host credentials. Build it right the first time rather than retrofitting:

- Every workflow opens with explicit `permissions:`; add `id-token: write` only on the job that actually federates.
- Deploys go through a GitHub **environment** with a deployment-branch policy pinned to `main`, and **turn off administrator bypass** [4].
- Anything supporting OIDC (Vercel, AWS, GCP) uses OIDC with a `sub` claim scoped to `repo:<org>/<repo>:environment:production` — never a wildcard [2].
- The Supabase service-role key never enters a workflow that also runs untrusted or third-party code. This is the same containment rule as the Vercel/Neon MCP gates — *don't co-locate the credential with the untrusted input* [[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]].
- If a "preview deploy comments on PR" workflow ever gets built, use the `pull_request` → artifact → `workflow_run` split [6], never `pull_request_target` + checkout.
- SHA-pin third-party actions from day one.

### H. Auctus — this is a sellable deliverable, not just hygiene

`LeadGenAI-Corcoran/.github/workflows/ci.yml` (a client-facing repo) has no `permissions:` block and uses `codecov/codecov-action@v3` tag-pinned. Fix both, then note the larger point: **CI/CD hardening is an Auctus service line.** The audit is mechanical, cites named public standards (OWASP CICD-SEC-1..10 [9], SLSA build levels [10], NIST SP 800-204D [11]), and produces a punch list a client can act on. Kenneth already has the checklist in this brief and a working reference implementation in `jarvis-ui-lint.yml`. Pair it with Ultron as the gate and it's a productizable engagement — "we found your build system can read your production database and any of your dependencies' maintainers can too" sells itself.

### I. The MCP interactive-only gates (ledger #7) — make the policy enforceable

Both the Vercel P1 (2026-07-08) and Neon P1 (2026-07-12) carry condition C: never authenticate or use in the nightly goal-runner or any scraper-fed session. That is correct policy and, as written, unenforced — it depends on nobody adding the server to the shared config. The CI analogue is the difference between "don't put prod secrets in the PR workflow" (a note) and an environment protection rule (a mechanism).

Make it mechanical: give scheduled runs their **own MCP/settings config** that structurally cannot reach those servers — a dedicated `--settings` (and `--mcp-config` if applicable) file for headless invocations, with `disableBypassPermissionsMode` where the loop doesn't need it and a `deny` rule on `mcp__vercel__*` / `mcp__neon__*` regardless. Per [12], permission rules are enforced by Claude Code and not by the model, so a deny rule holds where a prompt instruction does not. That converts a ledger note into a control.

### J. The uncomfortable structural conclusion

SLSA Build L2 requires the build run "on dedicated infrastructure, **not an individual's workstation**" [10]. Kenneth's ~32 Task Scheduler tasks, the `bin/loops` runners, and the nightly goal-runner are all on his workstation, non-ephemeral, sharing one environment, one git identity, one credential set, and one filesystem. Nothing in this brief makes that L2. The realistic ladder, cheapest first:

1. **Withhold** — scrub secrets from the spawned environment (§A2). Biggest risk reduction per line of code.
2. **Scope** — `--allowedTools` / deny rules / `disableBypassPermissionsMode` on every headless invocation (§A1, §B, §I).
3. **Validate** — allow-list the `owner` field and any other config string that reaches a prompt or a path (§C).
4. **Bound** — concurrency locks and spend caps (§D).
5. **Gate** — secret scanning between tool output and git history (§E).
6. **Isolate** — the only real fix, and the expensive one: run the loops in a container or a dedicated VM with a purpose-built credential set. Anthropic's guidance for `bypassPermissions` is literally "containers or VMs" [12]. Until then, treat every loop run as if it could persistently compromise the box, because per GitHub's own self-hosted-runner language [1], it can.

## How this connects to the wiki

- **Strengthens:** [[2026-06-01-secrets-hygiene-end-to-end]] — extends "once pushed it's compromised" upstream to "once it's in a pipeline env var it's readable by every child process and every log line"; the auto-commit hook is the missing link between tool output and pushed history.
- **Strengthens:** [[2026-07-15-dependency-supply-chain-lockfile-scanners]] and [[2026-06-27-npm-electron-install-time-supply-chain]] — action tag-pinning is the same mutable-reference problem as unlocked deps; CVE-2025-30066 is the CI instance, and install-time script execution is the mechanism GitHub Security Lab names in the pwn-request path [6].
- **Strengthens:** [[2026-06-24-mcp-npx-supply-chain-integrity]] — `uses: x/y@v4` and `npx pkg@latest` are the identical footgun; SHA pin and version pin are the same control.
- **Strengthens:** [[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]] — makes the trifecta rule concrete for scheduled pipelines: the runner is the private-data leg, the input file is the untrusted-content leg, the log is the exfiltration leg. The build log is the cheapest exfil channel and it beats masking (§6).
- **Strengthens:** [[2026-06-30-channel-aware-authorization-multi-entrypoint]] — the goal-runner concurrency and owner-validation fixes must live at the runner, not per-channel; three entrypoints, one check.
- **Strengthens:** [[2026-06-22-ssrf-confused-deputy-llm-browser-agents]] — the pipeline is a confused deputy: it holds the credential, the attacker supplies the instruction.
- **Contradicts (mildly):** nothing in the wiki directly, but it corrects the framing implicit in the loop design comments — the `agent-loop.ps1` note that a guard hook "makes [bypassPermissions] safe" overstates it. Per [12], bypass mode is documented as container/VM-only regardless of hooks; a `PreToolUse` deny-list narrows the blast radius but does not make an un-isolated bypass-mode runner safe.
- **New page worth writing:** [[ci-cd-pipeline-security]] — concept hub for OWASP CICD-SEC-1..10 + SLSA levels + NIST SP 800-204D, linked from [[jarvis]], [[propsignal-ai]], [[auctus-systems-and-ops]].
- **New page worth writing:** [[poisoned-pipeline-execution]] — direct / indirect / public PPE, with the goal-runner owner-injection as the worked in-house example.
- **New page worth writing:** [[workload-identity-federation-oidc]] — OIDC token exchange, the `sub` claim, and why a wildcard trust policy is a long-lived secret wearing a costume.
- **New page worth writing:** [[headless-agent-permission-boundary]] — the CI↔agent mapping table in §10; the durable artifact of this brief.

## Where we're uncertain

- **`GITHUB_TOKEN` default permissions.** I did not verify this session which default applies to Kenneth's specific repos, or the exact date GitHub changed the default for new repos. GitHub's guidance *tells you to set it to read-only* [1], which implies you can't assume it. **Action, not assumption:** check the repo setting, and declare `permissions:` in-file regardless. Related, and unverified this session: the documented rule that specifying *any* scope in a `permissions:` block sets all unspecified scopes to `none` — I believe this is correct and documented, but I did not read the line this session, so verify before relying on a partial block.
- **NIST SP 800-204D** — the PDF failed to decode; I read the CSRC landing page abstract and metadata only [11]. Title, date (February 2024), and scope are solid; I did not read its numbered recommendations, so nothing here quotes one.
- **NIST SP 800-218 (SSDF)** — not fetched. Deliberately not cited rather than cited from memory.
- **The reviewdog → tj-actions causal chain** is *unverified*; NVD asserts no relationship between CVE-2025-30154 and CVE-2025-30066 [7][8]. Don't repeat the chain as fact.
- **GitHub Actions `concurrency:`** — a real documented feature I did not re-read this session. The recommendation stands; check exact syntax before writing it.
- **Immutable action releases.** GitHub's hardening page says SHA-pinning is "currently the only way to use an action as an immutable release" [1] (accessed 2026-07-28). GitHub has been shipping immutable-release features; if that's now GA, the guidance may have shifted. SHA-pinning remains correct either way.
- **PowerShell `$env:` process-scoping** for the secret-scrub fix is stated as inference from documented semantics. Smoke-test once: set a var, scrub it in a wrapper, print it from the child and from a fresh shell.
- **Whether Supabase now offers scoped keys** that could replace `service_role` in PropSignal's workflows — worth checking against current Supabase docs; would materially reduce §F2.
- **Version caveats:** all Claude Code claims are against docs accessed 2026-07-28; several cited behaviors carry explicit min-version annotations (e.g. the `rm -rf` circuit breaker extended to command-substitution forms only from v2.1.208). Check `claude --version` before assuming a circuit breaker exists.

## If Kenneth wants to push further

1. **Do the audit as a pass, then productize it.** Run the ten OWASP CICD-SEC checks against all four repos with workflows (JARVIS, both PropSignal copies, LeadGenAI-Corcoran), write the punch list, fix the four one-liners (`permissions: contents: read` ×4, SHA-pin `codecov/codecov-action`, environment-scope `SUPABASE_KEY`, add `concurrency:`). That's maybe 90 minutes and it retires three real findings. Then package the same checklist as an Auctus CI/CD security assessment — it cites named public standards, which is exactly what makes a security deliverable sellable.
2. **Build the headless permission profile and make the MCP gates mechanical.** One `--settings` file used by every scheduled `claude -p` invocation: env scrub in the wrapper, `--allowedTools` where the loop is read-only, deny rules on the interactive-only MCP servers, `disableBypassPermissionsMode` where feasible, and the guard hook applied to `reflect*.ps1` too. That single artifact closes or downgrades ledger findings #1, #7, and the new #B, and it's the concrete prerequisite for eventually moving the loops into a container.

## Sources

Accessed 2026-07-28. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **GitHub Docs — Secure use reference (Actions security hardening).** https://docs.github.com/en/actions/reference/security/secure-use — masking limits, `pull_request_target` warning, SHA-pinning as the only immutable release, `GITHUB_TOKEN` least privilege, cache/artifact caution, self-hosted runner non-ephemerality. Tier: **primary**.
2. **GitHub Docs — About security hardening with OpenID Connect.** https://docs.github.com/en/actions/concepts/security/openid-connect — no-cloud-secrets rationale, token exchange flow, single-job token lifetime, `sub` claim scoping to environment/branch. Tier: **primary**.
3. **GitHub Docs — Events that trigger workflows (`pull_request`, `pull_request_target`).** https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows — "secrets are not passed to the runner when a workflow is triggered from a forked repository"; read-only fork `GITHUB_TOKEN`; the `pull_request_target` cache-poisoning/secrets warning. Tier: **primary**.
4. **GitHub Docs — Manage environments (deployment protection rules).** https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments — required reviewers, wait timer, deployment branch policies, "can only access these secrets after any configured rules... pass," default admin bypass. Tier: **primary**.
5. **GitHub Docs — Approving workflow runs from public forks.** https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks — fork-run manual approval, repo/org/enterprise policy levels, the "be especially alert to changes in `.github/workflows/`" instruction. Tier: **primary**.
6. **GitHub Security Lab — Keeping your GitHub Actions and workflows secure Part 1: Preventing pwn requests.** https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/ — `pull_request_target` execution context, `persist-credentials` token-on-disk, npm pre/postinstall vector, the `pull_request` → artifact → `workflow_run` mitigation pattern. Tier: **primary** (vendor security team research).
7. **NVD — CVE-2025-30066 (tj-actions/changed-files).** https://nvd.nist.gov/vuln/detail/CVE-2025-30066 — CVSS 8.6 HIGH, CWE-506, tags v1–v45.0.7 repointed to a malicious commit dumping secrets to Actions logs, fixed in v46, CISA KEV 2025-03-18. Tier: **primary**.
8. **NVD — CVE-2025-30154 (reviewdog/action-setup).** https://nvd.nist.gov/vuln/detail/CVE-2025-30154 — CVSS 8.6 HIGH, CWE-506, compromise window 2025-03-11 18:42–20:31 UTC, secrets dumped to workflow logs, five dependent actions affected. Tier: **primary**.
9. **OWASP Top 10 CI/CD Security Risks.** https://owasp.org/www-project-top-10-ci-cd-security-risks/ — CICD-SEC-1 through CICD-SEC-10, the risk taxonomy used throughout this brief. Tier: **primary**.
10. **SLSA v1.0 — Security levels (Build L0–L3).** https://slsa.dev/spec/v1.0/levels — provenance requirements per level; L2's "not an individual's workstation"; L3's run isolation and signing-key inaccessibility. Tier: **primary**.
11. **NIST SP 800-204D — Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines (Feb 2024).** https://csrc.nist.gov/pubs/sp/800/204/d/final — scope, SBOM/provenance/attestation/SLSA integration framing. Abstract + metadata only; PDF failed to decode. Tier: **primary**.
12. **Claude Code Docs — Configure permissions.** https://code.claude.com/docs/en/permissions — permission-mode table, the `bypassPermissions` warning ("only... in isolated environments like containers or VMs"), surviving circuit breakers, `disableBypassPermissionsMode`, "Permission rules are enforced by Claude Code, not by the model." Tier: **primary**.
13. **Claude Code Docs — Hooks.** https://code.claude.com/docs/en/hooks — full event list, automatic execution without confirmation, environment inheritance, no sandboxing, project-hook trust table, `additionalContext` injection and its best-effort injection defense, `allowManagedHooksOnly`. Tier: **primary**.
14. **Claude Code Docs — Authentication.** https://code.claude.com/docs/en/iam → https://code.claude.com/docs/en/authentication — credential precedence, `CLAUDE_CODE_OAUTH_TOKEN` as the CI-pipeline credential (one-year lifetime — relevant as a long-lived-secret instance), credential file locations on Windows. Tier: **primary**.
15. **Kenneth's own repositories (read directly this session).** `JARVIS/.claude/settings.json`; `JARVIS/.claude/hooks/auto-commit.ps1`; `JARVIS/bin/loops/agent-loop.ps1` (L50, L56–63, L135–150); `JARVIS/bin/loops/reflect.ps1` L105; `JARVIS/bin/loops/reflect-gt.ps1` L102; `JARVIS/bin/loops/goal-runner.ps1` (L61, L151, L161–163); `JARVIS/.github/workflows/jarvis-ui-lint.yml`; `Prop-Signal-AI/.github/workflows/{nightly-agents,discovery-agent,connector-schema-drift}.yml`; `LeadGenAI-Corcoran/.github/workflows/ci.yml`; `Alt.-Ego-/` (no `.github/`). Tier: **primary** (source).

### Triangulation notes

- **"Secret masking is not a security control"**: triangulated across [1] (GitHub states redaction "is not guaranteed" and fails on structured data), [7] and [8] (both real compromises exfiltrated *by printing secrets into workflow logs*, i.e. they defeated masking in practice). Docs and incidents converge exactly — this is the strongest-supported claim in the brief.
- **"Ephemerality is the isolation boundary"**: converges across [1] (self-hosted runners "can be persistently compromised"), [10] (SLSA L3 = "prevent runs from influencing one another"; L2 = not a workstation), [12] (bypass mode is for "containers or VMs"). Three independent bodies — GitHub, OpenSSF/SLSA, Anthropic — reach the same architectural conclusion from different directions. No disagreement found.
- **"Pin third-party code to an immutable reference"**: [1] (SHA is "the only way to use an action as an immutable release"), [7] (tag rewriting was the actual exploited mechanism), [9] (CICD-SEC-3 Dependency Chain Abuse, CICD-SEC-8 Ungoverned 3rd Party Services). Converge. The residual limitation — pinning doesn't stop a malicious *new* release, only a silent swap — is my read, consistent with all three and with [[2026-07-15-dependency-supply-chain-lockfile-scanners]].
- **Where practitioners genuinely disagree**: whether `pull_request_target` should ever be used. GitHub documents it with a warning and offers hardening guidance [1][3]; GitHub Security Lab effectively argues for the `workflow_run` split instead [6]. The divergence is between "usable with discipline" and "the discipline never holds at scale." I side with [6] — the `workflow_run` split has no failure mode that depends on a reviewer noticing something, and Kenneth's repos have exactly one reviewer.
