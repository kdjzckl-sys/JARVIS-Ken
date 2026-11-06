# Decision: Muse becomes Kenneth's remote channel to JARVIS — Class A to Meta, ratified against the board's early dissent

Date: 2026-11-06
**Status:** accepted
Proposal: `os/forge/proposals/2026-11-04-muse-mcp-class-a-egress.md` (+ v2 addendum, `os/forge/muse-mcp/DESIGN-v2-channel.md`).
Supersedes: nothing in `decisions/`. Narrows CLAUDE.md §8 ("Class A never leaves Anthropic") for **one counterparty (Meta's Muse) through one gateway (`os/forge/muse-mcp`)**. §8 stands everywhere else. Precedent shape: `decisions/2026-08-23-class-a-third-party-egress.md`.

## Unresolved

1. **Whether Meta trains on what Muse fetches through a connector.** Meta's research blog says conversations and tool-call trajectories train new checkpoints, with some PII removed; training is on by default with an opt-out under Settings > Data controls (secondary: notis.ai, PCWorld). Meta's connector rules bind the *developer*, not Meta. Settled by: Meta's primary terms, or simply setting the opt-out. Nothing here is retroactive: what Muse receives can't be recalled.
2. **Client confidentiality.** Whether any Auctus client agreement or the client portal's terms restrict sharing client information with a third-party AI provider is unchecked. Kenneth accepted the exposure on his own judgment; a client's contract is the client's. Settled by: reading the signed client agreements before the first client proposal goes through Muse.
3. **Availability.** The gateway runs on this laptop. When the box sleeps, is off, or is out of memory (commit ran 86–95 % on 2026-11-06), nothing answers. Whether Muse holds and retries a task is unverified.
4. **The board ran 2 of 6 seats.** It was stopped at Kenneth's instruction after the Bear and the Adversary. Operator, Capital and both Domain seats never voted; no anonymized cross-read, debate or fresh-eyes pass ran. Structural diversity was thinner than BOARD.md §3 asks for, and this record says so.

## The call

Kenneth ratifies. Muse becomes his remote channel to JARVIS: it reads his notes, relays his tasks (dictated by voice, with the tone he wants), receives drafts of emails and client proposals for his review, and approves them. **Class A data, including client information, may leave Anthropic to Meta through this gateway.**

Kenneth, 2026-11-06, verbatim:

> "So I want to do this. I don't care if they all say says to do not proceed because so it runs through me. So let's say for drafting emails or something, it has to go through me because I'm the one looking at it. And one thing I can do through Moose that I can't do through my current system is I can voice record how I want it to and the tone I want it to do it in. And we take it a step further. I can tell it to do client proposals or whatever. I'm totally fine with that. I don't care if client A information is going out to Moose. I trust Moose. So figure out a way how we can make this work."

This supersedes one 2026-11-04 v2 design call, "nothing executes on Muse-borne words", in one respect only: a Muse-borne task may now trigger **internal drafting**. It still may not trigger any external action.

### Conditions — engineering, not policy: this is how "it goes through me" stays true

1. **Approve from Muse = stage, never send.** An approved email lands as a Gmail draft (the hermes-mail drafts-only rule is unchanged). An approved proposal lands as a document. Kenneth sends from his own inbox. A substituted approval then produces a wrong draft, not a wrong send.
2. **Fix before go-live.** These are ultron's findings, each checked by the Chair against the code on 2026-11-06:
   - `search_notes` matches the raw line before redaction (`os/forge/muse-mcp/server.py:341`), and a credential hit answers differently from no hit (`:445` vs `:348`). Match on filtered text, and give one uniform answer.
   - A public endpoint with no socket timeout or concurrency cap (`server.py:534`; the only timeout is a subprocess one at `:148`), and unbounded 401 audit writes. Add a timeout and a cap, and rate-limit the 401 audit.
   - The step-up code is spent against `"decide <approve|reject>"`, not the item (`os/forge/command-channel/src/command_channel/approvals.py:565`), and `decide_by_prefix` takes whatever hash it's sent (`:596-618`). Bind the step-up to the item's sha256 before any Muse approval can reach a lane that sends.
3. **Muse-borne text is untrusted data.** It is fenced (the `jarvis_voice.mail_sanitizer` pattern) and dispatched only to drafting lanes with no send verbs and no shell. Muse relays text it may have read anywhere; injection doesn't need Meta to be hostile.
4. **Muse reads drafts, not raw client files.** Drafting agents read client context on the box, and only the finished draft goes out. The v1 hard deny list (`areas/`, `os/`, contact/deal/crm/lead/prospect/client names) stays.
5. **Go-live order:** the fixes in 2, then an ultron audit file for `os/forge/muse-mcp` in `os/forge/audits/` with `server.py` + `scope.json` pinned by sha256, then the token (rotated every 30 days), then `serve`, then the Funnel.
6. **Tailscale node key expiry disabled before 2026-12-19** (admin console, Machines > this node > Disable key expiry; the CLI can't do it). Otherwise the bridge drops off on that date.

## Vote

| Seat | Position | Confidence |
|---|---|---|
| Bear (`berkshire`) | DO NOT PROCEED. Option 4, with option 3 left open | MEDIUM |
| Adversary (`ultron`) | DEFER. Option 2 only after the fixes; v2 `decide` as designed: DO NOT PROCEED | MEDIUM |
| Operator (`chairman`), Capital (`kenny`), Domain (`rolls`, `maybach`) | not seated. The board was stopped at Kenneth's instruction | — |

Kenneth overrode both seated positions.

## Protected dissent (verbatim, attributed)

**Bear — `berkshire`:**

> RESTATEMENT: Should Kenneth waive or narrow CLAUDE.md §8 so Meta's Muse, running in Meta's cloud, can read his Class A notes (v1) and act as his remote task and approval channel to JARVIS (v2), through a token-guarded gateway on this laptop exposed by Tailscale Funnel?
>
> POSITION: DO NOT PROCEED. Option 4 (decline, build stays inert), with Option 3 (public tools only) left open as the only lane that needs no rule change.
>
> CONFIDENCE: MEDIUM. The case against is built from Kenneth's own design doc and measured box state. It drops to LOW if Meta publishes a "no training on connector data" term, which is UNKNOWN today.
>
> EVIDENCE:
> - The bridge fails in the same way the path he already has fails. DESIGN-v2 §Availability says that when the box is asleep, off or on low battery, "nothing answers", and that Tailscale behaves the same way. Fact pack: RAM commit ran 86–95% all morning, and seats start dying at 93%. So it goes down exactly when he's away.
> - The cheaper path is already in hand, and v2 depends on it anyway. DESIGN-v2 says the residual (Muse showing item A while submitting B's hash) is closed only by "reading on the cockpit... over Tailscale... on his phone". For approvals, Muse adds a chat front end to a check he still has to do on Tailscale.
> - The only thing Muse adds is holding a task while the box is down, and that claim is unverified. The doc says Muse "can hold the task and retry" and gives no source.
> - No use has been named. The proposal says "What it is for: unknown."
> - Exposure that outlasts the value: Meta trains on tool-call trajectories (secondary source, Meta research blog). Training is on by default and deletion is "not a complete wipe" (secondary, PCWorld). The bearer token would sit in Meta's VM, which Meta can access (secondary). Notes already sent cannot be pulled back if the gateway is killed later.
> - Never-filed third-party names pass through as plain text (proposal: names appear in ~1 in 3 daily notes).
> - No ultron audit of os/forge/muse-mcp is on file. The 09-22 Muse 0-day is unverified against a primary source.
> - Separate dependency: the Tailscale node key expires 2026-12-19 and needs interactive re-auth (memory file), which would take the Funnel down too.
>
> CONDITIONS (only if Kenneth overrides):
> - Option 2 scope only. Leave v2 `decide` out until the NEW-1/NEW-2 items and the TOTP seed move to DPAPI are done.
> - An ultron audit file exists before `serve`.
> - Kenneth confirms Muse's training opt-out is set.
> - Disable key expiry on the node.
>
> FALSIFIER: My position changes if either of these turns up:
> - Meta's primary terms state that Meta does not train on connector-fetched data.
> - Kenneth logs 5 or more dated cases where he needed JARVIS away from the computer, the box was up, and the Tailscale cockpit could not serve the request.
>
> KILL CONDITION: If ratified, the board was wrong if, by 2026-12-04, audit.jsonl shows fewer than 5 `send_to_jarvis` calls made while cockpit :8080 was unreachable, or if any `tools/call` succeeded before a file for os/forge/muse-mcp existed in os/forge/audits/.

**Adversary — `ultron`:**

> [audit mode, Adversary seat, inline only, no files written]
>
> RESTATEMENT: Should Kenneth carve a Meta exception into §8 so Muse, running in Meta's cloud and holding a bearer token, can read his notes through a public tunnel (v1), and later queue tasks and approve staged sends with TOTP (v2)?
>
> POSITION: DEFER. Option 4 stays the standing state. Option 2 can go ahead only once the conditions below are met. v2 `decide` through Muse as designed: DO NOT PROCEED.
>
> CONFIDENCE: MEDIUM. The code findings are HIGH because I read the code. Every fact about Meta's side is secondary or UNKNOWN.
>
> EVIDENCE:
> - The guard runs on every content path (`server.py:441-442`). But the search is an oracle that gets around it. `search_notes` matches the query against raw text before redaction (`server.py:341`). Redacted phone numbers, emails and names can be rebuilt one character at a time from hit/no-hit answers. A credential is worse: a "blocked" reply versus "No results." (`:445` vs `:348`) leaks its prefix. At 30 calls/min (`:56`), a 10-digit phone takes about 100 calls, roughly 4 minutes.
> - The v2 approval binding breaks. The TOTP code is not tied to an item. `decide_by_prefix` (`approvals.py:596-620`) takes whatever hash Muse sends, and `list_pending` hands Muse every hash16 (`DESIGN-v2-channel.md:19`). One code Kenneth types, captured by Muse, approves any pending item. "Read it on the cockpit" doesn't close this, because the substitution happens after he reads.
> - Public exposure: `ThreadingHTTPServer` with no socket timeout (`:534`), unbounded 401 audit writes (`:489`), on a box already at 86-95% commit (FACTS). A slowloris attack can kill the box's agent sessions, not just the bridge.
> - The token would sit in Meta's VM (FACTS:39-41). A Muse account-token capture bug already happened once (09-22, secondary, unverified). The token is the only barrier in front of the URL.
> - Can't be undone: per Meta's research blog (secondary), tool-call trajectories train its models, on by default. Deletion doesn't fully wipe (PCWorld, secondary). Whether Meta trains on connector data: UNKNOWN. Anything delivered can't be recalled.
> - The same remote access already exists. The tailnet cockpit sends nothing to Meta (FACTS:48).
>
> CONDITIONS (for Option 2 only):
> 1. An Ultron audit returns SHIP, with server.py and scope.json pinned by sha256.
> 2. `search_notes` matches on filtered text and returns the same response whether or not a credential is present. Mutants prove both.
> 3. Socket timeout and a concurrency cap added; 401 auditing rate-limited.
> 4. Kenneth confirms the Muse training opt-out is OFF, with a screenshot on file, before the token is issued.
> 5. Token rotates every 30 days.
> 6. v2 approvals stay off until the TOTP code is derived over the full item sha256 (or confirmation happens on a surface Muse doesn't control). NEW-1/NEW-2 come first.
>
> FALSIFIER: A primary Meta document saying connector-fetched data is excluded from training and retention, plus the oracle and binding fixes landing with tests, would move me to PROCEED WITH CONDITIONS on Option 2.
>
> KILL CONDITION: Shut the gateway (`server.py kill`, Funnel off) if `%LOCALAPPDATA%\jarvis\muse-mcp\audit.jsonl` shows fewer than 10 `tools/call` by 2026-12-04, any `blocked` entry, or more than 20 `search_notes` calls in one hour. **Kill check:** 2026-12-04.

## Kill condition

**Kill condition:** by 2026-12-18, `%LOCALAPPDATA%\jarvis\muse-mcp\audit.jsonl` shows fewer than 10 `send_to_jarvis` calls, or at any time a Muse-approved item reaches an external send without a Gmail draft or document Kenneth sent himself, or any `blocked` credential event.
**Kill check:** 2026-12-18

## Rejected and why

- **Option 3 (public tools only)** — rejected by Kenneth. It can't carry his notes, tasks or drafts, which is the whole point.
- **Option 4 (decline)** — rejected by Kenneth. He trusts Muse and accepts the exposure.
- **Approve-from-Muse sends directly** — rejected by condition 1. It would turn the unfixed binding flaw into an outbound-send flaw, and it contradicts "it has to go through me".
- **Muse read access to `areas/` client files** — not needed. The finished drafts carry what Muse needs to show him.

## Ratification

Ratified by Kenneth in session, 2026-11-06, in the words quoted under "The call". The Bear and Adversary positions and the Meta-side facts were put in front of him in this session before he ratified: training on by default, the Meta-held VM key, and the 09-22 0-day. This heading opens `server.py`'s ratification gate. It does **not** issue a token, start the server or open the tunnel. The conditions above do that, in order.
