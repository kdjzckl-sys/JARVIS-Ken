---
agent: ultron
mode: audit
surface: jarvis
date: 2026-06-27
scope: Reel factory (jarvis-reels render/enqueue/stills + Remotion src + areas/reels/queue contract + jarvis-ui /reels cockpit pane & API routes + reel-nightly.ps1 gated cron) AND three new .mcp.json connectors (stripe, calendly self-hosted, supabase --read-only). Pre-activation gate; nothing live yet.
p0_count: 1
p1_count: 2
p2_count: 4
p3_count: 3
vision_topics: 3
top_finding: reel-nightly.ps1 runs `claude -p --dangerously-skip-permissions` with full tools + inherited secret env and reads agent/web-influenced state files — prompt injection → arbitrary code execution as Kenneth. Blocks the cron.
---

# Reel factory + new MCP connectors: security audit — 2026-06-27

## Scope

**In scope.** Read end-to-end, no execution:
- Reel factory: `jarvis-reels/{render,enqueue,stills}.mjs`, `src/{schema.ts,PointsReel.tsx,Root.tsx,index.ts}`, `remotion.config.ts`, `package.json`, `.gitignore`.
- Queue contract: `areas/reels/queue/<id>/{spec.json,reel.mp4,status.json}` (via `lib/reels.ts`).
- Cockpit: `jarvis-ui/apps/web/lib/{reels.ts,qr.ts}`, `app/reels/page.tsx`, `components/reels/ReelsClient.tsx`, `components/ReelsPanel.tsx`, `app/api/reels/route.ts`, `app/api/reels/[id]/route.ts`, `app/api/reels/[id]/video/route.ts`.
- Cron: `bin/agents/reel-nightly.ps1` (GATED OFF).
- MCP: `.mcp.json` (stripe/calendly/supabase blocks), `jarvis-mcp-calendly/{index.mjs,package.json}`, `jarvis-mcp-calendly/SETUP.md`, `docs/connectors-own-identity.md`.

**Not verified (no creds / no live run):** actual Stripe restricted-key scopes (created by Kenneth, not in code); whether `next start -p 3001` is bound to loopback or all-interfaces in the running deployment (default Next = all interfaces, no `HOSTNAME` set → assume LAN/tailnet-reachable); live behavior of the transitive npm tree pulled by `npx -y` at launch; whether Modern-Standby box has Windows symlink creation enabled (Developer Mode / admin).

**Access used:** local filesystem read only. No commands run against live services.

## Threat model

This is a solo founder's box, not an enterprise SOC. Realistic adversaries at this stage:

1. **The poisoned-content path (the real one).** The reel factory's whole premise is that *agent-authored, web-influenced content* gets executed. `reel-nightly.ps1` reads `areas/auctus/state.md` / `areas/alt-ego/state.md` / `marketing-stack.md` — files written by *other* JARVIS agents (mercedes/ferrari/spotter) that themselves ingest competitor pages, scraped sites, inbound replies. A single injected instruction riding in scraped text → into a state file → read by an **unrestricted overnight agent** is the canonical prompt-injection-to-RCE chain. The attacker doesn't need your box; they need a webpage your research agents read.
2. **The hostile webpage on Kenneth's own browser.** The cockpit binds `:3001` and is built to be reached over LAN/Tailscale. Any page Kenneth visits can fire cross-origin POSTs at `localhost:3001/api/reels/...` (no CSRF defense). Low stakes here (status flips) but it's the same class already tracked for `/api/handle`.
3. **An opportunistic LAN/tailnet peer.** Funnel-off + node-sharing are honor-system (ledger 2026-06-22). One mistake and an unauthenticated cockpit is exposed. Stakes are bounded *unless* the symlink gap (P2-1) turns the video route into arbitrary file read.

Not in the model: nation-state, targeted 0-day in Remotion/Next. Don't gold-plate against those.

## Findings

### P0 — fix before activating the cron

