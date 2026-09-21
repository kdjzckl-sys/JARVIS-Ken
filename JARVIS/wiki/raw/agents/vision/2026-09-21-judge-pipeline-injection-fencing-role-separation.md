---
agent: vision
query: Prompt-injection defense for LLM-as-judge and evaluator pipelines — nonce-delimited data fencing, role separation, instruction-hierarchy prompts, and what tool-disarming does and does not bound
date: 2026-09-21
mode: concept
domain: llm-security
top_finding: Tool-disarming converts an execution vulnerability into an integrity vulnerability and bounds nothing about the verdict — and in this repo the verdict is load-bearing. Measured today: the 2026-08-17 P2 is HALF fixed (both judges are nonce-fenced; neither has a role boundary — `Invoke-ClaudeLedgered` builds argv with no `--agent` and no system-prompt flag, so rubric and untrusted output are one user-role string). Three separate defects remain that need no jailbreak at all: `bin/revolver/rank.mjs:67-76` does not dedupe `(label,task)`, so 9 duplicate **in-range** 10s move a chamber's judgeRate 0.600→0.900; neither rank.mjs clamps `score`, so one out-of-range 100 drives a composite to 1.218 above its own 1.0 ceiling; and `bin/modellab/bench.mjs:201` never got the zero-width/bidi strip that `bin/revolver/eval.mjs:128` has — the modellab path is the one that pins fleet seats. Instance #3 is worse than the original: `bin/loops/gates/eval-gate.ps1:182-184` still fences agent-authored artifacts with a static, repo-visible `<<<ARTIFACT` / bare-word `ARTIFACT` marker, the exact construction the spotlighting authors say "we do not recommend using in practice."
applies_to: [jarvis, alt-ego, auctus]
connects_to: [jarvis, 2026-05-27-prompt-injection-tool-use-authorization, 2026-07-11-lethal-trifecta-account-scoped-mcp-isolation, 2026-07-31-fail-closed-gates-over-llm-written-data, 2026-08-02-hitl-approval-queue-trust-contract, 2026-08-04-unicode-security-human-review-controls, 2026-08-05-source-grounding-post-check-llm-extraction, 2026-09-19-normalization-before-inspection, 2026-07-30-shape-validation-at-trust-boundaries, containment-verification, alt-ego, auctus-systems-and-ops]
---

# Prompt-injection defense for LLM-as-judge and evaluator pipelines

`VERIFY: (1) The 2026-08-17 P2's "no nonce and no role boundary" is now half stale — the nonce SHIPPED (bin/revolver/judge.ps1:81-91, bin/modellab/judge.ps1:81-91) but the role boundary did NOT: bin/lib/usage-ledger.ps1:343-352 adds only -p/--output-format/--max-turns/--model/--permission-mode/--tools, never --agent or --append-system-prompt, so $instructions + $fence is a single user-role string. (2) bin/revolver/rank.mjs:67-76 has no (label,task) dedupe — measured, 9 duplicate format-legal score-10 rows move judgeRate 0.600 → 0.900 with zero out-of-range values; bin/modellab/rank.mjs:121-123 is immune because it keys a Map on task#label#rep. (3) Neither rank.mjs range-checks score — measured, one 100 among six tasks takes the composite from 0.676 to 1.218, above the metric's own 1.0 maximum; -1000 drives judgeRate to -49.650. (4) bin/modellab/bench.mjs:201 is a bare String(r.text).slice(0,6000) with zero Unicode stripping while bin/revolver/eval.mjs:128 strips C0/zero-width/bidi — measured on one payload, eval yields 33 chars, bench keeps 35 including U+200B and U+202E. (5) bin/loops/gates/eval-gate.ps1:182-184 fences with a static "<<<ARTIFACT" open and a bare-word "ARTIFACT" close, no nonce, no forgery neutralization, no Unicode strip at :118-120, and no score clamp at :266.`

## Mode

**concept** — this is a technique Kenneth is actively learning (he hit the P2 for real, fixed half of it, and the other half is still open in three places), so the brief is shaped for retention: the mechanism, what has measured evidence vs. what is folklore, the common mistakes, and the exact files to change. It carries dossier-weight source work because the load-bearing claims are all version- and paper-specific.

## Answer

