---
agent: vision
query: The trust contract for a human-in-the-loop approval queue — what a queue entry must and must not carry when its content originates in untrusted web text and its consumer holds live session credentials
date: 2026-08-02
mode: concept
domain: llm-security
top_finding: A human-in-the-loop queue is a *rendering* control, not a security control, until three properties hold at once — rendered bytes ≡ queued bytes, the approval covers every parameter the consumer will act on (not just the payload), and the consumer contains no LLM. The /network queue holds one of the three. The generalizing rule is polarity, not coverage: untrusted content may be **payload**, never **parameter** — and the queue entry must be value-typed for every parameter, not just for the body.
applies_to: [jarvis, auctus, alt-ego]
connects_to: [jarvis, auctus-systems-and-ops, alt-ego, mcp-tool-poisoning, agent-config-governance, 2026-07-11-lethal-trifecta-account-scoped-mcp-isolation, 2026-07-31-fail-closed-gates-over-llm-written-data, 2026-07-30-shape-validation-at-trust-boundaries, 2026-06-22-ssrf-confused-deputy-llm-browser-agents, 2026-05-27-prompt-injection-tool-use-authorization]
---

# The trust contract for a human-in-the-loop approval queue

`VERIFY: (1) classifyChannel resolves "email" before "linkedin" over attacker-authorable prose, so the automatable lane wins ties — read from source, re-check after any parser edit. (2) Gmail's compose deeplink `to=` accepts a comma-separated recipient list (RFC 6068 semantics) — inferred, needs a 60-second live test in the automation profile before it drives the validator design. (3) CDP on 127.0.0.1:9222 is unauthenticated by protocol design and the automation profile holds Gmail + LinkedIn + Canva logins simultaneously (PROFILES.md).`

## Mode

**concept** — this is a design contract Kenneth is about to implement, not a landscape survey or a single-artifact dossier. Shaped for retention: the rule, the mechanism, the concrete schema, the mistakes, and the canonical references to re-read. Grounded in five primary sources plus line-level reads of `lib/network.ts`, `lib/network-parse.mjs`, `areas/network/contacts/chris-droussiotis.md`, and `browser-use-agent/cdp_draft.py`.

## Answer

