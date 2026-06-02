---
agent: vision
query: Secrets hygiene end to end — .env handling, git history scrubbing, rotation, and detection (what GitHub secret scanning actually catches)
date: 2026-06-01
mode: concept
domain: devsecops
top_finding: Once a secret is pushed it is compromised — period; rewriting history does not undo exposure (clones, forks, GitHub cache, and any scanner that already pulled it all still hold it), so rotation is the only real fix and history-scrubbing is hygiene, not remediation.
applies_to: [jarvis, alt-ego, auctus, general]
connects_to: [jarvis, supabase, supabase-auth-model, propsignal-ai, 2026-05-20-ultron-jarvis-config-hygiene]
---

# Secrets Hygiene End to End — .env, History Scrubbing, Rotation, Detection

## Mode
**concept** — this is a craft topic Kenneth is learning that spans four sub-skills (env handling, history rewriting, rotation discipline, detection tooling), and the goal is retention + correct mental model, not a single lookup. It's also live: JARVIS just ate a GROQ-key exposure on 2026-05-31, so it needs to land on his actual stack.

## Answer
The single load-bearing idea: **a secret committed and pushed is compromised the instant it leaves your machine, and nothing you do to git history changes that.** Rewriting history (git-filter-repo) removes the secret from *your* repo's future and from casual browsing, but it cannot retract the copies already cloned, forked, cached by GitHub's diff views, or ingested by any scanner crawling public GitHub in real time. Therefore the order of operations is fixed: **rotate first, scrub second, and treat scrubbing as optional hygiene rather than the fix.** GitHub secret scanning *does* catch GROQ keys (push protection + validity check, confirmed in the supported-patterns table) but GROQ is **not** in the partner program, so unlike AWS/Anthropic/OpenAI there is no automatic provider-side revocation — detection on GROQ is a notification, not a kill-switch. That is exactly why the 2026-05-31 incident required a manual rotate. Local detection (gitleaks for regex+entropy, trufflehog for live API verification) plus push protection are the prevention layer that should have stopped it pre-push.

## How it works

**1. .env handling — the prevention baseline**
- A `.env` file is plaintext on disk; its only protection is that it never enters version control. The mechanism is `.gitignore` listing `.env`, `.env.local`, `*.secrets.toml`, etc. — but `.gitignore` only ignores **untracked** files. If a file was committed once, adding it to `.gitignore` later does nothing; it stays tracked [1, GitHub removing-sensitive-data].
- Commit a `.env.example` with keys-but-no-values so the contract is visible without the secrets.
- Next.js footgun: any env var prefixed `NEXT_PUBLIC_` is **inlined into the client bundle at build time** and shipped to every browser. A Supabase service key behind `NEXT_PUBLIC_*` is published to the world even if `.env` is gitignored. This is a different exposure path than git — and your detection tooling won't catch it because it never hits a commit (inference, grounded in Next.js's documented build-time inlining of `NEXT_PUBLIC_`).

**2. GitHub secret scanning — what it actually catches** [2, about-secret-scanning; 3, supported-patterns]
- It scans the **entire git history across all branches**, plus issues, PR comments, wikis, and gists — not just the latest commit.
- Free and automatic on **public** repos. On **private/internal** repos it requires GitHub Secret Protection (part of Advanced Security, paid, Team/Enterprise).
- Coverage is per-pattern, and the columns matter. Confirmed from the supported-patterns table:
  - **GROQ** — `groq_api_key`: detected, push-protected, validity-checked, but **partner-program = ✗**.
  - **Anthropic / OpenAI / AWS** — partner-program = ✓ for several, meaning detection fires a webhook to the *provider*, who can auto-revoke.
  - **Supabase** — `supabase_service_key` is detected but has *weaker* coverage than the personal/secret-key patterns (no push protection on the service key row), and **none** of the Supabase patterns are partner-program.
- **Partner program** [4, partner-program]: providers register their secret regex with GitHub; on a public-repo match GitHub sends a signed `POST` (ECDSA-NIST-P256V1-SHA256) to the provider's webhook, and the provider handles revocation/notification. On private repos the alert goes to repo admins instead, not the provider.
- **The asymmetry that bit JARVIS:** because GROQ is detected-but-not-partnered, a leaked GROQ key on a public repo generates *your* alert but triggers **no automatic upstream revocation**. You must rotate by hand. For an AWS or Anthropic key, the provider would likely have killed it for you.

**3. Push protection** [5, about-push-protection]
- Blocks the push *before* the secret reaches the repo — across CLI, web UI, file upload, REST API, and the GitHub MCP server (public repos). Enabled by default for pushes to public repos at no cost.
- **Bypassable:** anyone with write access can override with a stated reason; the bypass is logged and an alert is created. So it's a strong default, not a hard wall.
- It only blocks **supported patterns**. A custom or unusual secret format slips through unless you add a custom pattern.