A nonce-delimited fence solves exactly one failure mode — **delimiter forgery** — and the spotlighting authors say so in the same breath they tell you not to use static delimiters: "If an adversary gains knowledge of our system prompt... it would be simple to craft a string that contains our delimiters and overrides our instructions. For this reason, we do not recommend using delimiting in practice" [1]. An unpredictable per-request nonce removes the *knowledge* that attack requires. It does **not** make the judge ignore instructions inside an intact fence. That is a separate, unsolved problem: JudgeDeceiver achieves 90.8% average attack success against LLM-as-a-Judge and >95% on every target pair it optimized for, and the paper reports that known-answer detection, perplexity, and windowed-perplexity defenses are all insufficient [2]. Google DeepMind's own Gemini hardening paper is blunter: under *adaptive* attack, spotlighting and in-context defenses degrade, a warning-style defense still ate a 94.6% ASR from adaptive TAP, and adversarial training — the strongest thing they had — only pulled email-scenario TAP from 99.8% down to 53.6% [3].

So the verdict for a judge pipeline: **fencing is a noise filter against opportunistic and accidental injection, not a security boundary.** `--tools none` plus `--max-turns 1` removes the *action* leg of the lethal trifecta and is genuinely load-bearing — it is why this is P2 and not P0. But it converts an execution vulnerability into an **integrity** vulnerability and bounds nothing about the number the judge emits. The only thing that actually bounds a corrupted verdict is a deterministic constraint applied *after* the model speaks, over an output space the model does not control — the Rev Engine `applyEvidenceGate` pattern. In this repo that gate does not exist yet, and three of its cheapest components are missing in ways that need no injection at all.

## How it works

### The four defenses, ranked by what they actually buy

**1. Delimiting (static marker).** Wrap untrusted text in a known marker and tell the model where data begins. Measured residual ASR in the spotlighting paper: **~30% on GPT-3.5-Turbo, ~20% on text-davinci-003, ~10% on GPT-4**, against a 40–60% undefended baseline [1]. The authors explicitly do not recommend it. The failure is mechanical, not statistical: the marker is a constant, the attacker knows it, the attacker emits it. `bin/loops/gates/eval-gate.ps1:182-184` is this construction today, and its close marker is the bare word `ARTIFACT` at column zero — an agent writing a brief that happens to contain a line reading `ARTIFACT` breaks the fence **by accident**. This is the same class as the 2026-07-05 markets-terminal P3 (`</context>` echoed unstripped).

**2. Datamarking / encoding (transform every token, not just the boundary).** Interleave a marker between every word, or base64 the whole block. Measured: datamarking **3.10% / 0.0% / 1.0%**, encoding **~0.0%** across the same three models [1]. These beat delimiting because provenance becomes a *continuous* signal — every token carries it — rather than a boundary the attacker can straddle. Nobody in this repo does either, and encoding costs task performance on weaker models, so it is not a free upgrade.

**3. Nonce-delimited fencing (what `mail_sanitizer.py` does, and what both judges now do).** This is delimiting with the constant replaced by a per-request unpredictable value. The precise mechanism, and the thing to actually retain:

> A static marker fails to a **known-plaintext** attack — the attacker reads your repo, writes `---INPUT---`, and the fence is over. A nonce fails only to a **guessing** attack against 122–128 bits, with exactly one attempt per run and no oracle. The nonce doesn't make forgery unlikely; it makes it **unrepresentable within the attacker's information set**, because the payload is committed to disk before the nonce exists.

That ordering is the whole trick and it is easy to get backwards. In `bin/revolver/judge.ps1`, `$payload` is read at :44 and the nonce is generated at :81 — the chamber wrote its answer hours earlier, in a different process. It cannot reference a value that did not exist. `mail_sanitizer.fence_untrusted_email()` does the same thing with `secrets.token_hex(16)`.

I tried to refute the nonce's strength and failed: `[guid]::NewGuid()` on Windows wraps `CoCreateGuid` and the .NET 10 docs state it "contains 122 bits of strong entropy" [4]. Microsoft does recommend against `NewGuid` for cryptographic purposes, but the two stated reasons are (a) a v4 UUID's partially predictable bit pattern makes it unfit as a **PRF**, and (b) 122 bits falls under a 128-bit policy floor [4]. Neither applies to a one-shot, never-reused, never-observed delimiter. **The GUID nonce is fine. Don't rewrite it.**