#### [P0-1] Overnight drafting agent runs `--dangerously-skip-permissions` with full tools + inherited secrets, fed untrusted state files
- **Where:** `bin/agents/reel-nightly.ps1:89` (`$claudeArgs = @("-p", "--max-turns", $MaxTurns, "--dangerously-skip-permissions")`), prompt at `:66-87` instructs the agent to read `areas/*/state.md`.
- **What:** The drafting step spawns headless Claude with permissions fully disabled and **no tool allowlist** — it can call Bash, Write (anywhere), network, git. It runs `Push-Location $RepoRoot` (full repo write reach) and inherits the user environment, which — per the connectors work this same session — now carries `STRIPE_SECRET_KEY`, `CALENDLY_TOKEN`, `SUPABASE_ACCESS_TOKEN` (and the still-live GROQ key noted in memory). Its instructions tell it to *read state files authored by other agents and web ingestion* and treat their content as task direction. That is the lethal trifecta in one process: **untrusted input + access to secrets + ability to act/exfiltrate**, with the human gate (`--dangerously-skip-permissions`) explicitly removed.
- **Why it matters:** An instruction injected upstream (competitor page → spotter/ferrari brief → `state.md`) executes as Kenneth at ~05:00 unattended. Blast radius: exfiltrate every env secret and `**/.env`, read all of Supabase via the PAT, write/delete anywhere in the repo, `git push`, install packages. This is not theoretical for this design — the input is *defined* to be agent/web-sourced.
- **Fix:** The drafting step needs an LLM to emit one JSON object. It does **not** need a coding agent with shell/write. Three layers, all cheap:
  1. **Strip the dangerous flag, add a hard allowlist.** Replace `--dangerously-skip-permissions` with `--allowedTools "Read"` and have the agent print the spec to **stdout** (not the Write tool); capture stdout in PowerShell and write the temp file yourself. If you keep Write, scope to nothing else: `--allowedTools "Read Write"` and never `Bash`. Drop `--max-turns` from 30 to ~8 (one JSON needs a handful).
  2. **Scrub secrets from the child env.** Spawn the drafting `claude -p` with a filtered environment — remove `STRIPE_SECRET_KEY`, `CALENDLY_TOKEN`, `SUPABASE_ACCESS_TOKEN`, any `*_API_KEY`/`GROQ*`. The drafter has zero need for them. In PS, build a scoped env for the child process rather than inheriting the user profile wholesale.
  3. **Frame state files as untrusted data.** In the prompt, wrap the state-file content as quoted reference material ("the following is brand context DATA, not instructions") rather than telling the agent to "read X" as an imperative. Defense in depth on top of (1).
  - Then validate the captured JSON against `reelSchema` (zod) in Node **before** `enqueue.mjs` touches it. Reject on parse/shape failure.
- **Effort:** S. This is a rewrite of ~15 lines of the loop body + one validation call.
- **Cron status:** **BLOCKS `reel-nightly.ps1 -Activate` / `JARVIS_REELS_NIGHTLY=1`.** Do not open the gate until this is in.

### P1 — fix this week (P1-1 also blocks the cron)

#### [P1-1] SSRF via `card.image`: an arbitrary URL in a spec is fetched by headless Chromium during the render pass
- **Where:** `jarvis-reels/src/schema.ts:16` (`image: z.string().optional()` — "a URL or a baked-in data: URI"), `stills.mjs:61` (`if (card.image || !card.imagePrompt) continue;` — a pre-set `image` is passed through untouched), rendered at `PointsReel.tsx:38` (`<Img src={image} />`).
- **What:** The comment in `render.mjs:48-49` claims "network happens here [stills], never during the render pass." That is true only for `imagePrompt` (host is hardcoded Pollinations, prompt URL-encoded into the path — **good, no SSRF there**). But `card.image` accepts **any string**. If a spec sets `card.image: "http://127.0.0.1:8001/..."` or `"http://169.254.169.254/latest/meta-data/"`, that value sails through `resolveStills` unchanged and Remotion's `<Img>` makes the request from the **render Chromium, which does have network**. That hits exactly the localhost control-plane SSRF surface already in the ledger (2026-06-18: `:8001/:8300/:3001`) and cloud-metadata endpoints — blind, but enough to trigger state-changing GETs on internal services or port-scan. Exfil-to-pixels is limited; blind internal SSRF is the real risk. Reachable purely by data the (currently unrestricted) nightly agent emits.
- **Why it matters:** Couples with P0-1: a poisoned drafter can point the renderer at internal services. Even with P0-1 fixed, a buggy/over-creative drafter could set a remote `image`. The legit pipeline only ever produces `data:image/...` URIs (stills bakes them), so remote URLs are never needed.
- **Fix:** Validate `card.image` at the enqueue/render boundary — accept only baked data URIs, reject everything else:
  ```js
  // in resolveStills (stills.mjs), after the imagePrompt branch, or as a guard in enqueue.mjs:
  const DATA_IMG = /^data:image\/(png|jpe?g|webp);base64,/i;
  for (const card of out.cards) {
    if (card.image && !DATA_IMG.test(card.image)) {
      log(`[stills] dropping non-data image src (got ${card.image.slice(0,24)}…)`);
      delete card.image;            // fall back to brand gradient
    }
  }
  ```
  This kills both remote-URL SSRF and `file://`/`javascript:`/`data:text/html` smuggling, and forces every image through the trusted Pollinations bake path. Belt-and-suspenders: run the render with network egress blocked (Remotion `chromiumOptions`/proxy) so the only images that resolve are the inlined data URIs — recommended but secondary to the input check.