**4. Scrubbing working tree vs rewriting history — the core distinction**
- **Scrubbing the working tree** (delete the key from the current file, commit) removes it from `HEAD` going forward. The secret is still in every prior commit — `git log -p` reveals it instantly. This is *not* removal.
- **Rewriting history** (git-filter-repo) actually excises the blob from all commits. Git itself now recommends filter-repo over `filter-branch` (which is "extremely to unusably slow" and has "gotchas that can silently corrupt your rewrite") and over BFG for general cases [6, git-filter-repo README]. Modern GitHub guidance points specifically at **git-filter-repo ≥ 2.47 with `--sensitive-data-removal`** [1].
- Rewriting changes **every commit hash from the rewrite point forward**. Consequences: force-push required, open PRs break, every collaborator must re-clone (a normal `pull` re-introduces the old objects → GitHub warns of "high risk of recontamination") [1].
- **What rewriting cannot do** [1]: it can't touch forks (you must ask each fork owner to delete/rewrite), GitHub may retain the secret in **cached diff/PR views** unless those internal refs are purged (which also destroys your ability to view those diffs), and any clone or scanner that already pulled the commit keeps it forever.

**5. Why rotation is mandatory and non-negotiable** [1]
- GitHub states it directly: if the sensitive data is a secret, "**as a first step you need to revoke and/or rotate that secret**," and once rotated "it can no longer be used for access, and that may be sufficient to solve your problem" — i.e. history rewriting "may not be warranted."
- The logic: exposure is a past event. The window between push and rotation is the breach window, and you cannot prove no one (or no automated GitHub-crawling bot — they exist and are fast) grabbed it. Rotation invalidates the leaked value, which is the only action that addresses the actual risk. Scrubbing addresses *appearance*.

**6. Detection tooling — the local/CI layer**
- **gitleaks** [7]: regex rules + Shannon-entropy thresholds; scans full history via `git log -p`; runs as a **pre-commit hook** (prevention) and in CI (GitHub Action / Docker). Fast, zero false-negative-by-network, but regex-only → false positives and no proof a hit is live.
- **trufflehog** [8]: 800+ detectors with the key differentiator of **live verification** — for a detected credential it makes a real API call (e.g. AWS `GetCallerIdentity`) and reports Verified / Unverified / Unknown. This tells you not just "a key-shaped string exists" but "this key is *active right now*" — which is the signal that should escalate a rotation from "probably fine" to "drop everything."
- Practical split: **gitleaks as the cheap pre-commit gate**, **trufflehog when you need to know if a found secret is actually live** (e.g. triaging the PropSignal `secrets.toml` question below).

## How this applies to Kenneth's stack

**JARVIS (the live incident).** GROQ key was committed, scrubbed, and rotated on 2026-05-31 ([[2026-05-20-ultron-jarvis-config-hygiene]] is the prior baseline; this is the first real exposure since). The rotation was the correct and *necessary* move precisely because GROQ is detect-only, not partner-revoked — GitHub would not have killed it for you. Two open items:
1. **PropSignal `secrets.toml` may still hold the OLD GROQ key** (per memory). If that old key was rotated at the GROQ console, the stale value is now dead and harmless — *confirm the rotation actually invalidated it, don't assume*. Run trufflehog against that file; a "Verified" result means the old key is somehow still live (rotation didn't take, or it's a different key) and is an active P0. An "Unverified/dead" result closes the loop.
2. The auto-commit Stop hook (per memory) commits the **whole tree every turn** — this is a secrets-hygiene hazard: it will happily commit a `.env` the moment one appears untracked-but-not-ignored. **Mitigation: a gitleaks pre-commit hook** so the auto-commit hook can't push a secret. This is the single highest-leverage fix for JARVIS and directly hardens the exact failure that just happened. (JARVIS's hooks/MCP/scheduled-task infra all run with real keys — runtime logs are now gitignored per memory, good.)

**Alt. Ego (Next.js + Supabase).** Two distinct exposure surfaces:
- *Git path:* Supabase `service_role` key in a committed `.env` → detected by GitHub scanning but the service-key row has **no push protection**, so push protection will *not* save you; you need the local gitleaks gate. And service_role bypasses RLS entirely ([[supabase-rls]]) — a leaked service key is total data compromise, not a scoped one.
- *Build-time path:* a service key mistakenly under `NEXT_PUBLIC_*` ships to the browser bundle. No git scanner catches this. The rule: **only the anon/publishable key is ever `NEXT_PUBLIC_`; the service key lives server-side only** (route handlers / server actions), consistent with the [[supabase-auth-model]] httpOnly-cookie posture.

