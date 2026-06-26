---
agent: vision
query: Verifying open-source repo provenance under typosquat/naming-confusion pressure — pinned-tag clones, commit verification, canonical vs copycat forks
date: 2026-06-26
mode: concept
domain: devsecops
top_finding: Provenance tooling (SLSA, npm provenance, Sigstore, signed commits) answers "did this artifact come from the repo it claims" — it does NOT answer "is this the repo I actually meant." Naming-confusion/typosquat is explicitly out of scope for SLSA, so canonical-identity vetting is a separate, manual gate that must run BEFORE any provenance check.
applies_to: [jarvis, alt-ego, general]
connects_to: [supply-chain-security, mcp-supply-chain-vetting, git-commit-signing, slsa-provenance, npm-lifecycle-scripts]
---

# Verifying Open-Source Repo Provenance Under Typosquat / Naming-Confusion Pressure

## Mode
**concept** — Kenneth hit this for real (the open-gen-ai P1), and the underlying skill (provenance vs. identity vetting) is foundational and reusable across every future repo/MCP he wires in. Concept mode is the right shape: prerequisites, canonical references, the common mistake, and a runbook landed on his actual `.mcp.json` gate.

## Answer
There are two different questions hiding inside "is this repo safe to clone," and the entire industry tooling stack only answers the second one:

1. **Identity / naming-confusion:** "Is `Anil-matcha/Open-Generative-AI` the repo I actually mean, and not one of three copycat forks or a name-clashing MCP?" — **No spec covers this.** SLSA explicitly states it does *not* protect against typosquatting or tricking a consumer into using an unintended package [1]. This is a manual, human gate.
2. **Provenance / integrity:** "Once I've decided which repo is canonical, did *this exact artifact* come from *that* repo's source, unmodified?" — This is what SLSA, npm provenance, Sigstore/cosign, and signed commits answer [1][2][3].

The load-bearing mistake — the one Kenneth's Ultron finding caught — is running step 2 to feel safe while skipping step 1. A copycat fork can have perfectly valid provenance attesting that its (malicious) tarball was honestly built from *its own* (malicious) source. Provenance is necessary but never sufficient under naming-confusion pressure. The correct order is: **establish canonical identity → pin to an immutable commit SHA → verify integrity/provenance → audit install hooks before any code runs.**

A second hard fact that reframes everything below: **GitHub's "Verified" badge attests to a signing key, not to authorship.** The git author/committer fields are arbitrary free text — `git commit --author "torvalds <torvalds@kernel.org>"` works for anyone [4][5]. So "this repo's commits are by a famous person" proves nothing unless those commits are *signed by a key you independently trust*, and even then it proves only key custody, not that you're looking at the right project.

## How it works

**Why naming-confusion is unsolved by provenance (the core gap).**
SLSA v1.0's verification model has the consumer check that an artifact's provenance matches *expected values* — expected source repo URI, expected builder identity, expected `buildType` [1]. The word doing all the work is **"expected."** SLSA assumes you already know the canonical source repo. It is silent on how you arrived at that expectation. Its own threat model says it does not cover (a) typosquatting, (b) a malicious insider with write access to the source repo, or (c) compromise of the build platform [1]. npm's own provenance docs echo this: provenance "does not guarantee the package has no malicious code" — it gives a verifiable link to *a* source repo and build, which you must then decide to trust [2]. So provenance moves the trust question from "trust the binary" to "trust the named source repo" — and naming-confusion attacks live exactly at that named-source layer.