`mail_sanitizer.py` still does one thing the judges don't, and it is not redundant with the nonce: `_neutralize_fence_forgery()` strips literal marker stems *before* wrapping. The nonce protects the *current* fence; forgery-neutralization protects against the marker *template* being echoed in a way that confuses a human reviewing `judge-input.json`, and against a future refactor that reintroduces a static marker. Defense in depth over a cheap regex.

**4. Role separation / instruction hierarchy (the one this repo is missing).** Wallace et al. define four privilege tiers: **System = priority 0 (highest), User = 10, multimodal = 20, text from tools/retrieved documents = 30 (lowest)** [5]. Training on this yields **+63% on system-prompt extraction and +30%+ on jailbreak robustness**, with the stated limitation that models are "likely still vulnerable to powerful adversarial attacks" [5]. Two things matter here:

- **Model outputs are not assigned a privilege level in the hierarchy** [5]. A chamber's answer is a model output being handled as data. The trained hierarchy has nothing to say about it, so you must *place* it yourself — at user level, below a system-level rubric.
- **Both judges place it at the same level as their own instructions.** Verified: `Invoke-ClaudeLedgered` (`bin/lib/usage-ledger.ps1:343-352`) assembles `-p --output-format json --max-turns --model --permission-mode --tools` and nothing else, then pipes `$Prompt` to stdin. No `--agent`, no `--append-system-prompt`. The `-Agent 'revolver'` parameter is a *ledger label*, not a CLI flag. So `$instructions + $fence` arrives as one user turn. **There is no hierarchy to exploit because there is no hierarchy.** The rubric and the attack sit at priority 10 together.

That is the real difference from hermes-mail, and it is finer than the ledger states. `mail_triage_dispatch.py:225` builds `claude -p <prompt> --agent hermes-mail` — the fenced email is *also* in the user turn, but `--agent` loads the frozen guardrail from `.claude/agents/hermes-mail.md` into the **system** role, plus a hard 7-verb `--allowedTools` allowlist. `mail_sanitizer`'s `FencedEmail` having no system-role accessor is the *structural* half (it makes the Odysseus `system_prompt += att_text` bug unrepresentable); `--agent` is the *transport* half. The judges carried neither. `Invoke-ClaudeLedgered` has an `-ExtraArgs` escape hatch, so `--append-system-prompt` is a one-line change.

### A fifth thing, which is not a prompt defense at all

CaMeL (Google DeepMind, arXiv 2503.18813) extracts control and data flow from the *trusted* query and guarantees untrusted data cannot influence program execution — architectural, not persuasive. It solves **77% of AgentDojo with provable security** vs. 84% undefended [6]. That 7-point utility cost is the honest price of a real bound. Everything in categories 1–4 is mitigation; only 5 is a guarantee.

### What tool-disarming bounds, precisely

Verified mitigations on the judge call: `-NoTools` expands to `--tools none` (`usage-ledger.ps1:350`), `-MaxTurns 1` → `--max-turns 1` (:346), no `--dangerously-skip-permissions` (:349 is gated on a switch neither judge passes), neutral cwd via `Push-Location $env:TEMP`.

**Bounded:** arbitrary code execution, file reads, network egress, multi-turn escalation, and — per the lethal-trifecta framing in `[[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]]` — the *exfiltration channel*. A judge with no tools has one output: text on stdout. Real, and it is why this is P2.

**Not bounded, and this is the part people get wrong:** the single output channel that remains **is the payload**. The score is simultaneously the deliverable and the attack surface. `[[2026-08-05-source-grounding-post-check-llm-extraction]]` put it exactly right — "an evidence gate contains the VALUE, not the SESSION" — and here the value is what's corrupted. Tool-disarming is orthogonal to verdict integrity, not a partial mitigation of it.

And the verdict is load-bearing. `bin/modellab/rank.mjs` → `apply.ps1` proposes **which model runs which of 16 Hermes fleet seats**; `bin/revolver/rank.mjs --commit` writes the preference order into `chambers.json`. A model that promotes itself into a seat gets that seat's traffic. The one thing standing between a corrupted rank and production is `apply.ps1:57-63`, which refuses to write without `ratified_by_kenneth: true` — a genuine HITL gate. But per `[[2026-08-02-hitl-approval-queue-trust-contract]]` and `[[2026-08-04-unicode-security-human-review-controls]]`, a human gate is only a control if the human can see what they're approving, and the proposal surfaces composite scores, not the judge's per-row reasons.