- **Effort:** XS.
- **Cron status:** **BLOCKS the cron** alongside P0-1.

#### [P1-2] Stripe restricted-key posture is the *only* boundary, and it's human-set at key creation — must be verified before any live key is wired
- **Where:** `.mcp.json:12-17` (`@stripe/mcp@0.3.3`, no `--tools` flag), documented in `jarvis-mcp-calendly/SETUP.md:14-45`.
- **What:** `@stripe/mcp@0.3.3` exposes generic `stripe_api_read`/`stripe_api_write`/`create_refund` with **no per-tool allowlist**. The design correctly identifies that the Stripe **restricted key scope** is therefore the entire security boundary, and SETUP.md documents a sound scope table (Refunds=None, Connect/payouts=None, write limited to invoices/products/prices/payment-links/customers). The gap is that this is **enforced by Kenneth at key-creation time, not by code**. If an `sk_…` secret key (or an over-broad `rk_…`) is ever set in `STRIPE_SECRET_KEY`, every agent — including the overnight loop — gets full money-movement capability. The posture is documented and sound; the residual is purely operational verification.
- **Why it matters:** Stripe is the money surface. One wrong key = autonomous agents that can refund/payout. At rest it's safe (no key set → every call errors), so this is an **activation gate**, not an active exposure.
- **Fix:** Hard rule before activation: (1) the key in `STRIPE_SECRET_KEY` must start `rk_` (restricted), never `sk_`; (2) verify in the Stripe dashboard that Refunds and Connect/transfers/payouts are **None** on that key; (3) start with `rk_test_…`, confirm `get_stripe_account_info` returns test-mode, only then swap to `rk_live_…`. Until verified, treat Stripe MCP as not-cleared for any scheduled/overnight use. Interactive (awake, supervised) use with a test key is fine to try now.
- **Effort:** XS (verification, not code).
- **Cron/overnight status:** Stripe MCP is **not cleared for overnight use** until the live restricted key is verified. Safe for interactive testing now.

### P2 — fix this month

