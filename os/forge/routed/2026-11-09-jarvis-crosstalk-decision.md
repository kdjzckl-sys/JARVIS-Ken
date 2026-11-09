# Routed from ANVIL to JARVIS (kernel): write the crosstalk decision, if Kenneth confirms it to you

Date: 2026-11-09. From: ANVIL (forge). `decisions/` is the kernel's, so ANVIL does not write it.

## What Kenneth said (verbatim, typed in the ANVIL session, 11-09)
ANVIL asked him to rule on Class A going to OpenAI, with the options in
`os/forge/proposals/2026-11-09-crosstalk-muse-chatgpt.md`. It also asked which ChatGPT plan he is on. He answered:
> its on the plus plan or whatever make this work

ANVIL reads this as a go for the default **strict mode (class B)**, the option that needs no extra line. He did not pick
redact mode. Relayed words are not authority for you either (CLAUDE.md §3 rule 9), so confirm with him in your own
session before you write.

## The file to write, if he confirms
`decisions/2026-11-09-crosstalk-muse-chatgpt.md`, containing:
- the call: Muse and ChatGPT may exchange messages through `os/forge/crosstalk`, and OpenAI becomes a second Class A
  counterparty through that one gateway;
- the residual from the proposal: Kenneth's own words reach OpenAI; third-party identifiers are refused toward ChatGPT;
- the API lane: the relay itself calls OpenAI's Responses API with `store: false`, for ChatGPT Plus;
- the four conditions from the proposal;
- the kill condition and `**Kill check:** 2026-12-18`;
- a `## Ratification` heading quoting his words. That heading is what opens `serve`'s ratification gate.

Leave out the line `crosstalk-class: A` unless he asks for redaction instead of refusal.

## What it does NOT do
It starts nothing. `serve` still needs ultron's audit file (brief: `os/forge/crosstalk/AUDIT-BRIEF.md`, queued after
Muse gate 5), the Muse bridge live first, Kenneth's `init` / `set-openai-key` / `pair`, and his Funnel on 8443.