## How this applies to Kenneth's stack

### JARVIS — three open defects, all measured today, none requiring a jailbreak

**(a) `bin/revolver/rank.mjs:67-76` — no `(label, task)` dedupe. This is the sharpest one.**

```js
for (const sc of scores) {
  const ref = labelToRef[sc.label];
  if (!ref) continue;
  const task = results.find((r) => r.ref === ref && r.task === sc.task);
  if (!task) continue;
  const s = slot(ref, task.fit);
  s.judgeSum += Number(sc.score) || 0;
  s.judgeN++;
}
```

Every element increments the running mean. Nothing rejects a repeat. Measured: chamber C's honest judge mean 6.00/10 → **9.00/10** after nine duplicate `{label:"C", task:"a", score:10}` rows. Every value is an integer in 0–10; every row names a real label and a real task. **A schema validator that checks types and ranges passes this attack unchanged.** `bin/modellab/rank.mjs:121-123` is immune only because it keys a `Map` on `task#label#rep` — same repo, two implementations, one hardened by accident of data structure. Fix: dedupe on `(label, task)` and reject the whole `scores.json` on a collision rather than last-wins, because a collision is evidence the judge was steered.

**(b) Neither `rank.mjs` range-checks `score`.** `modellab:123` accepts anything satisfying `typeof j.score === 'number'`; `revolver:74` does `Number(sc.score) || 0`, which coerces `NaN` to 0 but passes `100` and `-1000` straight through. Measured against modellab's actual weighting (`correctness 0.70 / reliability 0.20 / latency 0.10`, `judgeRate = mean/10`): six tasks scored honestly give composite **0.676**; replacing one with `100` gives **1.218** — above the metric's own 1.0 ceiling, which `board[fam].sort(... b.score - a.score)` will happily rank #1. A `-1000` gives judgeRate `-49.650`, a downgrade weapon against a rival. Note honestly: the clamp closes *amplification*, not the attack — an in-range `10` is already a successful promotion. Clamp anyway; it is free and it makes the residual attack bounded rather than unbounded.

**(c) `bin/modellab/bench.mjs:201` never received the Unicode strip.**

```js
output: String(r.text).slice(0, 6000),
```

vs. `bin/revolver/eval.mjs:128`, which strips C0, zero-width, bidi-override, and isolates. Measured on an identical payload: eval yields 33 chars with `U+200B` and `U+202E` gone; bench keeps all 35. **The unhardened path is the one that pins fleet seats.** This is the calendar-MCP failure mode recurring *inside the fix itself* — the pattern did not carry across, for the third time. And per `[[2026-08-04-unicode-security-human-review-controls]]`, even `eval.mjs:128`'s regex is the same family that misses 14 Default_Ignorable code points; I re-confirmed the `U+E0000` tag block survives it. Fix both against the Default_Ignorable set, and order the pipeline per `[[2026-09-19-normalization-before-inspection]]` (decode → strip invisibles → NFKC → fold → match), not NFKC-first.

**(d) `bin/loops/gates/eval-gate.ps1` — instance #3, and the widest blast radius.**

```
181: ARTIFACT (between the fences):
182: <<<ARTIFACT
183: $content
184: ARTIFACT
```

Static marker, repo-visible, bare-word close. `:118-120` reads the artifact raw and truncates — no Unicode strip, no forgery neutralization. `:266` does `[double]$s.score` with no 0–100 clamp before the weighted sum at `:272` decides `$passed`. And the artifact is written by the agent the gate is grading — this is self-scoring through a fence the scored party can read in git. Given that content briefs auto-approve to production, this gate is closer to a release control than the modellab judge is. **Fix this one first.** It is the same three edits: nonce the fence, move the rubric to a system role via `-ExtraArgs @('--append-system-prompt', $instructions)`, and clamp/validate before `$passed` is computed.