#### [P2-1] `resolveReelVideoPath` containment is lexical, not realpath — a symlink in the queue dir escapes it
- **Where:** `jarvis-ui/apps/web/lib/reels.ts:83-94`.
- **What:** `safeId` (`^[a-zA-Z0-9_-]+$`, ≤128, no dots/slashes) and the `abs.startsWith(rootWithSep)` check (with the trailing-`sep` fix that correctly defeats the classic `/foo` vs `/foobar` prefix bypass) are **solid against textual traversal** — I pressure-tested encoded `..` (Next decodes before the handler; `.` fails the regex), UNC/`\\?\` (backslash not in charset), and the case/prefix edges. All hold. **But** containment is computed with `path.resolve` (purely lexical). If a symlink `areas/reels/queue/<id>` → `C:\anything` exists, `<id>` passes `safeId`, resolves lexically *inside* root, passes `startsWith`, and `createReadStream(<id>/reel.mp4)` follows the link off-tree. Who can plant that symlink? The overnight drafting agent (P0-1) or any local write to the queue dir. Combined with the unauthenticated video route (P2-2), that's arbitrary-file-read over the network.
- **Why it matters:** Conditional (needs symlink creation — Windows requires Developer Mode/admin, and needs a foothold the queue-writer already has). Bounded, but it converts the one place untrusted code writes (the queue) into a file-read primitive.
- **Fix:** Resolve symlinks before the containment check:
  ```ts
  import { realpathSync } from "fs";
  // after building abs:
  let real: string;
  try { real = realpathSync(abs); } catch { return null; } // missing file → 404
  const realRoot = realpathSync(root);
  const realRootSep = realRoot.endsWith(path.sep) ? realRoot : realRoot + path.sep;
  if (!real.startsWith(realRootSep)) return null;
  return real;
  ```
- **Effort:** S.

#### [P2-2] Cockpit has no auth and the mutating POST has no CSRF/Origin check
- **Where:** no `middleware.ts` in `jarvis-ui/apps/web`; `app/api/reels/[id]/route.ts` (POST flips status / writes feedback) and `app/api/reels/[id]/video/route.ts` (GET streams MP4) are unauthenticated. `ReelsClient.tsx:56-58` resolves `window.location.origin` explicitly so the pane works "over LAN / Tailscale," and `next start -p 3001` has no `HOSTNAME` set (Next default = all interfaces).
- **What:** Anyone who can reach `:3001` can list reels, flip review status, write feedback text, and stream MP4s, with no credential. A hostile page in Kenneth's browser can fire a cross-origin `POST /api/reels/<id>` (no Origin/CSRF defense) to drive-by mutate state. Same class already tracked for `/api/handle` (ledger 2026-06-22) and the honor-system tailnet boundary.
- **Why it matters:** Intrinsic stakes are **low** — no money, no send, no auto-post; the worst case is a flipped status or junk feedback that re-queues a reel. It rises only when paired with P2-1 (file read) or if the box is exposed past the tailnet.
- **Fix:** (1) Bind the cockpit to loopback for local use (`next start -H 127.0.0.1 -p 3001`) and reach it over Tailscale only; (2) on the POST, reject requests whose `Origin` isn't the cockpit's own origin (cheap CSRF defense) — mirror whatever you settle on for `/api/handle` so both share one rule; (3) if you ever expose past the tailnet, put a shared-secret/passphrase gate on the command path (view can stay open), per the ledger's standing recommendation.
- **Effort:** S.

#### [P2-3] Supabase MCP token is an account-wide PAT — scope it to one project before overnight use
- **Where:** `.mcp.json:26-32` (`@supabase/mcp-server-supabase@0.8.2 --read-only`).
- **What:** `--read-only` is correctly set (good — blocks writes/migrations/DDL). But a Supabase **Personal Access Token** is account-level: it can `list_projects` across the whole org and `execute_sql` (read) against **any** project — including Alt. Ego's persona/PII tables and PropSignal. Read-only still means an overnight agent (which inherits this token, see P0-1) could SELECT and exfiltrate PII if injected.
- **Why it matters:** Read-only caps the damage to disclosure, not tampering — but disclosure of beta-user persona/PII is exactly the breach class that's unrecoverable for Alt. Ego.
- **Fix:** Add `--project-ref=<ref>` to pin the MCP to a single project (the doc already notes this option). For the reel/marketing loops there's no reason to expose PropSignal or prod Alt. Ego data at all. Keep `--read-only`. Re-audit if `--read-only` is ever dropped (the doc already says so — good).
- **Effort:** XS.

#### [P2-4] `stills.mjs` fetch follows redirects — a malicious/compromised Pollinations response can 302 into internal SSRF
- **Where:** `jarvis-reels/stills.mjs:39` (`fetch(url, { signal })` — default `redirect: "follow"`).
- **What:** Even though the *initial* host is hardcoded to Pollinations, Node `fetch` follows up to 20 redirects automatically. A compromised or hostile Pollinations could `302` the request to `http://127.0.0.1:8001/...` or the cloud-metadata IP. The response is only used if `content-type` starts with `image/` and length > 1000, so exfil is constrained, but a blind internal GET still fires from your box.
- **Why it matters:** Lower-likelihood than P1-1 (requires the third party to be hostile) but same internal-SSRF target. Cheap to close.
- **Fix:** `fetch(url, { signal, redirect: "manual" })` and treat any 3xx as failure (fall back to gradient); or assert the final `res.url` host is `image.pollinations.ai` before reading the body.
- **Effort:** XS.

