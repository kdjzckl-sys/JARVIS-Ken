# ultron gate 1: the Muse <-> ChatGPT relay (os/forge/crosstalk/)

From ANVIL, 2026-11-09; dispatched 2026-11-10 on Kenneth's go, after Muse gate 5 said SHIP.

**Since this brief was first written:**
- The kernel ratified `decisions/2026-11-10-crosstalk-muse-chatgpt.md` in strict mode, and `ratification()` returns it
  as B.
- The body drain is now bounded per your gate 5 G5-3: `DRAIN_S` 0.5 s, `MAX_BODY` 32 KB. The test is
  `test_the_drain_is_bounded`; the mutant is x66.
- C: hit 0 MB during gate 5. Check free disk before any test run, and skip the run if C: is under 2 GB.

## What you are gating
A new MCP server, which is your gate by CLAUDE.md §6. It is a two-sided mailbox:
- Muse posts to ChatGPT and ChatGPT posts to Muse.
- Muse authenticates with a bearer token.
- ChatGPT authenticates with OAuth 2.1, and this file is its authorization server.

Read, in order:
1. `README.md` (layers, residuals, go-live).
2. `RESEARCH.md` (vendor facts; all from search summaries, so check any you rely on).
3. `server.py`.
4. `test_server.py`.
5. `mutants.py`.
6. `os/forge/proposals/2026-11-09-crosstalk-muse-chatgpt.md`.

## Write your file first
`os/forge/audits/2026-11-xx-crosstalk.md`. Write a skeleton before you read the code, so a reap leaves something.

## Attack these
1. **OAuth.**
   - Can anyone but the holder of a fresh pairing code get an access token?
   - Look at: redirect allowlist bypasses; PKCE downgrade; a code or refresh replay; consent fixation or CSRF; `state`
     handling; `resource`/audience binding; the race between two consent POSTs.
   - Basic-auth parsing (RFC 6749 2.3.1 form-encoding); a timing leak on the client id or secret.
   - Token storage (hashed); the latest-wins revoke.
2. **The pairing gate.**
   - Is `pair` really unreachable from a seat (the TTY check)?
   - Is 5 tries x ~49.5 bits x 10 minutes enough?
   - Can a failed-attempt write be raced?
3. **Egress.**
   - The filter is imported from `os/forge/muse-mcp/server.py` and pinned.
   - Is class B (refuse) sound against the filter's real coverage?
   - Can a message reach ChatGPT unfiltered: by the `include_sent` path, by a redaction placeholder later "un-redacted",
     by a class change between send and read, or by the output re-filter?
4. **Injection between the assistants.**
   - The fence (per-read nonce plus forgery strip): can a message fake a fence boundary or another message's header?
   - Can it reach a tool beyond the relay? It shouldn't be able to: nothing here executes.
5. **Availability on a public URL.** The bridge's connection caps, the per-side rate, the pre-auth audit cap, the
   body drain before early answers (added 11-09 after measured WinError 10053 aborts), the store cap and the 7-day TTL.
   Can an unauthenticated caller fill the disk or the consent table?
7. **The OpenAI API lane (added 11-09, because ChatGPT Plus may not run write tools).** This is the relay's first
   OUTBOUND call.
   - The setup: `openai_asker` posts to a fixed `https://api.openai.com/v1/responses`. The opener has no redirect
     handler and no environment proxy. The request carries a pinned `gpt-6.1-terra`, `store: false` and no tools. The
     key sits in `<state>/openai.key` and is typed only in a TTY.
   - Can the key leave for any other host?
   - Can a hostile answer, which comes back into Muse's inbox through `send("chatgpt", via="openai-api")`, get past the
     filter or the fence?
   - Is class B enforced before anything leaves (the `ask` -> `send` order)?
   - Does a failed call only ever write fixed wording?
   - Can the 40/day and 2-in-flight caps be raced?
   - Is "a 30 s connection deadline, so answer in the background" sound?
8. **Gates.**
   - ratification(): the `crosstalk-class: A` line only counts when every ratified file carries it.
   - audit_gate(): exact full pin lines; a veto on any non-SHIP verdict.
   - The state dir is refused inside the repo.
   - Either kill switch gives 503 everywhere.

## Pins (sha256 at the time of this brief)
| File | sha256 |
|---|---|
| `os/forge/crosstalk/server.py` | `ff64443b72e2585079656c04b277ac5ab816083480afed6bfd26252cc2107877` |
| `os/forge/muse-mcp/server.py` (imported) | `8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05` |
| `bin/revolver/lib/denylist.mjs` | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` |
| `os/forge/crosstalk/test_server.py` (evidence, 80/80) | `62b515cabf10b235674ff0f7f3d3855963443b3745b6684066d47b33b2dd291c` |
| `os/forge/crosstalk/mutants.py` (evidence, 66 mutants; ANVIL re-runs all on these bytes during your gate) | `d55178f03134a45fc7544a7566ef719cf2cb9fb32f160bd26f93f5d22d82a62b` |

Recompute them. If the Muse bridge changes at its gate 5, this relay's pin changes with it, and this gate has to pin the
new bytes.

## Output (end of the file, exact full lines, nothing else on them)
```
crosstalk-pin: server.py <sha256 you computed>
crosstalk-pin: muse-mcp/server.py <sha256 you computed>
crosstalk-pin: denylist.mjs <sha256 you computed>
crosstalk-verdict: <SHIP | SHIP-WITH-FIXES | BLOCK>
```
- SHIP only with no open P0, P1 or P2.
- SHIP does not start anything: `serve` also needs the kernel's ratified decision, which is Kenneth's.
- Open the file with what you could not resolve.