A human-in-the-loop approval queue does **not** become a security control by having a human in it. It becomes one only when three properties hold simultaneously: **(1)** the bytes rendered to the reviewer are identical to the bytes the consumer acts on; **(2)** the approval covers *every parameter* the consumer will act on — not just the message text but the recipient, the channel, the account, and the verb; and **(3)** the consumer contains no LLM, so the approved bytes can only ever be pasted, never interpreted. The `/network` queue holds exactly one of the three (bytes are snapshotted server-side at approve time, so the body is value-typed and TOCTOU-safe against extro's next run). It fails (1) on Unicode format characters and fails (2) structurally, because the single most dangerous parameter — the recipient — is not in the entry at all and must therefore be resolved at consume time from the same agent-written markdown.

The generalizing rule, and the thing to remember when this recurs on Alt. Ego and Auctus: **untrusted content may be payload, never parameter.** A body written from a target-controlled bio is fine as bytes-to-paste. The same text is catastrophic the moment any part of it selects *where the bytes go*, *which credential is used*, or *what verb runs*. Ultron's fix list ("add `to: null`") is correct but under-general; the contract is that the queue entry must be a **complete, value-typed, integrity-bound record of the entire action**, and the consumer must be an Action-Selector — a deterministic program over a closed vocabulary [1]. RFC 6068 wrote this rule for mail clients in 2010 and it is still the sharpest statement of it: a client "SHOULD NOT send a message based on a 'mailto' URI without first disclosing and showing to the user the full message that will be sent (**including all header fields** that were specified by the 'mailto' URI), **fully decoded**, and asking the user for approval" [5].

## How it works

### The three properties, and why each one breaks

**Property 1 — rendered ≡ queued ≡ consumed.** `AwaitingPanel.tsx:92-97` states the entire security model of the surface in its own comment: the card shows the draft VERBATIM because Kenneth approves the exact text that gets queued. That equivalence is an *assertion*, not an enforced invariant. Unicode's bidirectional algorithm permits "the visual reordering of characters via control sequences," which is precisely a mechanism for making rendered text diverge from the underlying byte sequence (CVE-2021-42574, CVSS v3.1 8.3 HIGH, `AV:N/AC:H/PR:N/UI:R/S:C/C:H/I:H/A:H`, published 2021-11-01) [6]. Boucher and Anderson's finding at USENIX Security 2023 is stated in exactly the terms that matter here — the attack produces "vulnerabilities that cannot be perceived directly by human code reviewers" [7]. Swap "code reviewers" for "Kenneth approving an outbound message" and the claim transfers without modification: **the reviewer is the control, and the control is defeated by the input under review.**

The Unicode Consortium's own position (UTS #55, rev. 5, 2024-01-29) is notably *not* "ban these characters" — it recommends implementations "allow for the insertion of directional formatting characters" but "provide tools that automatically remove spurious directional formatting characters," and separately "provide an option to make visible any default ignorable code points" [8]. That's the right shape for an editor. It is the wrong shape for an approval card, because an approval card has no "the user will spot it" fallback — the whole point is that the user *is* the last check. For a review surface, strip at the parser's single choke point (`clean()`, `network-parse.mjs:72-75`) so that every entry point inherits it and render/queue/consume cannot diverge.

**Property 2 — the approval covers the whole action, not just the payload.** This is the load-bearing failure and it is a *shape* problem, not a bug. The current entry (`network.ts:267-275`) is:

```ts
export interface QueueEntry { ts; slug; channel; subject; body; source: "ui" }
```

There is no `to`. So the consumer must resolve a recipient itself, and the only place one exists is the same agent-written markdown. Concretely, from `chris-droussiotis.md:71-73`, verbatim:

> **Channel:** Seton Hall email via the campus directory (his profile lists Jubilee Hall and 908-930-4725). **Do not guess an address** — pull it from the directory. LinkedIn is the fallback, not the default; he is faculty.

That entire paragraph is captured as `channelNote` (`network-parse.mjs:391`). Look at what it actually is: **a natural-language instruction to a downstream actor, sitting in a data field, telling it how to resolve a recipient.** Today it is benign and Kenneth-aligned. Its *shape* is attacker-reachable — the same field written from a target-controlled bio carries a hostile instruction with an identical structure, and the approval card gives Kenneth no way to distinguish them. This is CWE-807 (Reliance on Untrusted Inputs in a Security Decision): "the product uses a protection mechanism that relies on the existence or values of an input, but the input can be modified by an untrusted actor in a way that bypasses the protection mechanism" [9]. And the consumer that acts on it is CWE-441, a confused deputy — "an attacker misuses the authority of one victim… to use that victim's legitimate (restricted) capabilities to target another victim" [10]. The authority being misused is Kenneth's logged-in Gmail session.

There is a second, subtler instance of the same shape that the audit did not name. `classifyChannel` (`network-parse.mjs:293-300`) decides which lane a draft goes down:

```js
const hay = `${channelText} ${heading}`.toLowerCase();
if (/\bemail\b|\bsubject\b/.test(hay)) return "email";
if (/linkedin/.test(hay)) return "linkedin";
```

`channelText` is the whole multi-line Channel paragraph (`:344-358`) — free prose. So the lane selector is a substring race over attacker-authorable natural language, and **the precedence is backwards for safety**: `email` — the lane that gets automated into a live credentialed browser — is tested *first* and wins every tie. The Droussiotis paragraph literally says "LinkedIn is the fallback, not the default" and still classifies as `email`, correctly here but for the wrong reason. A bio containing the word "subject" anywhere in a channel note routes to the automatable lane. When ordered choice runs over untrusted text, the safe branch must be last-resort, not first-match.

**Property 3 — no model in the consumer.** Beurer-Kellner et al. state the design principle exactly: "Once an LLM agent has ingested untrusted input, it must be constrained so that it is *impossible* for that input to trigger any consequential actions" [1]. Their first and strongest pattern is the **Action-Selector**: "the agent acts merely as an action *selector*, which translates incoming requests… to one or more predefined tool calls" — with no feedback of untrusted output back into the agent. CaMeL makes the same move at a lower level: it "explicitly extracts the control and data flows from the (trusted) query; therefore, the untrusted data retrieved by the LLM can never impact the program flow," plus capability-based access control at tool-call time [2]. The essential insight both share, and the reason this is "by data design, not by prompt": **security is placed in the layer around the model, so that it holds even when the model is fully compromised.**

For the `/network` consumer the strongest form of this is available for free — the consumer needs no intelligence at all. It reads a JSONL line, validates it against a schema, and drives a browser. Put no model in it and it has no prompt-injection surface, full stop. The moment someone adds "just a small LLM to figure out the right address," Property 3 is gone and Properties 1 and 2 stop mattering.

### Why the human-approval step is not a substitute

OWASP is explicit on both sides. LLM01:2025 lists "Require human approval — Implement human-in-the-loop controls for privileged operations" as one of *seven* mitigations, alongside "Enforce privilege control — provide the application with its own API tokens for extensible functionality, and **handle these functions in code rather than providing them to the model**" and "Segregate external content — separate and clearly denote untrusted content"; and it concedes that given the stochastic nature of these models, "it is unclear if there are fool-proof methods of prevention for prompt injection" [3]. LLM06:2025 (Excessive Agency) places "Require user approval" sixth of eight, next to "Avoid open-ended extensions" (prefer granular functions over "run a shell command, fetch a URL") and "Complete mediation — validate all downstream requests against security policies" [4]. In both documents human approval is a *layer*, never the boundary. That is exactly the JARVIS failure mode being corrected here: the cockpit card is currently carrying the full weight of the boundary.

### The recipient field is list-typed — "add a `to`" is not enough

The precedent consumer already exists. `browser-use-agent/cdp_draft.py:11`:

```python
qs=urllib.parse.urlencode({'view':'cm','fs':'1','tf':'1','to':e['to'],'su':e['subject'],'body':e['body']+SIG})
return "https://mail.google.com/mail/u/0/?"+qs
```

It reads entries from a JSON file, pulls `e['to']`, and drives a Gmail compose deeplink over CDP. **This is the file that will be copy-pasted to build the `/network` consumer.** Two things follow.

First, `urlencode` correctly prevents parameter-injection into the URL (a `&cc=` in the body becomes `%26cc%3D`), so that class is closed *as long as nobody ever builds the URL by string concatenation*. Second, and load-bearing: under RFC 6068 the `to` component is **not one address**. Its ABNF is `to = addr-spec *("," addr-spec)` [5] — a comma-delimited list. So a `to` field holding `"prof@shu.edu,exfil@attacker.example"` is one URL parameter and, under mailto semantics, two recipients. Adding a `to:` to the schema therefore does not close the hole by itself; the field must be validated as **exactly one addr-spec** — no comma, semicolon, CR, LF, angle bracket, or whitespace — and sourced from a registry the agents cannot write. (Whether Gmail's compose deeplink specifically honors the comma-list is `(inference)` from mailto conventions; the validator should be written as if it does, and the behavior confirmed with one live test.)

### The credential leg is real, and Chrome 136 bounded it rather than removed it

The consumer runs against CDP on `127.0.0.1:9222`. CDP has no authentication — anything that can open a socket to that port has full control of the browser, including cookie read. Google's own framing when they hardened this in Chrome 136 (post dated 2025-03-17): "Since App-Bound Encryption was enabled we've seen an increase in attackers using Chrome Remote Debugging to extract cookies," and the fix was to refuse `--remote-debugging-port` against the default data directory, because "a non-standard data directory uses a different encryption key meaning Chrome's data is now protected from attackers" [11]. Kenneth's harness complies — `browser_harness/daemon.py:148` instructs launching with a dedicated `--user-data-dir`, and profiles live under `browser-use-agent/profiles/<slug>`. That is the right posture, and it means the blast radius is *not* Kenneth's everyday Chrome. But `PROFILES.md` states each profile is "a Chrome `user_data_dir` … holding **ALL site logins (Gmail, LinkedIn, Canva, ...)** for one identity," with both identities (`kenneth-lionel73`, `kdjzck-l`) accessible to every agent. So the credential leg of the trifecta is Gmail **plus LinkedIn plus Canva**, under one unauthenticated loopback port — not Gmail alone.

## How this applies to Kenneth's stack

**This is the gate on writing the `/network` CDP consumer. Write the contract into code first; the consumer is a two-hour job after that and an unfixable retrofit before it.** Concretely, four changes, in this order:

**1. Make the queue entry a complete, value-typed, integrity-bound record.** Replace `QueueEntry` (`lib/network.ts:267-275`) with:

```ts
export interface QueueEntry {
  v: 1;
  ts: string;
  action: "gmail_draft";            // closed vocabulary, never derived from content
  channel: "email";                 // literal; anything else is not queueable
  to: string | null;                // ONE addr-spec, or null. Never from markdown.
  to_source: "registry" | "kenneth-typed" | null;
  subject: string;                  // opaque paste-bytes
  body: string;                     // opaque paste-bytes
  body_sha256: string;              // hash of the EXACT bytes the card rendered
  subject_sha256: string;
  provenance: { slug: string; draft_index: number; source_url: string | null;
                parsed_from: string; contact_sha256: string };
  send: false;                      // the consumer drafts; it never sends
  source: "ui";
}
```

The `*_sha256` fields are the piece to add beyond Ultron's list, and they matter for the polarity reason from the fail-closed brief: stripping Unicode controls is a *denylist* over an evolving character repertoire, and a denylist over an unbounded space fails open on the next member. A hash computed at render time and re-verified before paste is a *positive assertion* — it holds even if the strip misses something, and it costs four lines. Same lesson, different surface.

**2. Recipients come from a registry the agents cannot write.** Add `areas/network/recipients.json`, human-maintained, gitignored from agent write paths, mapping `slug → one addr-spec`. The queue append looks the slug up there; a miss yields `to: null` and the consumer opens an empty compose for Kenneth to type into. **No code path may ever read a recipient out of `channelNote`, `body`, or any contact markdown.** Validate on write and again on read: `^[^\s,;<>@]+@[^\s,;<>@]+\.[^\s,;<>@]+$`, length-capped, no CR/LF. This is the "handle these functions in code rather than providing them to the model" instruction from OWASP LLM01 [3], made concrete.

**3. Flip `classifyChannel` to allowlist polarity with the safe branch winning.** Today `email` is tested first over free prose. Invert it: return `email` **only** when the channel paragraph matches a narrow positive pattern *and* nothing in it matches `linkedin|dm|twitter|call|phone|in person`; otherwise return the non-automatable lane. Then have the consumer re-validate `channel === "email"` independently and hard-refuse everything else — complete mediation, per OWASP LLM06 [4]. Ambiguity must resolve to the manual lane, never to the credentialed one.

**4. Strip Cf/Cc/bidi at `clean()` and hash after.** Ultron's one-liner (`/[\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF]/g`) applied at `network-parse.mjs:72-75` so every parser entry point inherits it. Order matters: strip, then render, then hash the stripped bytes. If you hash before stripping you have merely moved the divergence.

**And one standing rule for the consumer itself: it contains no LLM.** Not for address resolution, not for "handling edge cases," not for formatting. It is a schema validator plus a CDP driver — the Action-Selector pattern in its purest form [1]. Write that in a comment at the top of the file the way `recordDecision`'s doc comment already carries the body-derivation invariant, because that comment is what will stop the future refactor.

**Where else this bites right now.** `cdp_draft.py` is already in production for **Auctus** — `areas/auctus/cruise/2026-07-17-verified-named-appointment-drafts/emails.json`, real client outreach, `e['to']` straight into a compose URL. That file's `to` values came from a verified-named-appointment pass, so they are human-checked today, but the *pipeline* has no validator between the JSON and Gmail. Same contract applies: one addr-spec, schema-validated, no model in the loop, drafts only. **Alt. Ego** inherits this the day Brotherhood ships anything that turns user- or web-sourced text into an outbound action (invites, notifications, referrals) — the same three properties, with Supabase RLS as the parameter registry instead of a JSON file. And it is the standing template for the `hermes-mail` triage path, where the untrusted content is inbound email itself.

**The one-line rule to keep:** *untrusted content may be payload, never parameter — and the queue entry must carry every parameter, hashed, at approval time.*

## How this connects to the wiki

- **Strengthens:** `[[jarvis]]` — adds the HITL-queue trust contract to the JARVIS agent-security model alongside the MCP isolation regime; this is the fourth surface in the same family after the reel-factory P0, the Vercel MCP gate, and the network cockpit.
- **Strengthens:** `[[2026-07-31-fail-closed-gates-over-llm-written-data]]` — same polarity lesson at a different layer. That brief's finding (require an affirmative clearance in a closed vocabulary, don't widen a denylist) is exactly why `body_sha256` beats a Unicode strip and why `classifyChannel` must default to the manual lane.
- **Strengthens:** `[[2026-07-30-shape-validation-at-trust-boundaries]]` — the queue entry is the canonical case for strict schema validation at a write boundary; a `QueueEntry` without `to` is a shape that is *valid and dangerous*, which is the same class as `JSON.parse` succeeding on the wrong shape.
- **Strengthens:** `[[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]]` — that brief broke the trifecta at the *identity* layer (scope the grant). This one breaks it at the *data* layer (the untrusted content never becomes a parameter). Together they are the two available levers; the session-isolation lever (C3) is the third.
- **Strengthens:** `[[2026-06-22-ssrf-confused-deputy-llm-browser-agents]]` — CWE-441 recurring on the same browser-agent surface, with the target being a mail recipient instead of a URL. The lesson transfers exactly: the app-layer check is the weak layer; the strong layer is that the dangerous parameter is never attacker-reachable.
- **Strengthens:** `[[2026-05-27-prompt-injection-tool-use-authorization]]` — its top finding (enforce authorization in deterministic code outside the model) is what "no LLM in the consumer" instantiates.
- **Strengthens:** `[[auctus-systems-and-ops]]` — `cdp_draft.py` is live on the cruise appointment-draft path; the same validator applies.
- **New page worth writing:** `[[lethal-trifecta]]` — still does not exist (`pages/concepts/` has 100 pages, zero named for it), and it is now referenced by four security findings and three Vision briefs. This is the highest-value missing hub in the security web.
- **New page worth writing:** `[[human-in-the-loop-trust-contract]]` — the three properties, the payload-vs-parameter rule, and the schema. This is the reusable artifact; the audit and this brief are its two sources.
- **New page worth writing:** `[[unicode-security-in-human-review]]` — Trojan Source / CVE-2021-42574 / UTS #55, and the general claim that a review control the reviewed input can silently defeat is not a control. This is Ultron's fourth queued Vision topic and it deserves its own page rather than a section here.
- **New page worth writing:** `[[action-selector-pattern]]` — the six design patterns from [1], with the JARVIS mapping (which agents are already Action-Selectors, which are Plan-Then-Execute, which are unconstrained).

## Where we're uncertain

- **Gmail's compose deeplink comma semantics.** RFC 6068's `to = addr-spec *("," addr-spec)` [5] is settled. Whether Gmail's `?view=cm&to=` specifically splits on commas is `(inference)` from mailto convention — I did not test it live. It does not change the fix (validate to exactly one addr-spec regardless), but do not quote it as a demonstrated exploit path until tested.
- **NIST AI 100-2e2025** (*Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations*, March 2025) is the obvious fourth authority on indirect prompt injection. I could not extract its body text — the PDF did not render through fetch. Not cited, and no claim here rests on it. Worth a manual read.
- **CVE-2021-42574 is marked DISPUTED on NVD** [6], with the Unicode Consortium framing bidi reordering as an inherent property of the bidi algorithm rather than a specification flaw. That dispute is about *whose bug it is*, not about whether the divergence occurs — the Trojan Source paper's mechanism [7] is uncontested. Don't cite the CVE as if the mechanism were disputed.
- **UTS #55 is a source-code standard**, not a review-UI standard. I am transferring its recommendations by analogy; it does not speak to approval queues. Flagged as reasoning-by-analogy, though the underlying claim (rendered ≠ encoded) is identical.
- **Whether the `/network` consumer will actually reuse `cdp_draft.py`.** I read the file and the shape matches; nothing in the repo commits to it. The contract is worth writing either way.
- **Version rot.** OWASP LLM Top 10 read at the 2025 revision; the design-patterns paper at arXiv v2 (June 2025); UTS #55 at rev. 5 (2024-01-29); Chrome behavior as of the 136 change (March 2025) — `daemon.py:172` already references a Chrome 147+ change to `/json/*` discovery, so this surface is still moving.

## If Kenneth wants to push further

1. **Write `[[lethal-trifecta]]` and `[[human-in-the-loop-trust-contract]]` as concept pages, then have Ultron re-audit the `/network` surface against the contract rather than against a finding list.** The audit-per-surface model produces fix lists; a written contract produces a *gate* that every future outbound surface (Alt. Ego notifications, Auctus outbound, hermes-mail) is measured against. That converts two briefs into a standing control.
2. **A dossier on the six design patterns from [1], mapped onto the JARVIS fleet.** Which of the 32 agents are already Action-Selectors, which are Plan-Then-Execute, which are unconstrained loops with tools — and specifically whether the `bin/loops` harness and the goal-runner can be re-expressed as Plan-Then-Execute (plan fixed before untrusted ingestion) without losing capability. That is the single highest-leverage structural question in the fleet, and it is answerable from the paper's taxonomy plus the agent files.

## Sources

Accessed 2026-08-02. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / peer-reviewed paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Beurer-Kellner et al., "Design Patterns for Securing LLM Agents against Prompt Injections."** arXiv:2506.08837 (v2, June 2025). https://arxiv.org/html/2506.08837v2 — the core principle ("once an LLM agent has ingested untrusted input, it must be constrained so that it is *impossible* for that input to trigger any consequential actions") and the six patterns: Action-Selector, Plan-Then-Execute, LLM Map-Reduce, Dual LLM, Code-Then-Execute, Context-Minimization. Tier: **primary**.
2. **Debenedetti, Shumailov, Fan, Hayes, Carlini, Fabian, Kern, Shi, Terzis, Tramèr — "Defeating Prompt Injections by Design" (CaMeL).** arXiv:2503.18813 (March 2025, rev. June 2025). https://arxiv.org/abs/2503.18813 — protective system layer around the LLM; control and data flows extracted from the trusted query so "the untrusted data retrieved by the LLM can never impact the program flow"; capability-based egress control. Tier: **primary**.
3. **OWASP Top 10 for LLM Applications — LLM01:2025 Prompt Injection.** https://genai.owasp.org/llmrisk/llm01-prompt-injection/ — the seven mitigations, including "Enforce privilege control… handle these functions in code rather than providing them to the model," "Require human approval," "Segregate external content"; and the concession that "it is unclear if there are fool-proof methods of prevention." Tier: **primary**.
4. **OWASP Top 10 for LLM Applications — LLM06:2025 Excessive Agency.** https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ — excessive functionality / permissions / autonomy; "Avoid open-ended extensions"; "Require user approval… for high-impact actions"; "Complete mediation." Tier: **primary**.
5. **RFC 6068 — The 'mailto' URI Scheme (IETF, 2010).** https://www.rfc-editor.org/rfc/rfc6068.html — `to = addr-spec *("," addr-spec)`; Security Considerations: a client "SHOULD NOT send a message based on a 'mailto' URI without first disclosing and showing to the user the full message that will be sent (including all header fields…), fully decoded, and asking the user for approval." Tier: **primary**.
6. **NVD — CVE-2021-42574.** https://nvd.nist.gov/vuln/detail/CVE-2021-42574 — bidi algorithm "permits the visual reordering of characters via control sequences"; CVSS v3.1 8.3 HIGH; CWE-94; published 2021-11-01, last modified 2026-06-17; status DISPUTED (Unicode Consortium framing). Tier: **primary**.
7. **Boucher & Anderson, "Trojan Source: Invisible Vulnerabilities."** 32nd USENIX Security Symposium (2023); arXiv:2111.00169. https://arxiv.org/abs/2111.00169 — source encoded so it "appears different to a compiler and to the human eye," producing "vulnerabilities that cannot be perceived directly by human code reviewers"; recommends definitive compiler-level defenses with editor/repo/pipeline controls as interim. Tier: **primary**.
8. **Unicode Technical Standard #55 — Unicode Source Code Handling, rev. 5 (2024-01-29).** https://www.unicode.org/reports/tr55/ — do not prohibit directional formatting characters; provide tools that automatically remove spurious ones; provide an option to make Default_Ignorable_Code_Point characters visible. (UTR #36 is stabilized and unmaintained since 2014; superseded here.) Tier: **primary**.
9. **CWE-807 — Reliance on Untrusted Inputs in a Security Decision.** https://cwe.mitre.org/data/definitions/807.html — protection mechanism relying on an input an untrusted actor can modify; mitigation is to keep security-decision state where the untrusted actor cannot reach it. Tier: **primary**.
10. **CWE-441 — Unintended Proxy or Intermediary ('Confused Deputy').** https://cwe.mitre.org/data/definitions/441.html — "an attacker misuses the authority of one victim… to target another victim"; the proxy must not drop the identity of the transaction's initiator. Tier: **primary**.
11. **Chrome for Developers — "Changes to remote debugging switches to improve security" (2025-03-17, Chrome 136).** https://developer.chrome.com/blog/remote-debugging-port — "Since App-Bound Encryption was enabled we've seen an increase in attackers using Chrome Remote Debugging to extract cookies"; `--remote-debugging-port`/`--remote-debugging-pipe` no longer honored against the default data directory; "a non-standard data directory uses a different encryption key." Tier: **primary** (vendor security doc).
12. **Ultron — `/network` cockpit security audit, 2026-07-29.** `JARVIS/wiki/raw/agents/ultron/2026-07-29-network-cockpit.md` — P2-1 (no recipient, no provenance), P2-3 (bidi survives the parser), P1-1 (gate fails open on type), P2-4 (present ≠ resolved), and the verified-clean baseline (body derived server-side, `note` never reaches the queue, JSONL line-forging closed). Tier: **primary** (code-verified internal audit).
13. **JARVIS source, read line-level 2026-08-02.** `jarvis-ui/apps/web/lib/network.ts:267-275, 493-545`; `lib/network-parse.mjs:72-75, 293-300, 335-400`; `areas/network/contacts/chris-droussiotis.md:71-73`; `browser-use-agent/cdp_draft.py:11`; `browser-use-agent/PROFILES.md`; `browser_harness/daemon.py:148, 172`. Tier: **primary**.
14. **Simon Willison — "The lethal trifecta for AI agents."** https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ — private data + untrusted content + external communication; break at least one leg. Orientation framing only; the load-bearing claims here rest on [1]–[11]. Tier: **trade**.

### Triangulation notes

- **"A human-review control is defeated by Unicode format characters"**: triangulated across the NVD entry [6], the peer-reviewed Trojan Source paper [7], and UTS #55's own recommendation to provide removal tooling and visibility options [8]. They converge on the mechanism (rendered ≠ encoded) and diverge only on attribution — NVD lists the CVE as DISPUTED because Unicode considers reordering inherent to the bidi algorithm rather than a spec defect. That dispute does not weaken the operational claim. Ultron independently reproduced the survival of `U+202E`, `U+202C`, `U+200B` through `parseContact` on this exact parser [12].
- **"Security must live in the layer around the model, not in the model"**: converges across the design-patterns paper's impossibility framing [1], CaMeL's explicit control/data-flow extraction with security "even when underlying models are susceptible to attacks" [2], OWASP LLM01's "handle these functions in code rather than providing them to the model" plus its no-fool-proof-prevention concession [3], and OWASP LLM06's complete-mediation requirement [4]. Four independent sources, no disagreement — this is settled consensus, not a live debate.
- **"Human approval is a layer, not the boundary"**: [3] ranks it 5th of 7, [4] ranks it 6th of 8, and [5] specifies what an approval step must *show* for it to count at all (full message, all header fields, fully decoded). The three agree that unqualified "a human approves it" is not a control; [5] is the only one that states the sufficiency conditions, which is why it anchors the contract.
- **"The recipient field is list-typed"**: single-source on the ABNF [5], but the ABNF is normative and unambiguous. The extension to Gmail's compose deeplink is flagged `(inference)` above and is not load-bearing for the fix.