**Distinguishing canonical from copycat (the manual gate).** GitHub gives you weak-but-real signals; none is decisive alone, so you triangulate:
- **Fork-network marker.** A true fork renders "forked from `<upstream>`" under the repo name. But a copycat can be created as a *fresh, non-fork repo* (push a clone into a brand-new repo) and will carry **no** "forked from" badge — so absence of the badge proves nothing, and presence of it just tells you the upstream, which you should then go read [6]. GitHub also hides forks-of-forks by default, so the fork network UI undercounts.
- **Provenance of the *name*, not the code.** Canonical identity is established off-platform: the project's own docs/site/PyPI/npm page, a release announcement, the maintainer's verified social/homepage — and critically **never a DM'd or chat-pasted link** (that's the typosquat delivery vector; Ultron's resolution called this out explicitly). The canonical URL must be reached by independent navigation, not by clicking a supplied link.
- **Account + history age, contributor graph, star/issue/fork velocity** — a copycat spun up to ride a trending project shows a thin, recent, single-author history and stars that arrived in a suspicious burst. Useful as corroboration, trivially gamed in isolation.
- **Name-clash with an already-wired dependency** (the Higgsfield MCP case): two different things claiming the same human-readable name is itself the red flag. Resolve by full namespace (`org/repo`, scoped npm `@org/pkg`), not the bare name.

**Pinning: tags lie, SHAs don't.** A git tag (`v2.0.0`) is a *mutable named pointer* — a maintainer or an attacker with push rights can force-push it to a different commit, and the name never changes [7][8]. So "clone `@v2.0.0`" is not a pin; it's a pin *to a name that can be moved out from under you*. The only immutable reference is the **full 40-char commit SHA** — it's the hash of the content, so a moved tag leaves your pinned SHA still pointing at the original bytes [7][8]. GitHub's new "immutable releases" lock a tag to a commit *while the release exists*, but the docs are explicit it does not stop tag force-pushing in general — SHA pinning remains the only reliable protection [7]. The verify-HEAD step in Ultron's resolution is exactly this: after `git clone --branch v2.0.0` (which detaches HEAD at the tag's commit [9]), run `git rev-parse HEAD` and **record + compare** that SHA against a value you obtained independently (e.g. `git ls-remote --tags <url>` from the canonical URL, cross-checked against the release page). From then on, the recorded SHA — not the tag — is what you trust and re-pin to.

**Commit/tag signing — what it does and doesn't buy you.** Signing (GPG, or SSH via `gpg.format=ssh`, or Sigstore `gitsign`) lets GitHub show "Verified," meaning the signature cryptographically matches a key registered on *some* account [4]. Caveats that matter:
- It verifies the *key*, not the free-text author/committer identity — spoofed authorship still renders fine; signing is what lets a consumer *distinguish* a genuinely-signed commit from a spoofed one, but only if you know which key is legitimate [4][5].
- SSH signing keys have **no revocation or expiry** mechanism the way GPG does; once GitHub records a verification it persists even after key revocation/expiry [4]. So "Verified" can be historically true for a key that's since been compromised.
- Most repos don't sign at all (commit signing is still a minority practice on GitHub [5]), so absence of "Verified" is the common case and not itself damning — it just means signatures give you no signal here and you fall back on SHA pinning + source audit.