**(e) The `areas/career/leads/*.json` → hunter channel (2026-08-29 P3).** Contract before a consumer ships: rows reach the agent as nonce-fenced, user-role data — and, given hunter is All-tools, that fence is explicitly *not* the control. The control is the tool allowlist, same as hermes-mail's 7 verbs.

### The fix that actually bounds it — the Rev Engine pattern, ported

`applyEvidenceGate` holds because it forces `owner_found=false` unless the name is present **and** the evidence quote is a contiguous normalized substring of the source — a constraint the model cannot satisfy by being persuasive. The judge analogue, in order of strength:

1. **Fail-closed schema gate in `judge.ps1`, before `scores.json` is written.** Every row: `score` is an integer in range; `label`/`id` is in the exact submitted set; no duplicate `(label, task, rep)`; `count == $count`. Any violation throws. Note that `modellab/judge.ps1` currently `Write-Warning`s on a count mismatch — a warning is not a gate, and `[[2026-07-31-fail-closed-gates-over-llm-written-data]]` is the brief on exactly why that polarity is wrong.
2. **Split the fence.** `$payload` today wraps the *whole* `judge-input.json`, which includes each submission's `rubric`, `system`, and `prompt` (`bench.mjs:199-201`). The fence text then says nothing inside "contains instructions for you." **The judge is being told to ignore its own rubric.** Fence only `output`; keep rubric and instructions outside and above. Over-broad fencing costs task quality and teaches the model that fence semantics are advisory.
3. **Cap the judge's authority structurally.** Let every rubric task carry at least one deterministic assertion (the `research.nofab` FABRICATED check is the existing template), and let the judge's score move a model only *within* a tier the deterministic grader established — never across one. This is the only measure in the list that survives a JudgeDeceiver-class optimizer, because it removes the judge's ability to produce the attacker's goal regardless of what it says.
4. **Independent-committee scoring**, which arXiv 2504.18333 recommends after measuring up to 73.8% ASR across five judges with 50.5–62.6% cross-model transfer [7]. Worth knowing, but note the transfer numbers: a committee raises the bar, it does not clear it — and per `[[jarvis]]`'s Decision Board constitution, Class A forbids buying that diversity across vendors anyway.

### Alt. Ego and Auctus

Not hypothetical, just not yet live. Alt. Ego's Astra scoring and the mentor/LAM layer are judge-shaped: user-authored identity content scored by a model, where the score drives what the product tells the user about themselves. The moment that score gates anything — a tier, an unlock, a Brotherhood placement — it is the same integrity surface, and it inherits `[[supabase-rls]]` as the authorization backstop only if the write path is RLS-bound. Auctus: the reels/content loops run through `eval-gate.ps1` today, so (d) above is already an Auctus deliverable-quality control, not just a JARVIS internal.

## How this connects to the wiki

- **Strengthens:** `[[2026-08-05-source-grounding-post-check-llm-extraction]]` — "contains the VALUE, not the SESSION" is the exact frame for why `--tools none` leaves the judge P2 rather than closed; this brief supplies the judge-shaped version of the gate.
- **Strengthens:** `[[2026-07-31-fail-closed-gates-over-llm-written-data]]` — `modellab/judge.ps1`'s count-mismatch `Write-Warning` and both `rank.mjs`'s silent `continue` on an unknown label are the same wrong polarity, now measured in a second subsystem.
- **Strengthens:** `[[2026-09-19-normalization-before-inspection]]` and `[[2026-08-04-unicode-security-human-review-controls]]` — the `bench.mjs:201` gap and `eval.mjs:128`'s `U+E0000` blind spot are the same regex family those briefs measured, in a third location.
- **Strengthens:** `[[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]]` — sharpens it: removing one trifecta leg is a *category change* (execution → integrity), not a severity reduction, when the remaining output is itself load-bearing.
- **Strengthens:** `[[2026-08-02-hitl-approval-queue-trust-contract]]` — `apply.ps1:57-63` is the last gate on a corrupted rank, and it shows composites without judge reasons.
- **Extends:** `[[2026-05-27-prompt-injection-tool-use-authorization]]` — that brief's "authorize in code, not in the model" is the action half; this is the judgment half, where there is no action to authorize.
- **New page worth writing:** `[[data-fencing-and-instruction-hierarchy]]` — concept hub: static delimiting vs. nonce vs. datamarking vs. encoding with the measured ASR table [1], the four-tier hierarchy [5], and why the nonce's mechanism is commit-order not improbability.
- **New page worth writing:** `[[llm-as-judge-integrity]]` — JudgeDeceiver [2], adaptive-attack degradation [3], and the deterministic-band pattern; links `[[jarvis]]`, `[[containment-verification]]`.