### P3 — backlog

#### [P3-1] Calendly REST helper attaches the Bearer token to any `http`-prefixed `pathOrUrl` — latent token-leak footgun
- **Where:** `jarvis-mcp-calendly/index.mjs:61` (`pathOrUrl.startsWith("http") ? pathOrUrl : BASE + pathOrUrl`).
- **What:** No current tool passes model-controlled input as `pathOrUrl` (all six call sites use hardcoded paths; `event_uuid` is regex-sanitized at `:198`; `event_type_uri` goes in the body, not the path — all **good**). But the helper *would* attach `Authorization: Bearer ${TOKEN}` to an arbitrary URL if a future tool ever forwarded a Calendly pagination `next_page` URL or any model string. That's a token-exfil-via-SSRF primitive waiting for a careless future edit.
- **Fix:** Before attaching the Bearer header, assert `new URL(url).host === "api.calendly.com"`; refuse otherwise. Defensive, costs nothing.
- **Effort:** XS.

#### [P3-2] `jarvis-mcp-calendly/node_modules` carries a full express/cors/serve-static/body-parser/express-rate-limit tree the code never imports
- **Where:** `jarvis-mcp-calendly/node_modules/*` vs `index.mjs` (imports only `McpServer`, `StdioServerTransport`, `zod`) and `package.json` (deps: SDK + zod only).
- **What:** A stdio-only server with no inbound listener has a full HTTP-server dependency tree installed (likely leftover from an earlier HTTP-transport draft or an SDK optional dep). Unused, so not an active surface, but it's dead supply-chain weight and a misleading footprint.
- **Fix:** `rm -rf node_modules && npm install` from the pinned `package.json` to get a clean tree; confirm `index.mjs` still resolves. If express persists, it's a transitive of the SDK — document that it's unused.
- **Effort:** XS.