**npm/MCP provenance — the supply-chain layer (Kenneth's 2026-06-18 finding).** npm provenance generates a Sigstore-signed SLSA statement at publish time: package name+version, **tarball SHA-512**, source repo URI, and the CI build environment; Fulcio issues a ~10-min cert, the bundle goes to the Rekor transparency log, and `npm audit signatures` verifies the bundle and that the attested subject matches what's installed [2][3]. This is genuinely strong *for the package that has it* — but two gaps bite directly:
- It attests the **source repo URI**, which is exactly the field a typosquat manipulates. Valid provenance for `@evil/open-generative-ai` proves it was honestly built from evil's repo. Provenance ≠ identity.
- **The transitive tree is unpinned even when the top package is pinned.** A version pin on the root doesn't lock its dependencies' resolution; `npx -y` re-resolves the whole tree at run time. The fix is a committed lockfile with integrity hashes (`package-lock.json` `integrity:` SHA-512 per package) plus a pre-install step, *not* `npx -y` in scheduled jobs.

**Install hooks — the "trust runs before you read it" trap (the open-gen-ai submodule + agent-browser findings).** `npm install` runs `preinstall`/`install`/`postinstall` scripts from *every package in the tree* with your full user privileges — filesystem, env vars, SSH keys, cloud creds [10]. This is the delivery mechanism for nearly every npm supply-chain attack [10]. Defenses:
- **`--ignore-scripts` / `ignore-scripts=true` in `.npmrc`** blocks lifecycle hooks — but **not** a malicious `bin` entry that fires when you later invoke the command [10]. (npm v12 will default install scripts off, but don't rely on a future default [10].)
- **Audit before install:** grep every `package.json` in the tree (root + workspaces + submodules) for `scripts.preinstall|install|postinstall` and for `"hasInstallScript": true` in the lockfile. Kenneth's resolution — check 3 submodule + 3 workspace `package.json` files on clone — is precisely this. **Submodules inherit trust silently:** a clone with `--recurse-submodules` pulls a *different* org's code (the SamurAIGPT/Vibe-Workflow case) that you never separately vetted. Clone *without* recursion first, read the `.gitmodules` targets, vet each org, then init submodules deliberately.
- **Opaque native binaries** (the `sd.cpp` `.exe`, the agent-browser postinstall download with no checksum/signature, TLS-only) are the worst case: no provenance, no signature, and a binary you can't read. Resolution that held: **prefer a source build over a shipped `.exe`, demand `safetensors` over pickle for model weights, and never let a `postinstall` fetch-and-run an unsigned binary** — TLS proves you reached *a* server, not that the bytes are the maintainer's.

**OpenSSF Scorecard — automated triage, not a gate.** Scorecard scores a repo 0–10 across heuristics (pinned dependencies, branch protection, code review, signed releases, dangerous workflows, presence of binary artifacts) [11]. Run it (`scorecard --repo=github.com/org/repo`) as a *fast first read* on a candidate's hygiene. It will flag unpinned deps and committed binaries — useful corroboration — but it scores the repo you point it at, so it cannot tell you that repo is the *wrong* (copycat) one. Same limitation as everything else: triage tool, not identity oracle.

## How this applies to Kenneth's stack

This is squarely the **"other"-surface vetting gate** — the gate every third-party repo or MCP server passes through before it lands in `.mcp.json` or gets cloned into a build (CLAUDE.md §6, "ultron gates every new MCP/plugin … supply-chain review, same as a deploy"). Kenneth already hit all four failure classes in the ledger; this brief turns the ad-hoc resolutions into one ordered runbook. Run it in this order — each gate is cheap and front-loads the manual identity check that no tool does for you:

**Gate 0 — Canonical identity (manual, the one nothing automates).**
- Reach the repo by independent navigation from the project's own published home (PyPI/npm page, official site, release announcement). **Never the DM'd/chat-pasted link** — that was the literal open-gen-ai vector.
- Resolve by full namespace: `Anil-matcha/Open-Generative-AI`, scoped `@org/pkg`. If two things claim the same bare name (the Higgsfield MCP clash), that ambiguity *is* the finding — disambiguate before proceeding.
- Quick corroboration: fork-network badge (read the upstream if present; absence proves nothing), history depth, single-author + burst-stars smell.

**Gate 1 — Pin to a SHA, not a tag.**
```
git clone --branch v2.0.0 --no-recurse-submodules <canonical-url> repo
cd repo && git rev-parse HEAD        # record this 40-char SHA
git ls-remote --tags <canonical-url> # cross-check the tag→SHA mapping independently
```
Record the SHA in the integration's notes/lockfile. From here on you trust the SHA, not `v2.0.0`. This is the "verify HEAD" step, made concrete.

**Gate 2 — Read the install surface before anything executes.**
- `.npmrc` with `ignore-scripts=true` during vetting.
- Grep every `package.json` (root + all workspaces + all submodule targets) for `preinstall/install/postinstall` and the lockfile for `"hasInstallScript": true`.
- Read `.gitmodules`; vet each submodule's *org* as a fresh Gate-0 (SamurAIGPT case). Only then `git submodule update --init`.
- Any `postinstall` that downloads-and-runs a binary, or any shipped `.exe`/pickle: **NO-GO** unless you can build from source and the weights are `safetensors`. (agent-browser, sd.cpp.)

**Gate 3 — Provenance/integrity, knowing its limits.**
- If on npm: `npm audit signatures` and confirm the attested **source repo URI matches the canonical repo from Gate 0** (this is where provenance finally pays off — it ties the tarball to the repo you already decided is canonical).
- Run **OpenSSF Scorecard** on the canonical repo as a hygiene read.
- For **scheduled JARVIS MCP invocations:** kill `npx -y`. Pre-install into a pinned, lockfile-hash-locked tree and invoke the local binary — the 2026-06-18 transitive-pin finding. A version pin on the MCP package does not pin its dependency tree; the lockfile `integrity:` hashes do.

The one-line mental model to carry: **provenance tells you a package is honestly from *a* repo; only Gate 0 tells you it's *your* repo. Do Gate 0 first, every time.** That single reordering is what would have flagged the three Higgsfield copycats before any clone.

## How this connects to the wiki

The vault is currently near-empty (no `index.md`, empty agent brief dirs), so this brief is foundational — it should seed several canonical pages rather than strengthen existing ones.

- **New page worth writing:** [[supply-chain-security]] — umbrella concept page; this brief is its first real anchor (provenance vs. identity, the two-question split).
- **New page worth writing:** [[mcp-supply-chain-vetting]] — the `.mcp.json` / repo intake gate as a reusable runbook (Gates 0–3 above); directly serves CLAUDE.md §6's Ultron-gates-every-MCP rule.
- **New page worth writing:** [[git-commit-signing]] — "Verified" attests to key not authorship; SSH-no-revocation caveat; free-text author spoofing.
- **New page worth writing:** [[slsa-provenance]] — SLSA v1.0 build track, npm provenance/Sigstore/Rekor mechanics, and the explicit typosquat-out-of-scope limitation.
- **New page worth writing:** [[npm-lifecycle-scripts]] — preinstall/postinstall attack surface, `--ignore-scripts` + its `bin`-field gap, npm v12 default change.
- **Strengthens (cross-agent):** the `security-ledger.md` open-risks entries dated 2026-06-18/19/22 — this brief is the "how this applies" anchor those entries were waiting for (per the ledger's own header note that Vision reads it to bias toward recurring weak spots). The recurring weak spot is clear: **trust-runs-before-read** (install hooks, native binaries, npx re-resolution) shows up four separate times.

## Where we're uncertain
- **npm v12 install-script default:** sources indicate npm v12 will default lifecycle scripts off [10], but treat that as forward-looking — verify the installed npm version's actual default rather than assuming it; don't drop `ignore-scripts=true` on the strength of a future release.
- **GitHub "immutable releases"** is recent and GA-ish as of mid-2026 [7]; exact enforcement boundaries (does it block tag deletion + force-push fully, for how long) are worth confirming against current GitHub docs before relying on it instead of SHA pinning. SHA pinning is the safe default regardless.
- **SSH signing-key revocation:** confirmed that GitHub persists historical "Verified" status and SSH keys lack native revocation/expiry [4]; whether GitHub has since added any SSH-key revocation-list support is worth a re-check on the next pass.
- I did not deep-read the full SLSA v1.0 *threat model* page line-by-line (read the verifying-artifacts page + summaries); the "typosquat out of scope" and "malicious insider out of scope" claims are stated in SLSA's own materials and corroborated by npm's provenance docs, so they're load-bearing-safe, but the threat-model page itself is the primary citation to pull if writing the [[slsa-provenance]] page.

## If Kenneth wants to push further
1. **Build the Gate 0–3 runbook into the `/audit` or `/integrate` skill as a checklist Ultron runs automatically on any new `.mcp.json` candidate** — turn this brief into enforced workflow, not a doc. The grep-for-install-hooks and `git rev-parse HEAD` steps are scriptable; the canonical-identity step needs a human prompt ("where did this URL come from?").
2. **Dossier on `gitsign` / Sigstore keyless commit signing** — if Alt. Ego ever wants its *own* releases to carry verifiable provenance (so *Kenneth's* consumers can do Gate 3 on his code), keyless Sigstore signing via GitHub Actions OIDC is the low-friction path and worth a deep file before beta.

## Sources

Accessed 2026-06-26. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **SLSA v1.0 — Verifying artifacts.** https://slsa.dev/spec/v1.0/verifying-artifacts — consumer verification model (expected source/builder), and the explicit statement that SLSA does not cover typosquatting, malicious insiders, or build-platform compromise. The load-bearing "provenance ≠ identity" citation. Tier: **primary**.
2. **npm/provenance README (npm official).** https://github.com/npm/provenance/blob/main/README.md — what npm provenance attests (tarball SHA-512, source repo URI, build env), Fulcio/Rekor flow, and the "does not guarantee no malicious code" limitation. Tier: **primary**.
3. **Generating provenance statements — npm Docs.** https://docs.npmjs.com/generating-provenance-statements/ — `npm audit signatures`, trusted publishing, Sigstore signing requirements. Tier: **primary**.
4. **About commit signature verification — GitHub Docs.** https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification — "Verified" semantics (key match, not authorship), SSH-no-revocation, persistent historical verification. Tier: **primary**.
5. **On the Prevalence and Usage of Commit Signing on GitHub (arXiv 2504.19215).** https://arxiv.org/html/2504.19215v1 — empirical: signing is a minority practice; author/committer fields are spoofable by design. Tier: **primary** (peer-reviewed-style preprint).
6. **Fork a repository / Working with forks — GitHub Docs.** https://docs.github.com/articles/fork-a-repo — fork-network marker semantics; forks-of-forks hidden by default. Tier: **primary**.
7. **Immutable releases / Using immutable releases and tags — GitHub Docs.** https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases — tag-lock scope and the explicit note that SHA pinning remains the reliable protection. Tier: **primary**.
8. **What Are Immutable Tags — Legit Security.** https://www.legitsecurity.com/blog/what-are-immutable-tags-and-can-they-protect-you-from-supply-chain-attacks — tags are mutable named pointers; force-push moves them; SHA is content-immutable. Tier: **trade**.
9. **git-clone Documentation (git-scm).** https://git-scm.com/docs/git-clone — `--branch <tag>` detaches HEAD at the tag's commit; basis for the verify-HEAD step. Tier: **primary**.
10. **NPM Ignore Scripts Best Practices — Nodejs-Security / Semgrep npm v12 change.** https://www.nodejs-security.com/blog/npm-ignore-scripts-best-practices-as-security-mitigation-for-malicious-packages — lifecycle-hook attack surface, `--ignore-scripts` and its `bin`-field gap, v12 default flip. Tier: **trade**.
11. **OpenSSF Scorecard checks — ossf/scorecard.** https://github.com/ossf/scorecard/blob/main/docs/checks.md — the heuristic checks (pinned deps, signed releases, dangerous workflows, binary artifacts) and 0–10 scoring. Tier: **primary**.

### Triangulation notes
- **"Provenance does not solve naming-confusion/typosquat"**: triangulated across SLSA v1.0 verifying-artifacts [1] (explicit out-of-scope), npm/provenance README [2] ("does not guarantee no malicious code"), and Scorecard's scope [11] (scores the repo you name). All three converge: every tool assumes you already chose the canonical source; none validates that choice.
- **"Tags are not a pin; only the SHA is"**: triangulated across GitHub immutable-releases docs [7], git-clone docs [9], and Legit Security [8]. Converge cleanly — even GitHub's own immutability feature documents SHA pinning as the residual reliable control.
- **"Verified ≠ authorship"**: GitHub docs [4] + arXiv study [5] + the well-documented `--author` spoof [5]. Converge: the signature binds a key; the human identity fields are free text.

Save to: JARVIS/wiki/raw/agents/vision/2026-06-26-repo-provenance-vs-typosquat-identity.md — ready to /ingest after save.