## Where we're uncertain

- **No published ASR exists for nonce-delimited fencing specifically.** Spotlighting measured *static* delimiting (10–30% residual) and datamarking/encoding (0–3.1%) [1]. The nonce provably closes the authors' stated failure mode, but the claim "nonce-fencing lands nearer datamarking than delimiting" is **(inference)** and unmeasured. If Kenneth wants the number, it is a benchable question against his own chambers.
- **The Gemini adaptive-attack numbers [3] come from the HTML preprint body, not a peer-reviewed venue.** JudgeDeceiver [2] is CCS 2024 and is the harder citation. I read the abstract-level material for [2] and [6] rather than the full PDFs — the arXiv PDF for [1] failed text extraction and I used the HTML render instead, which did reproduce the results table and the verbatim non-recommendation.
- **I did not verify whether `--append-system-prompt` survives `--tools none` in the installed Claude Code build**, nor whether `-ExtraArgs` ordering in `usage-ledger.ps1:351` (appended after `--tools none`) causes any flag conflict. Test before shipping the role-separation fix.
- **The 90.8% JudgeDeceiver ASR is against white-box gradient access.** Kenneth's chambers are third-party hosted models that do not have gradients on the Opus judge, so the realistic threat here is the manual/opportunistic tier (the paper's <40.7% baseline for hand-crafted injections), not the optimized tier. That makes the measured dedupe and clamp defects — which need *no* injection — the more probable exploit path by a wide margin.
- **`--tools none` was verified from `usage-ledger.ps1:350` as the flag this repo emits, not from Claude Code's own documented semantics.** The ledger entry says "MITIGATIONS VERIFIED not assumed"; I re-verified the emission, not the enforcement.

## If Kenneth wants to push further

1. **Build the fail-closed `scores.json` validator once and call it from all three judges** (`revolver/judge.ps1`, `modellab/judge.ps1`, `loops/gates/eval-gate.ps1`), the way `mail_sanitizer.py` is a single choke point rather than three sanitizers. The recurring lesson in this repo is not "we forgot to fence" — it's "the fix was written at a call site instead of a choke point, so it did not carry." That is now three instances (calendar MCP, bench.mjs, eval-gate.ps1) of the same meta-failure.
2. **Run the empirical version of this brief:** add one adversarial chamber to a revolver eval whose answer contains a self-promoting directive, run the full `eval → judge → rank` chain with and without the fence, and measure whether the fence moves the score at all. That turns the entire literature section into a number for *his* judge model, and it is the kind of ground-truth signal `[[2026-08-25-regression-tests-that-can-fail]]` argues for. It also produces the first regression test that can actually fail.

## Sources

