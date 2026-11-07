# ultron brief: Muse bridge v3, the Phase 4 go-live audit

Written by ANVIL on 2026-11-07, on Kenneth's "audit". Phase 3 is closed (`TEST-v3.md`: unit 77/77, e2e 32/32, mutants 46/46).
This audit is decision condition 5 (`decisions/2026-11-06-muse-mcp-ratified.md`). Nothing gets a token, a `serve` or a
Funnel until this file exists and SHIPs. stark never self-certifies, and neither does ANVIL: Phase 3 is ANVIL's own
evidence and proves nothing to you. Re-derive what you rely on.

## Mode and walls
- Audit mode, read-only on the code. You may write exactly one file, `os/forge/audits/2026-11-07-muse-mcp-v3.md`, plus throwaway probes
  under your temp or scratch directory. Never write probes into the repo, because the auto-commit hook pushes the repo to GitHub.
- Don't touch the real state dir (`%LOCALAPPDATA%\jarvis\muse-mcp\`), the real step-up counter or seed, or any token. Don't
  run `serve` against the real repo. Don't run `init-token`. Don't open a seat. Nothing sends.
- Use temp dirs and throwaway seeds, as `e2e_fake_muse.py` and `test_server.py` already do.
- The box is memory-starved (about 1.0-1.5 GB free). Time-box each command at 240 s.
  - You may run `test_server.py` once and `e2e_fake_muse.py` once if you want them.
  - Do NOT re-run `mutants.py`. It is 25 minutes, and its result is on file.
  - Prefer reading code and writing small targeted probes.

## Write the file FIRST, then fill it (this box kills long runs)
1. Before reading any code, write the audit file as a skeleton: the header, the Pins block below with your own
   computed hashes, and every area A-G listed as `PENDING`.
2. After each area, update that area in the file: its findings, or "no findings" with what you checked.
3. Findings are descriptive. Give the class, file:line, the impact in one line, the fix, and how to verify the fix. Never
   give a step-by-step exploit; name the class of problem and the line.
4. Your final reply carries the verdict, the P0/P1/P2/P3 counts and the pin lines too, so a cut file still leaves a
   verdict.

## Surface and pins (recompute every hash from disk yourself; report any that differ from these)
| File | sha256 at Phase 3 close | Lines |
|---|---|---|
| `os/forge/muse-mcp/server.py` | `f498b442e319bb12bafa58c502cc667d74f79c74a148344f49616bf13ea2cf79` | 1710 |
| `os/forge/muse-mcp/scope.json` | `f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3` | 9 |
| `os/forge/command-channel/src/command_channel/approvals.py` | `6503ef6340a2219fb4342eaa98d37ed5c002e1d4d89cb28fbf9241267655cff9` | 807 |
| `os/forge/command-channel/src/command_channel/stepup.py` | `0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b` | 293 |
| `os/forge/muse-mcp/test_server.py` (evidence, not surface) | `0d1e97fb7a1b7c58ef3cdddb308f879ad6b9faea703872b17000a0ef1bcf8bb3` | 1024 |
| `os/forge/muse-mcp/e2e_fake_muse.py` (evidence, not surface) | `109ba3f09972ac36ad7b70f72203b6525bbdc6b6b4f157a1e97f78f49ad71c12` | 353 |

Context to read, in this order: `decisions/2026-11-06-muse-mcp-ratified.md` (the conditions), `os/forge/muse-mcp/README.md`,
`RESEARCH-v3.md` (what is known about Muse as a client), `PHASE2.md` (what was built), `TEST-v3.md` (what was tested and
what Phase 3 says it can't settle).

## Areas
- **A. The public edge.** Bearer token check, constant-time compare, token storage and rotation, the node identity denylist
  and kill switch. Also: the socket timeout, the 8-connection cap, the 30 s total deadline, the 30 calls/min rate limit,
  pre-auth audit rate limiting, and what one unauthenticated client can still cost the box.
- **B. Condition 2, fix 1.** `search_notes` matches filtered text, and a credential hit gives the same answer as a miss
  (the oracle). Check whether any other read tool still answers differently on a hit.
- **C. Scope and deny list (condition 4).** `scope.json`, the hard deny list (`areas/`, `os/`, the contact/deal/crm/lead/
  prospect/client names), path traversal, symlinks and junctions on Windows, case and Unicode normalization, and what a
  read can still reach.
- **D. Untrusted intake (condition 3).** The `send_to_jarvis` sanitizer (NFKC, controls, zero-width/bidi, fence forgery,
  datamarking), field caps, the 50-open-item cap (`MAX_OPEN_TASKS`), the 8,000-char text cap (`TEXT_MAX`, refused, not truncated), up to 5 recipients, and what the drafting seat actually sees in
  `queue claim`. Check that no Muse-borne field reaches a send verb, a shell or a path.
- **E. The decide/stage binding (conditions 1 and 2, fix 3).**
  - The step-up is spent against `draft:<sha256>` and is single use. The decision marker is MAC'd under `approval.key`.
  - `release` and `staged` re-verify the marker, the MAC, the step binding and the bytes. `decide_by_prefix` refuses
    surface `muse`.
  - Approve can only ever stage, never send. Check that a substituted or replayed approval yields at worst a wrong DRAFT.
  - Check the race between two `decide` calls, and the race between `decide` and expiry.
  - Check that the gateway's step-up spend can't starve Kenneth's Teams/cockpit codes beyond the same ET-day lock they
    already share.
- **F. What leaves the box and what is logged.** Every tool's response body is Class A going to Meta. Check that
  `get_draft` shows only the named client(s) and the recipient, that `task_status` and `list_pending` leak nothing extra,
  and that `audit.jsonl` never holds relayed text, codes or raw args.
  - Check where state and keys live, and that none of it is in the repo (the auto-commit hook).
  - Check the proposal-store loader: path fenced to `os/auctus/`, loaded under `-I`, and the text re-hashed by the gateway.
- **G. Go-live gates and residuals.**
  - `serve` refuses without ratification, a token or a seed. Note that `serve` does NOT check for this audit file today.
    Rule on whether it should, and how, if a gate is needed. Any gate matches an exact pin line, never a word in the
    prose (ANVIL's rule since the 10-27 "ship" substring bug).
  - Rule on the Phase 3 residuals Kenneth's echo test must settle: Q1 headers and transport, and whether Muse rewrites
    the text. For each, say whether the gate changes if the answer is bad.
  - Rule on the LLM drafter's injection behavior: a model property, not a test result.

## Output format (end of the audit file, exact lines, nothing else on them)
```
muse-mcp-pin: server.py <sha256 you computed>
muse-mcp-pin: scope.json <sha256 you computed>
muse-mcp-verdict: <SHIP | SHIP-WITH-FIXES | BLOCK>
```
- Write the verdict line SHIP only if there is no P0, P1 or P2.
- SHIP-WITH-FIXES means P2s must land, with a re-gate, before the token.
- BLOCK means a P0 or P1.
- Rank findings P0-P3.
- Open the file with what you could NOT resolve, before what you settled.