**Auctus client deliverables (Python/Streamlit).** Streamlit's `secrets.toml` is the standard footgun — it's a real file on disk that developers commit. PropSignal is the proof. For client work the stakes are higher (you're holding *their* keys), so: gitleaks pre-commit in every deliverable repo, `.env`/`secrets.toml` gitignored from commit zero, and a documented rotation runbook handed to the client. A leaked client key is a reputational P0 for Auctus.

If purely foundational: this unlocks the DevSecOps rail of the wiki — CI/CD security and dependency/supply-chain scanning build on the same detection-and-rotation primitives.

## How this connects to the wiki
- **Strengthens:** [[jarvis]] — adds the secrets-incident postmortem + the gitleaks-pre-commit recommendation to the config-hygiene baseline ([[2026-05-20-ultron-jarvis-config-hygiene]]).
- **Strengthens:** [[supabase-rls]] / [[supabase-auth-model]] — concretizes *why* the service_role bypass makes service-key leakage catastrophic, and the anon-vs-service key boundary.
- **Strengthens:** [[propsignal-ai]] — the stale-GROQ-key-in-secrets.toml item is now a verifiable action (trufflehog), not a vague worry.
- **New page worth writing:** [[secrets-management]] (concept) — env handling, rotation-first doctrine, history-rewrite mechanics, detection tooling; the hub Ultron cites when auditing any repo.
- **New page worth writing:** [[github-secret-scanning]] (concept) — the partner-vs-detect-only distinction, push protection, coverage-per-pattern; the GROQ asymmetry is the load-bearing fact.

## Where we're uncertain
- The supported-patterns table is **versioned and changes**; GROQ's partner-program status was ✗ as of access 2026-06-01 — re-check before relying on it, since providers join the program over time.
- I did not independently verify Next.js's `NEXT_PUBLIC_` build-time inlining against current Next.js docs in this pass — marked (inference) from documented behavior; worth a one-line confirmation against the live Next.js env-vars doc.
- Whether the PropSignal old GROQ key is actually dead is **unverified** — depends on whether the 2026-05-31 rotation invalidated that specific key value. Trufflehog will settle it.
- GitHub's cached-diff retention behavior after history rewrite is documented but the exact persistence window isn't stated; treat cached exposure as "assume it persists."

## If Kenneth wants to push further
1. **Wire gitleaks as a pre-commit hook in JARVIS and one Auctus deliverable repo**, then have Ultron audit the config — closes the loop from "learned it" to "the failure can't recur."
2. **A short dossier on secrets managers** (Doppler / Infisical / 1Password / cloud KMS + envelope encryption) — the next maturity step past `.env` files, relevant once Auctus is holding multiple clients' keys.

## Sources

Accessed 2026-06-01. Tiers: **primary** (spec / RFC / source / official docs / advisory), **trade**, **scraped**.

1. **GitHub Docs — Removing sensitive data from a repository.** https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository — rotation-first doctrine, git-filter-repo ≥2.47 `--sensitive-data-removal`, forks/cache/recontamination warnings. Tier: **primary**.
2. **GitHub Docs — About secret scanning.** https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning — scans full history + issues/PRs/wikis/gists; free on public, paid (Secret Protection) on private. Tier: **primary**.
3. **GitHub Docs — Supported secret scanning patterns.** https://docs.github.com/en/code-security/secret-scanning/introduction/supported-secret-scanning-patterns — per-provider coverage table; confirmed GROQ detect+push-protect but partner=✗; Supabase service key no push protection. Tier: **primary**.
4. **GitHub Docs — Secret scanning partner program.** https://docs.github.com/en/code-security/secret-scanning/secret-scanning-partnership-program/secret-scanning-partner-program — signed webhook (ECDSA-NIST-P256V1-SHA256) to provider; public-repo default; private = admin alert not provider. Tier: **primary**.
5. **GitHub Docs — About push protection.** https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection — blocks pre-push across CLI/UI/API/MCP; default-on for public; bypassable-with-reason+logged. Tier: **primary**.
6. **git-filter-repo README (newren/git-filter-repo).** https://github.com/newren/git-filter-repo/blob/main/README.md — why filter-repo over filter-branch ("unusably slow," "silently corrupt") and over BFG. Tier: **primary**.
7. **gitleaks (gitleaks/gitleaks).** https://github.com/gitleaks/gitleaks — regex + Shannon-entropy detection; scans history via `git log -p`; pre-commit + CI modes. Tier: **primary**.
8. **trufflehog (trufflesecurity/trufflehog).** https://github.com/trufflesecurity/trufflehog — 800+ detectors; live API verification (Verified/Unverified/Unknown); the active-vs-shaped distinction. Tier: **primary**.

### Triangulation notes
- **"Rotation is mandatory, scrubbing is optional"**: triangulated across GitHub's own removing-sensitive-data doc [1] (states rotate-first, rewrite-may-not-be-warranted), the irretrievability of forks/cache/clones [1], and the existence of real-time public-repo scanners [3,8]. All three converge: exposure is a past event that history-editing cannot reach.
- **"GROQ detection ≠ revocation"**: the supported-patterns table [3] (GROQ partner=✗) + partner-program mechanics [4] (only partnered providers get the auto-revoke webhook) converge to explain why JARVIS's 2026-05-31 incident required a manual rotate where an AWS/Anthropic key might not have.

Save to: 2026-06-01-secrets-hygiene-end-to-end.md