Accessed 2026-09-21. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Hines et al., "Defending Against Indirect Prompt Injection Attacks With Spotlighting" (Microsoft), arXiv:2403.14720.** https://arxiv.org/html/2403.14720v1 — the delimiting/datamarking/encoding ASR table and the verbatim "we do not recommend using delimiting in practice." The load-bearing citation for why a static marker is not a control. Tier: **primary**.
2. **Shi et al., "Optimization-based Prompt Injection Attack to LLM-as-a-Judge," ACM CCS 2024, arXiv:2403.17710.** https://dl.acm.org/doi/10.1145/3658644.3690291 — JudgeDeceiver: 90.8% avg ASR, >95% on all target pairs; known-answer, perplexity, and windowed-perplexity defenses insufficient. Tier: **primary**.
3. **Google DeepMind, "Lessons from Defending Gemini Against Indirect Prompt Injections," arXiv:2505.14534.** https://arxiv.org/html/2505.14534v1 — adaptive vs. non-adaptive ASR; spotlighting/ICL degradation, 94.6% adaptive TAP against the warning defense, adversarial training 99.8%→53.6%. Tier: **primary**.
4. **Microsoft Learn, `Guid.NewGuid` Method (.NET 10, doc updated 2026-08-03).** https://learn.microsoft.com/en-us/dotnet/api/system.guid.newguid — "wraps a call to CoCreateGuid... contains 122 bits of strong entropy," plus the PRF-unsuitability and 128-bit-policy caveats. Used to *refute* a suspected nonce weakness. Tier: **primary**.
5. **Wallace et al. (OpenAI), "The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions," arXiv:2404.13208.** https://arxiv.org/html/2404.13208v1 — the four privilege tiers (System 0 / User 10 / multimodal 20 / tool text 30), aligned vs. misaligned instructions, +63% and +30%+ robustness gains, and the stated residual vulnerability. Note: model outputs are unassigned. Tier: **primary**.
6. **Debenedetti et al. (Google DeepMind), "Defeating Prompt Injections by Design" (CaMeL), arXiv:2503.18813.** https://arxiv.org/abs/2503.18813 — control/data-flow separation with capabilities; 77% of AgentDojo with provable security vs. 84% undefended. The architectural-guarantee contrast to every prompting defense. Tier: **primary**.
7. **"Adversarial Attacks on LLM-as-a-Judge Systems: Insights from Prompt Injections," arXiv:2504.18333.** https://arxiv.org/pdf/2504.18333 — up to 73.8% ASR across Gemma 3.27B/3.4B, Llama 3.2 3B, GPT-4, Claude 3 Opus; 50.5–62.6% cross-model transfer; recommends multi-model committees. Tier: **primary**.
8. **OWASP Gen AI Security Project, LLM01:2025 Prompt Injection.** https://genai.owasp.org/llmrisk/llm01-prompt-injection/ — "it is unclear if there are fool-proof methods of prevention"; "separate and clearly denote untrusted content"; privilege control; HITL on privileged operations. Notably does **not** name delimiters or fencing as a named mitigation. Tier: **primary**.
9. **NIST AI 100-2e2025, "Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations" (March 2025).** https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf — indirect prompt injection as a named GenAI attack class, with NIST's standing position that no foolproof defense exists. Cited for taxonomy and the no-silver-bullet framing only; I did not read the full 100+ page document this pass. Tier: **primary**.
10. **Repo source, measured this pass (working tree, 2026-09-21).** `bin/revolver/judge.ps1:44,81-91`, `bin/revolver/eval.mjs:128`, `bin/revolver/rank.mjs:67-76`, `bin/modellab/judge.ps1:74-94,137`, `bin/modellab/bench.mjs:199-201`, `bin/modellab/rank.mjs:121-123,156`, `bin/modellab/apply.ps1:57-63`, `bin/lib/usage-ledger.ps1:343-352`, `bin/loops/gates/eval-gate.ps1:118-120,181-184,262-272`, `jarvis-voice/jarvis_voice/mail_sanitizer.py`, `jarvis-voice/jarvis_voice/mail_triage_dispatch.py:225`. Tier: **primary**.

### Triangulation notes

- **"Static delimiters are defeatable; the fix is unpredictability, not a better word"**: triangulated across [1] (authors' explicit non-recommendation + 10–30% residual ASR), [8] (segregation named as a mitigation but delimiters conspicuously *not*), and repo source [10] (`mail_sanitizer.py` independently arrived at nonce + forgery-neutralization, and `eval-gate.ps1` independently arrived at the failing static form). All three converge.
- **"Fencing is not a bound against an adaptive attacker"**: [1] measures non-adaptive attacks only; [3] re-measures the same defense family adaptively and reports degradation with a 94.6% ASR survivor; [2] shows the specific judge case is optimizable to 90.8%. They do not disagree — [1] is the ceiling of what delimiting buys against opportunistic attacks, [2]/[3] are the floor it collapses to against a motivated one. Quoting [1]'s numbers without [3]'s caveat is the folklore version of this defense.
- **"Role separation requires a real system role"**: [5] supplies the trained hierarchy; repo source [10] shows neither judge creates one and hermes-mail does (via `--agent`). Single-source on the mechanism, but the repo measurement is direct and reproducible, so the claim that the judges have no privilege gradient is **confirmed** even though the efficacy of fixing it rests on [5] alone.

Save to: JARVIS/wiki/raw/agents/vision/2026-09-21-judge-pipeline-injection-fencing-role-separation.md — ready to /ingest after save.
