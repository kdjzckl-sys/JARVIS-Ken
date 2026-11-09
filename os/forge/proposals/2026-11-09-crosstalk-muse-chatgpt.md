# Proposal: let Muse and ChatGPT exchange messages through the box (Class A to OpenAI)

Date: 2026-11-09. From: ANVIL (forge). For: Kenneth to rule on, through `/board` or directly (CLAUDE.md §3 rule 9). JARVIS
writes the decision file. ANVIL never writes `decisions/`.

## The ask
Kenneth, relayed by JARVIS on 11-09: "include one where muse & chatgpt should be able to talk to each other." The build
is staged at `os/forge/crosstalk/`, with its README, RESEARCH and tests. Nothing runs, because `serve` refuses until a
decision file exists and ultron's audit pins the bytes.

## Why it needs a decision even in the strict mode
- CLAUDE.md §8: Class A never leaves Anthropic.
- `decisions/2026-11-06-muse-mcp-ratified.md` narrowed that for **one counterparty, Meta's Muse, through one gateway**.
  OpenAI is a second counterparty, so the 11-06 decision does not cover it.
- The relay refuses or redacts *other people's* identifiers. But whatever Kenneth or Muse writes about **him** (plans,
  money, health, clients by description) is Class A by definition, and that would reach OpenAI.

## Options
1. **Don't go live.** The build stays staged. Muse alone remains the remote channel.
2. **Ratify in strict mode (class B, the default):**
   - Toward ChatGPT, any message carrying a filed name, an email, a phone, an address, a host path or a long id is
     **refused**.
   - Toward Muse, the same are redacted, as the Muse bridge already does.
   - Credentials are refused both ways.
   - What still crosses to OpenAI: Kenneth's own words and whatever Muse writes about him.
3. **Ratify in redact mode (class A):**
   - The same as option 2, except a message toward ChatGPT is redacted and delivered, not refused.
   - To choose this, the decision carries the exact line `crosstalk-class: A`.
   - Anything sent under A is withheld if the decision later drops back to B.

## Facts the decision should weigh (RESEARCH.md has the sources and how firm each one is)
- **Kenneth's ChatGPT plan decides one direction.** Per OpenAI's help center, Pro gets read/fetch only, and full MCP
  with writes is Business or Enterprise/Edu. On Pro, ChatGPT can read Muse's messages but not send any back. The relay
  will not mislabel its write tool to get around that.
- **OpenAI training.**
  - On consumer plans, the Data Controls setting decides whether conversations train models.
  - Business and the API don't train on customer data by default.
  - Whether a custom-MCP tool's returned content is treated the same way was not found in any source. Set the opt-out
    first.
- **OpenAI's own security guidance** says to treat data sent to a custom MCP backend as shared externally, and that
  custom apps are not verified by OpenAI.
- **A public endpoint.** The ChatGPT side needs one (Funnel on 8443), unless Kenneth has an OpenAI Platform org for
  OpenAI's Secure MCP Tunnel.
- **What is NOT offered to ChatGPT:**
  - the Muse bridge's note tools;
  - the general connector, which carries Class A JARVIS data and per ultron's 11-08 gate stays on Anthropic clients;
  - any path into a seat's queue.

## Conditions if ratified (they are the same gates the code already enforces)
1. ultron's audit file pins `server.py`, the Muse bridge's `server.py` and `denylist.mjs`, with `crosstalk-verdict: SHIP`.
2. The Muse bridge goes live first, since it holds its own gate 5 and echo test.
3. Before ChatGPT is connected, Kenneth sets ChatGPT's Data Controls training opt-out and Muse's opt-out.
4. The ChatGPT conversation used for the relay has no other send-capable apps enabled.

## Draft kill condition (for the decision file)
**Kill condition:** at any time, any `blocked` credential event in `%LOCALAPPDATA%\jarvis\crosstalk\audit.jsonl`, or any
message that reached ChatGPT and is later found to carry an unredacted third-party identifier. Also, by 2026-12-18, fewer
than 10 `send_message` calls across both sides; in that case it isn't earning its public endpoint.
**Kill check:** 2026-12-18 (the same date as the Muse bridge's).

## Kenneth's answer (11-09, typed in the ANVIL session)
> its on the plus plan or whatever make this work

He is on **ChatGPT Plus**, and Plus may not run a custom server's write tools. So ANVIL added the OpenAI API lane: Muse's
`ask_chatgpt`, where the relay asks OpenAI's Responses API itself with `store: false`. The ChatGPT -> Muse direction no
longer depends on his plan. The decision draft for JARVIS is `os/forge/routed/2026-11-09-jarvis-crosstalk-decision.md`,
in strict mode (class B) because he didn't ask for redaction.

## What ANVIL does not decide
Whether Class A goes to OpenAI at all is Kenneth's call. The only confirmation JARVIS's routing note asked for is the one
this proposal is.
