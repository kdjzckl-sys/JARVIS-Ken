---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-10
scope: os/forge/crosstalk/server.py gate 2, the C-1..C-7 diff only (ff64443b -> aa32a3c5, git ba2e7ae7..0cf7cea2)
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 2
vision_topics: 1
top_finding: C2-1 (P3) the in-band revocation matches one exact, undocumented line; a decorated or trailing-space revocation fails open and the relay starts ratified
---

# crosstalk relay: ultron gate 2 — 2026-11-10

## What I could not resolve

1. **The availability floor after C-1.** C-1 bounds the body phase as specified: 0.5 s total on a drain, 2 s total on
   an OAuth body. An anonymous slot is now held for at most about 5.5 to 7.5 s: the bridge's 5 s header deadline, plus
   the body bound, plus the write. That still leaves the 8 shared slots holdable by anyone who re-opens 8 connections
   every ~6 s with slow headers.
   - This is the bridge's `CappedServer` (gate 5), it is not in this diff, and gate 1 accepted it.
   - Whether it matters on the public URL depends on Funnel. A Go front end normally reads full headers before it
     proxies, which would absorb a header trickle, but body bytes are streamed. Unverified: no network.
   - The go-live probe in "Next pass" settles it.
2. **Which bytes the earliest mutant logs ran on.** The harness does not log the sha it mutates.
   - b2, b3 and b4 finished after the 10:19:31 auto-commit that captured `aa32a3c5`. No later commit touches
     `server.py`, and the file hashes to `aa32a3c5` now, so those three ran on the pinned bytes.
   - `cx-g1-new.log` (x66 to x77) and b1 (x01 to x18) finished at 10:08:47 and 10:19:21, before that commit.
     `server.py` changed after 09:57 (89bc162b), so their bytes are inferred, not recorded.
   - I closed the gap by reading instead of running. Every find string of x16 and x67 to x77 is present once in the
     pinned bytes, and each one's killing test, read against those bytes, fails when its guard is removed.
   - C2-2 makes the next log self-proving.
3. Gate 1's open items 1 (Funnel), 2 (vendor facts), 4 (`denylist.mjs` imports) and 5 (client agreements) are
   unchanged. Gate 1's item 3 (the mutant run it had not seen) is superseded: I have now read the logs (see Evidence).

## Scope

**In scope:**
- The `server.py` diff `ba2e7ae7..0cf7cea2`, every hunk, plus the live code around each one, read in chunks: Store,
  `ratification`, `ask`, `_context` and `_answer`, `client_matches`, `has_consent` and `_client_ok`, `_drain`,
  `_read_total`, `_send` and `_body`, the GET and POST routes, `serve_problems`, `cmd_check`, `_locked_drop`, and the
  CLI.
- From `muse-mcp/server.py`, only the root and denylist definitions (`:84-88`).
- The ten `test_c*` tests, read in full.
- The mutants credited in the brief (x16, x59, x60, x67 to x77), read.
- ANVIL's five mutant logs, read.
- The README diff.
- One suite run.

**Out of scope:** everything gate 1 already ruled on outside this diff, Funnel, and live vendors.

**Access and writes:**
- Local files only, no network, no subagents, no mutants run.
- Repo writes: this file only.
- One scratch file in my own scratchpad: `g2-server.diff`, the git diff I read in chunks.

**Ledgers:** security ledger, no crosstalk entries; no `bin/loops/lessons/ultron*.md`.

## Pins (recomputed 2026-11-10, sha256; all five match the brief)