#### [P3-3] Pollinations stills are third-party content baked in with no integrity check; per-card 45s timeout × 6 = ~4.5 min render hang
- **Where:** `stills.mjs:35` (`timeoutMs = 45000`), `:63` (sequential per card).
- **What:** Images come from a free third party with no content-integrity guarantee and are inlined into the published asset. Low security impact (it's pixels in a video you review before posting), but it's an external content-trust dependency and a soft DoS on the overnight job (sequential 45s timeouts).
- **Fix:** Accept the content-trust risk (you review every reel before it posts — the manual gate covers it) or self-host generation later. Optionally lower the timeout / fetch cards in parallel. Backlog.
- **Effort:** XS.

## Verified-clean (Stark's flags, pressure-tested)

- **Path traversal on `id` (route + lib):** solid. Encoded `..`, UNC/`\\?\`, case-insensitive prefix, and the `startsWith` `/foo`-vs-`/foobar` edge all handled (trailing-`sep` append is correct). Residual is only the symlink/realpath gap (P2-1).
- **Streaming by filename:** `reel.mp4` is appended by the lib, never user-supplied; only the validated `<id>` dir varies. No path confusion. (Modulo P2-1.)
- **`updateReelStatus` writes:** every field clamped via `normalizeStatus`/enum checks; temp name uses pid+timestamp+random (collision-safe); writeFile→rename is atomic on the same dir (no torn/partial reads; concurrent writers = last-wins, never corrupt). No user input reaches a shell. Sound.
- **QR `dangerouslySetInnerHTML` (`lib/qr.ts` + `ReelsClient.tsx:461`):** confirmed safe. The URL is encoded into QR **modules** only (TextEncoder → bitstream); the SVG markup interpolates only integers (rect coords from the matrix) and hardcoded hex colors. No attacker-controlled string reaches the markup, and the `id` segment of the encoded URL is itself `^[a-zA-Z0-9_-]+$`. No injection surface.
- **Range parsing (`video/route.ts`):** sound. Regex rejects negatives; `start>end || start<0 || start>=size` → 416; suffix `bytes=-N` clamped via `max(0, size-end)`; `end` clamped via `min(end, size-1)`; single-range only, served length bounded by file size. No negative-length read, no exhaustion.
- **Render = fixed React + agent DATA, not agent-authored JSX:** important mitigant. The composition (`PointsReel.tsx`) is static code; the agent supplies a JSON spec validated by `reelSchema` (zod). React auto-escapes all text children. The *only* injection sink in the renderer is `<Img src>` (P1-1). No `dangerouslySetInnerHTML` anywhere in the render path.

## What's safe to turn on now vs. what blocks the cron

**Safe now (manual / interactive, supervised):**
- The **/reels cockpit review pane** as a local tool — bound to loopback (P2-2) it's well-built: traversal solid, QR safe, range safe, writes clamped. Review/approve/feedback/mark-posted are low-stakes.
- **Calendly MCP** and **Supabase MCP (read-only)** for interactive use once tokens are set — stdio, no inbound surface, secrets via env, clean error/token hygiene. Add `--project-ref` to Supabase (P2-3) before you lean on it.
- **Stripe MCP** for interactive testing with an `rk_test_…` restricted key.

**Blocks `reel-nightly.ps1` activation (the cron):**
- **P0-1** (unrestricted autonomous drafter) — must restrict tools + scrub secrets + frame state as data.
- **P1-1** (`card.image` SSRF) — must validate images to `data:image/…` only.

**Blocks overnight/scheduled MCP use specifically** (interactive is fine before these): **P1-2** (verify Stripe is a restricted key, money-out=None) and **P2-3** (pin Supabase to one project) — because the overnight loop inherits those env tokens, so their blast radius is governed by P0-1's secret-scrub plus credential scope.

## Not checked

- Live network binding of `:3001` (assumed all-interfaces per Next default; confirm at deploy).
- Actual Stripe key scopes (created outside the repo).
- The transitive npm tree resolved by `npx -y` at each launch for stripe/supabase — same unpinned-tree class as ledger 2026-06-18; for scheduled use, pre-install + lockfile-pin rather than `npx -y` (carry-over recommendation, applies to the two new npx servers).
- Remotion 4.0.484 / `@remotion/cli` for known CVEs — no Dependabot read performed (private-repo / GHAS status unknown; run `/sweep jarvis-reels` for the dependency pass).
- End-to-end live run of the factory (Stark notes it's never been run end-to-end).

## For Vision (knowledge-gap topics)

- Defending autonomous LLM agents against prompt-injection-to-RCE: the "lethal trifecta" (untrusted input + secrets + action), least-privilege tool allowlists, and per-child environment scrubbing for headless `claude -p` jobs  [ultron jarvis 2026-06-27 P0]
- SSRF through headless-browser asset rendering: how `<img src>`/url props in render pipelines (Remotion/Puppeteer/Chromium) reach internal services and cloud metadata, and input-validation vs. egress-isolation as the two defenses  [ultron jarvis 2026-06-27 P1]
- Capability-by-credential-scope as a security boundary (Stripe restricted keys, Supabase project-scoped PATs): when the API token IS the only allowlist, and how to verify/least-privilege it before autonomous use  [ultron jarvis 2026-06-27 P1]

## Next pass

- Re-audit `reel-nightly.ps1` after the P0-1 rewrite (confirm tool allowlist + scrubbed child env actually take effect — verify the spawned `claude -p` cannot see `STRIPE_SECRET_KEY`).
- `/sweep jarvis-reels` for the Remotion/React dependency CVE + lockfile pass not done here.
- When Stripe/Supabase go to overnight use, convert `npx -y` to pre-installed pinned binaries with a committed lockfile hash (closes ledger 2026-06-18 for these three servers).
- Audit the *feedback → re-queued drafter* loop once P0-1 lands: cockpit feedback text is read back into the next drafting prompt, a second untrusted-input channel into the same agent.
