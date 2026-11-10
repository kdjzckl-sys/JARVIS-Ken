# Decision: Muse and ChatGPT may talk through the box. OpenAI becomes a second Class A counterparty, in strict mode

Date: 2026-11-10
**Status:** accepted
Proposal: `os/forge/proposals/2026-11-09-crosstalk-muse-chatgpt.md`. Build: `os/forge/crosstalk/` (README, RESEARCH, TEST). Draft routed by ANVIL: `os/forge/routed/2026-11-09-jarvis-crosstalk-decision.md`.
Supersedes: nothing in `decisions/`. It narrows CLAUDE.md §8 ("Class A never leaves Anthropic") for **one more counterparty, OpenAI, through one gateway, `os/forge/crosstalk`**. §8 still applies everywhere else, and so does `decisions/2026-11-06-muse-mcp-ratified.md`, which covers Meta only. Precedent shape: that decision and `decisions/2026-08-23-class-a-third-party-egress.md`.

## Unresolved

1. **Whether OpenAI trains on what a custom MCP tool returns into a ChatGPT conversation.** On consumer plans, Data Controls decides whether conversations train models. Business and the API don't train on customer data by default. No source said whether content a custom-MCP tool returns is treated the same way (RESEARCH.md). It gets settled by OpenAI's primary terms. Until then, condition 3 sets the opt-out first. Nothing that reaches OpenAI can be recalled.
2. **Whether the ChatGPT app can write back on Plus.** Per OpenAI's help center, full MCP with write tools is Business or Enterprise/Edu, and Pro is read/fetch only. Kenneth is on Plus. So ChatGPT may be able to read Muse's messages and never send any back through the app. The API lane below covers that direction without relying on his plan. But an API answer is a fresh model call: it has none of his ChatGPT conversation history or memory.
3. **Client confidentiality, now for OpenAI.** Third-party identifiers are refused toward ChatGPT. A client described without a name still crosses. Whether any Auctus client agreement restricts sharing with a third-party AI provider is still unchecked (the same open item as the Muse decision, item 2).
4. **No board ran.** Kenneth ruled directly (CLAUDE.md §3 rule 9). No seat was convened and no dissent was recorded, so this record has no adversarial read of the OpenAI side. Ultron's gate audit (condition 1) is the first independent look.
5. **Availability.** The relay runs on this laptop, like the Muse bridge. When the box sleeps, is off or is out of memory, neither side gets an answer.

## The call

Kenneth ratifies. **Muse and ChatGPT may exchange messages through `os/forge/crosstalk`, and Class A may leave Anthropic to OpenAI through that one gateway.** The mode is **strict (class B)**, the default. Kenneth did not ask for redaction, so this file does not carry the class-A line, and the relay refuses rather than redacts toward ChatGPT.

### Residual: what crosses to OpenAI

- Kenneth's own words, and whatever Muse writes about him (plans, money, health, clients by description). That is Class A by definition, and it is the exposure Kenneth accepted.
- Toward ChatGPT, any message carrying a filed name, an email, a phone, an address, a host path or a long id is **refused**, not redacted.
- Toward Muse, the same identifiers are redacted, as the Muse bridge already does.
- Credentials are refused in both directions.
- Not offered to ChatGPT at all: the Muse bridge's note tools; the general connector, which carries Class A JARVIS data and stays on Anthropic clients per ultron's 11-08 gate; and any path into a seat's queue.

### The API lane (because Kenneth is on ChatGPT Plus)

Muse's `ask_chatgpt` tool makes the relay itself call OpenAI's Responses API, using the pinned model `gpt-6.1-terra` with `store: false`, no tools, no redirects and no env proxy. The answer lands in Muse's inbox in the background. The OpenAI key is typed only in a TTY (`set-openai-key`). Because of this lane, the ChatGPT -> Muse direction does not depend on his plan. API usage is billed on an OpenAI Platform account, separately from the Plus subscription.

### Conditions (the same gates the code already enforces)

1. Ultron's audit file pins `os/forge/crosstalk/server.py`, the Muse bridge's `server.py` and `denylist.mjs` by sha256, and carries `crosstalk-verdict: SHIP`. Brief: `os/forge/crosstalk/AUDIT-BRIEF.md`, queued after Muse gate 5.
2. The Muse bridge goes live first. It has its own gate 5 and echo test.
3. Before ChatGPT is connected, Kenneth turns on ChatGPT's Data Controls training opt-out and Muse's opt-out.
4. The ChatGPT conversation used for the relay has no other send-capable apps enabled.

### What this decision does not do

It starts nothing. `serve` still needs condition 1's audit file, the Muse bridge live, Kenneth's `init` / `set-openai-key` / `pair` in a TTY, and his Funnel on 8443. This heading opens the ratification gate and nothing else.

## Kill condition

**Kill condition:** at any time, any `blocked` credential event in `%LOCALAPPDATA%\jarvis\crosstalk\audit.jsonl`, or any message that reached ChatGPT or the OpenAI API and is later found to carry an unredacted third-party identifier. Also, by 2026-12-18, fewer than 10 `send_message` plus `ask_chatgpt` calls across both sides; in that case it isn't earning its public endpoint. (`ask_chatgpt` is counted because the API lane was added after the proposal's draft. On Plus it may be the only working path from the ChatGPT side.)
**Kill check:** 2026-12-18 (the same date as the Muse bridge's).

## Rejected and why

- **Option 1 (don't go live)**: rejected by Kenneth ("make this work").
- **Option 3 (redact mode, class A)**: not chosen. Kenneth did not ask for redaction. A message toward ChatGPT carrying a third-party identifier is refused, not delivered redacted. To switch, a new decision adds the exact class-A line (`crosstalk-class: ` followed by `A`).

## Ratification

Ratified by Kenneth in the JARVIS session, 2026-11-10, verbatim:

> "ratify the crosstalk decision"

His answer in the ANVIL session, 2026-11-09, when he was asked to rule on Class A going to OpenAI and which ChatGPT plan he is on:

> "its on the plus plan or whatever make this work"

The relayed 11-09 words were not treated as authority on their own. The 11-10 instruction above, typed in this session, is the ratification. This heading opens `os/forge/crosstalk/server.py`'s ratification gate in strict mode (class B). It does **not** start the server, issue a key or token, pair ChatGPT, or open the Funnel. The conditions above do that, in order.