| File | sha256 |
|---|---|
| `os/forge/crosstalk/server.py` | `aa32a3c55a6102c55b55a328894164a6469039364578d152771b1600dbd62a0e` |
| `os/forge/muse-mcp/server.py` | `8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05` |
| `bin/revolver/lib/denylist.mjs` | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` |
| `os/forge/crosstalk/test_server.py` | `73816ef0bcc564c4e15b9b565a691986ab86601a373a582ad70b998e28bc114b` |
| `os/forge/crosstalk/mutants.py` | `ff679a205c25946ed04b35382961b93f88e18def5b3549c6069403922b35b88b` |

## Evidence

- **Suite:** C: had 9.56 GB free, so I ran `py -3 -I os/forge/crosstalk/test_server.py` once, on server
  `aa32a3c5` and tests `73816ef0`: **Ran 90 tests in 19.320s, OK.**
- **Mutants (ANVIL's logs, read, not re-run):**

  | Log | Ran | Result |
  |---|---|---|
  | `cx-g1-new.log` | x66 to x77 | 12/12 |
  | `cx-g2-b1.log` | x01 to x18 | 17/18; x16 in its old "redirect unanchored" form survived |
  | `cx-g2-b2.log` | the retargeted x16, then x19 to x32 | 15/15; x16 caught by `test_c7_allowlists_refuse_a_trailing_newline` and `test_the_redirect_allowlist_is_exact` |
  | `cx-g2-b3.log` | | 18/18 |
  | `cx-g2-b4.log` | | 15/15 |

  - Every batch has `control: PASS` and no harness errors.
  - The old x16 surviving is the equivalent mutant the brief describes: under `fullmatch`, dropping `$` changes
    nothing.
  - **The 77/77 is real**, with the bytes caveat in "could not resolve" item 2.

## Per-finding verification

| Gate 1 | Landed as asked? | Ruling |
|---|---|---|
| C-1 | Yes | See C-1 below. |
| C-2 | Yes, in code | See C-2 below. **Test coverage is partial: C2-2.** |
| C-3 | Yes | See C-3 below. |
| C-4 | Yes | See C-4 below. |
| C-5 | Yes | See C-5 below. |
| C-6 | Yes, as I specified it | (a) and (c) are clean. **(b) has a fail-open edge, and the spec was mine: C2-1.** |
| C-7 | Yes | See C-7 below. |

### C-1: bounded in total

- **The loop.** `_read_total` (`:1128-1150`) recomputes `rem` from one monotonic deadline before every recv and calls
  `settimeout(rem)`. `read1` makes at most one raw read, and returns buffered bytes first. So the whole read is bounded
  by `total_s` plus one scheduler tick.
- **On timeout.** The socket's `SocketIO` is poisoned for reads, but writes go through `_SocketWriter` and `sendall`,
  so the 401 or 408 still goes out. `close_connection` is set before the answer on both paths, and `_body_read = True`
  stops a second drain.
- **Content-Length.** `isascii()` now closes the `\xb2` path in both `_drain` and `_body`.
- **The two bounds.** A drain gets 0.5 s. `/oauth/authorize` and `/oauth/token` get 2 s and a 408.
- **The MCP routes** still use the per-operation `rfile.read`, but only after `_auth` and the party bucket, so only a
  credential holder can be slow there. Acceptable.
- **Behaviour change:** every early refusal now closes, even after a full drain. That costs ChatGPT one reconnect per
  401 and gives the server nothing to lose. Fine.
- **The test is a real falsifier.** Under the old code, the trickler got no answer for the whole 3 s window, which
  is what gate 1 measured. x67 confirms it.

### C-2: junk can't reach the real buckets

The real buckets are reachable only with something a scanner doesn't have:
- `oauth` on GET needs the client id: 32 random bits, published by no endpoint.
- `oauth` on POST needs a live parked consent: 24 random bytes, held only by the page Kenneth's browser rendered.
- `token` needs the 256-bit secret. `_client_ok` can't raise: binascii errors are `ValueError`s, and parse
  replacement leaves no surrogates.

Reading the body before choosing the bucket costs at most 4 or 8 KB and 2 s, and the request is still charged
afterwards. **Correct as written.**

**Gap:** two of the four bucket choices have no test and no mutant: the POST consent choice (`:1291`) and the
malformed-form choice (`:1309`). See C2-2.

### C-3: the API context is re-filtered at egress

- The re-filter (`:511-513`) matches the read path. A credential drops the item. Under class B, any REDACT hit drops
  it. Under class A it goes redacted.
- **The credential case drops one item where the read path blocks the whole read.** Items are separate JSON strings,
  so a credential can't straddle two of them unless its writer split it on purpose. That is the decision's accepted
  residual, not an accident path.
- If a name-list refresh (`:1584-1588`) lands between `send` and `_context`, the question itself can drop. The worst
  case is an empty or short context: nothing leaves, and OpenAI errors into a fixed notice. **Fails closed.**
- The test checks both classes, so it would also catch the class-B skip being removed.

### C-4: the cap counts questions, and long answers are cut

- The ask flag is set only by `Relay.ask`, as a keyword argument, never from `args` (`:487`, and the only other
  caller, `:1058`, doesn't pass it).
- It is counted inside the store lock, so there is no race to 41.
- The asker makes exactly one call per question: there is no retry anywhere in the lane. So questions equal billed
  calls.
- A party can't reset the count: no tool deletes. Only Kenneth's `clear --yes` does.
- **The cut arithmetic:** 3,955 characters plus a 41-character note gives at most 3,996, within `MSG_MAX`. `send`
  cleans again, and if that ever expands past the cap it refuses with `too_long`. **Fails closed.**
- **Ruled out: the cut clipping an identifier at char 3,955 so the filter no longer sees it.**
  - It gives no new capability to an adversary steering OpenAI's model. That adversary already defeats the filter by
    obfuscation, which is the decision's accepted residual.
  - Accidentally, it needs the model to produce, unprompted and at that exact offset, an identifier that class B kept
    out of its context.
  - Credentials are the same: BLOCK kept every real one out of the context.

### C-5: drops take the store lock

- `_locked_drop` holds the cross-process `_StateLock`. A busy or stale lock raises `RelayError`, and `main` turns that
  into `REFUSED: the relay is busy` with exit 3. So `revoke` fails loudly. **It never reports "disconnected" while the
  tokens survive.**
- The `rotate-client` fallback uses the same function.

### C-6: gate hygiene

- **(a)**
  - `REPO_ROOT` is `.resolve()`d from the same `CODE_ROOT` (`:78-79`), so an unset or empty `CROSSTALK_ROOT` compares
    equal, and any override refuses `serve`.
  - The name list reads this `REPO_ROOT` (`:1566`, `:1584`), so the check covers it.
  - The bridge's own `MUSE_MCP_ROOT` and `MUSE_MCP_DENYLIST_MJS` overrides (`muse-mcp :85`, `:88`) only move the
    denylist path, and `pins()` hashes that path, so a different file fails `audit_gate`.
- **(c)** The README `:54` rewording is accurate.
- **(b)** See C2-1. `read_text` opens in universal-newline mode, so a CRLF revocation **is** honoured. Ruled out.

### C-7: allowlists anchored, CR/LF refused

- No `.match(` remains in `server.py`. All seven allowlists use `fullmatch`.
- Every header write goes through `_send` (`:1164-1171`). The other header values are code constants or come from
  `public_base()`, which is now `fullmatch`ed.
- If the CR/LF guard ever trips, it writes nothing to the audit log, so a future allowlist bug would show up only as an
  unexplained 500. **Optional, not a finding:** add `gw.preauth_audit({"status": 500, "why": "crlf header"})` when
  `server.py` next changes.

## Findings

### P0 / P1 / P2

None.

### P3

#### [C2-1] P3: the in-band revocation is one exact, undocumented line, so a slightly-off revocation fails open
- **Where:** `server.py:342`, `re.search(r"^crosstalk-ratification: revoked$", text, re.M)`. The README never mentions
  the line.
- **What:** I specified "the exact line" in gate 1 C-6 b, and ANVIL built what I asked. Exact matching is the right
  shape for a **grant** (`crosstalk-class: A`): a near miss falls back to the safe side. It is the wrong shape for a
  **revocation**, where a near miss falls back to the unsafe side.
- **Example:** suppose the kernel writes the revocation the way decisions here are usually styled:
  - with a trailing space;
  - as a bullet (`- ...`);
  - in bold (`**crosstalk-ratification:** revoked`);
  - in backticks;
  - capitalised.

  None of these match, so the next `serve` start runs ratified.
- **Why it matters:** it is the kernel's only in-band way to un-ratify. It fails silently: `check` would still print
  the ratified file, but nothing prompts anyone to look. It stays P3 because:
  - `server.py kill` is the primary off switch, and it is checked on every request;
  - a revocation acts only at the next `serve` start anyway;
  - no outside party can trigger the fail-open.
- **Fix, part 1 (XS; README only, so no re-gate; land it now):** document the control in the README gates section:
  - the line, which must stand on its own in a `decisions/*crosstalk*.md` file;
  - that it takes effect at the next `serve` start, and that `kill` is for now;
  - "after writing it, run `server.py check`; it must print `ratified    : NO`".
- **Fix, part 2 (XS; changes `server.py`):** make the revocation matcher liberal about markup and case. Batch it with
  the next `server.py` change, not as a gate on its own.
  ```python
  _REVOKED_RX = re.compile(r"^[\s>*_`-]*crosstalk-ratification[*_`\s]*:[*_`\s]*revoked\b", re.M | re.I)
  ...
          if _REVOKED_RX.search(text):
              return None, "B"
  ```
  The failure direction becomes a decision that *quotes* the line at the start of a bullet, which now revokes. That is
  the safe side, and `check` shows it.
- **Verify:** extend `test_c6_a_revoking_decision_unratifies` over these five variants:
  - `"crosstalk-ratification: revoked "`
  - `"- crosstalk-ratification: revoked"`
  - `"**crosstalk-ratification:** revoked"`
  - ``"`crosstalk-ratification: revoked`"``
  - `"Crosstalk-Ratification: Revoked"`

  Each must return `(None, "B")`. x75 still applies with its find string updated.

#### [C2-2] P3: two of C-2's four bucket choices have no falsifier, and the mutant logs don't record the bytes
- **Where:**
  - `server.py:1291`: POST authorize picks `oauth` only on `has_consent`.
  - `:1309`: a malformed token form is charged to `token_bad`.
  - `test_c2_junk_never_uses_the_real_buckets` covers only bad-secret token calls and bad-client GET authorize.
  - x68 and x69 cover only `:1313` and `:1256`.
  - `mutants.py` prints no sha.
- **Why it matters:**
  - A regression of `:1291` to `"oauth"` lets anyone POST junk to `/oauth/authorize`, with no client id, no consent
    and no Origin needed, and lock Kenneth's sign-in out.
  - A regression of `:1309` to `"token"` lets duplicate-parameter junk lock out ChatGPT's refresh.
  - Either reopens C-2, and the suite stays at 90/90.
  - The code is correct today. The evidence just doesn't prove it.
- **Fix (XS; `test_server.py` and `mutants.py` only, both unpinned, so this SHIP stands):**
  ```python
  def test_c2_junk_posts_never_use_the_real_buckets(self):
      hdr = {"Content-Type": "application/x-www-form-urlencoded"}
      for _ in range(25):  # no parked consent: oauth_bad
          self.req("POST", "/oauth/authorize", urlencode({"consent": "nope", "action": "approve", "code": "x"}), hdr)
      consent = self.oa.begin(self.auth_query())
      st, _, _ = self.req("POST", "/oauth/authorize",
                          urlencode({"consent": consent, "action": "approve", "code": self.oa.mint_pairing()}), hdr)
      self.assertEqual(st, 302)
      _, t = self.exchange(self.oa, parse_qs(urlsplit(self.oa.finish({"consent": self.oa.begin(self.auth_query()),
          "action": "approve", "code": self.oa.mint_pairing()})).query)["code"][0])
      for _ in range(25):  # a duplicated parameter: token_bad
          self.req("POST", "/oauth/token", "grant_type=a&grant_type=b", hdr)
      st, _, body = self.req("POST", "/oauth/token", self.c2_token_form(refresh_token=t["refresh_token"]), hdr)
      self.assertEqual(st, 200, body)
  ```
  ```python
  ("x78", "C-2 consent bucket shared", '"oauth" if oa.has_consent(form.get("consent")) else "oauth_bad"', '"oauth"'),
  ("x79", "C-2 malformed token form charged to the real bucket", 'if self._limited("token_bad"):', 'if self._limited("token"):'),
  ```
  Also print `sha256(server.py)` and `sha256(test_server.py)` on the harness's first line, before `control:`.
- **Verify:** control PASS, x78 and x79 CAUGHT, and the log's first line equals the pin above.

## What ANVIL can land inline

These need no re-gate, because none of them touches `server.py`:
- **C2-2**, in full: the test, x78 and x79, and the sha header line. Run the control, x78 and x79.
- **C2-1 part 1**, the README paragraph.

**C2-1 part 2**, the liberal revocation matcher, changes `server.py`. So does the optional CR/LF audit line. Hold both
for the next `server.py` batch and gate them together, so gate 3 isn't spent on two one-liners.

## Not checked

- Funnel and live-vendor behaviour (see the top).
- The mutants themselves: not re-run, by constraint. I read their logs and their targets.
- Real `serve` start-up on this box: the live name list via `node`, and Funnel on 8443.
- GitHub alerts: not pulled, because this gate is local bytes with no network.
- Per-agent isolation is unchanged from gate 1: the `gh` token and this state dir are machine-wide, readable by any
  same-user process.

## For Vision (knowledge-gap topics)

- Fail-safe matching depends on which way the control points. A grant or allowlist parser should be strict, so a near
  miss denies. A revocation, kill or deny parser should be liberal, so a near miss still revokes. Mixing the two up
  turns "exact match" from a safety property into a fail-open. It recurred here from the gate's own spec.
  [ultron jarvis 2026-11-10 P3]

## Ledger lines for the parent (I was told to write only this file)

Both findings are P3, so nothing goes under `## Open risks` or `## Confirmed vuln classes`. Under
`## Ruled-out false positives`:

- 2026-11-10 | jarvis (crosstalk relay aa32a3c5) | C-4 answer cut clips an identifier at the 3,955-char boundary so the filter misses it | false-positive | no new adversary capability (obfuscation already passes the filter, accepted residual); accidental case needs the model to emit an identifier class B kept out of its context, at that exact offset
- 2026-11-10 | jarvis (crosstalk relay aa32a3c5) | CRLF decision file defeats the `$`-anchored revocation line | false-positive | Path.read_text uses universal newlines; CRLF is translated before the regex runs

## Next pass

1. **Behind Funnel, at go-live**, before ChatGPT is paired:
   - one slow-header probe and one body trickler through the public hostname;
   - one 25-request junk flood on each OAuth route, followed by a real sign-in.

   This settles "could not resolve" item 1.
2. **Gate 3**, when `server.py` next changes: C2-1 part 2, the CR/LF audit line, and whatever that change brings.
   Re-pin, and check that the harness log's sha line matches.

crosstalk-pin: server.py aa32a3c55a6102c55b55a328894164a6469039364578d152771b1600dbd62a0e
crosstalk-pin: muse-mcp/server.py 8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05
crosstalk-pin: denylist.mjs c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32
crosstalk-verdict: SHIP
