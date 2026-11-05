---
agent: ultron
mode: audit
surface: other
date: 2026-11-04
scope: Nap Time Network (ai-baby-reels) pre-live gate - build/distribution/ (the poster; no poster/ dir exists), pipeline/ (generation + spend guard), build/growth/pull.mjs (analytics puller)
p0_count: 0
p1_count: 4
p2_count: 5
p3_count: 3
vision_topics: 2
top_finding: Instagram path posts whatever URL sits in manifest media.public_url, bypassing the sha256-pinned approved master (demonstrated in dry-run)
---

# Nap Time Network poster + generation: security audit - 2026-11-04

## Scope

In scope: `os/forge/ventures/ai-baby-reels/build/distribution/*` (post.mjs, adapters.mjs, lib.mjs, run*.mjs, mark-posted, token scripts, install-schedule.ps1, SETUP.md), `pipeline/*` (make.mjs, lib/{common,spend,schema,media}.mjs, vendors/{video,tts}.mjs, acceptance/probe/voices/characters/stills), `build/growth/pull.mjs` + `lib.mjs` + `strike.mjs`, `contracts/queue.md`, `contracts/reel-spec.schema.json`. Authorization read: `decisions/2026-11-04-ai-baby-reels-autonomous.md`.

Live state at audit time (verified): `%LOCALAPPDATA%\jarvis\ai-baby-reels\` does **not exist** (no credentials on the box), no `NapTime-*` scheduled tasks, no `queue/` or `posted/` directory, `spend.log` absent, Omni marked blocked in `vendor-state.json`. **Nothing can post or spend today.** Every finding below is a go-live blocker, not an active exposure. That is why there are no P0s.

Method: full code read; dry-run probe on a scratch copy of the poster fixture (`NAPTIME_ROOT` sandbox, no network); `selftest.mjs` for distribution (20/20) and growth (ALL PASSED), tree left clean; credential-pattern grep over every tracked file under the venture plus `git log -p` over its 19 commits; `git check-ignore` on renders/, *.mp4, queue/, posted/, logs/, spend.log, tiktok-outbox.

## Threat model

1. **A fleet agent writing a manifest or spec wrong.** This is the realistic adversary: an agent working from a stale prompt, a hallucinated field, or a prompt-injected brief. It writes `queue/<id>.post.json` and `scripts/<id>.json`, and those files go straight to public accounts and to paid vendors. The question for every control is whether it survives a wrong manifest, not only a hostile one.
2. **Money leaking out unattended.** Paid video and TTS run without supervision. The danger is a control that stops holding (a cap window that closes, a key with billing turned on) with nobody watching.
3. **The platforms themselves.** Duplicate posts and inauthentic-looking bursts earn strikes, and a strike is the decision's kill condition. A double-post bug therefore counts as a security bug here.

## Verified clean (recorded so the next pass does not re-derive it)

- No credential in any tracked file or in history (pattern set: AIza, sk_, EAA, IGQ, ya29., 1//0 refresh, GOCSPX-, vercel_blob_rw_, PEM, generic key=). `renders/` and `*.mp4` are ignored.
- The poster reads credentials **only** from the venture `secrets.env` (`lib.mjs` `secret()`), never from the process environment. Its variable names (`IG_ACCESS_TOKEN`, `BLOB_READ_WRITE_TOKEN`) are read from the file, so Kenneth's `INSTAGRAM_ACCESS_TOKEN` / user-env `BLOB_READ_WRITE_TOKEN` (`.mcp.json` instagram server, env refs) cannot leak in. No `mcp__instagram` use anywhere.
- Tokens are sent in headers or POST bodies only, never in URLs. `redact()` runs on every log line, ledger row, `errText`, and dry-run plan.
- Posting scopes are minimal: `youtube.upload` only (loopback + PKCE S256 + state), IG `instagram_business_basic` + `instagram_business_content_publish`, FB `pages_show_list/pages_read_engagement/pages_manage_posts/publish_video`.
- `safeResolve` realpaths both the child and the allowed root, compares case-insensitively on win32, refuses absolute paths, enforces extension and non-empty. The master is sha256-checked against the manifest. ftyp sniff, size cap.
- DRY-RUN is the default. Live requires `NAPTIME_ALLOW_POST=1` AND `NAPTIME_ENABLE_<P>=1`. `--now` is refused outside dry-run. A single-instance `wx` lock. PAUSE / PAUSE.<platform> are checked before each platform. The crash-between-post-and-write case reconciles from the ledger, and an ambiguous `posting` goes to `held`.
- The spec `id` is pattern-locked (`^abr-[0-9]{8}-L?[0-9]{2}$`) and validated before any path or command is built, so the `shell: true` Remotion spawn is not injectable today (see P3-2). ffmpeg/ffprobe run with argv arrays.

## Findings

### P1 - fix before the first live flag flips

#### [P1-1] Instagram publishes whatever URL is in `media.public_url`, bypassing the approved-master hash
- **Where:** `build/distribution/adapters.mjs:113` (`let url = m.media.public_url || null`), used at `:132`. `post.mjs` `validateManifest` never inspects `public_url`.
- **What:** The integrity chain is: realpath inside renders/, then the sha256 matches the manifest, then the bytes are uploaded. That chain guards the local file. But when `public_url` is non-null and there is no `container_id`, the IG adapter skips `blobPut` and hands that URL to `/media` as `video_url`. Instagram then fetches and publishes **that** URL, not the verified file. **Demonstrated** on a scratch fixture: with `public_url = https://attacker.example/not-the-approved-video.mp4`, the dry-run plan was `ig create REELS container ... video_url=https://attacker.example/...` then `media_publish`. There was no blob PUT, and the result was `WOULD POST`. The `finally` then sends a Blob DELETE for the foreign URL (to Vercel's API, so no token leaves to the attacker).
- **Why it matters:** A manifest field that agents write decides which video goes public on the venture account. The sha256 gate, the approval and the content checks are all bypassed for IG. Being wrong takes no malice: a stale `public_url` copied from another reel's manifest posts the wrong reel.
- **Fix (XS):** trust `public_url` only as the resume artifact of this reel's own upload.
  ```js
  // post.mjs validateManifest, after media is resolved
  const pu = m.media.public_url;
  if (pu != null) {
    const okHost = new RegExp(`^https://[a-z0-9]+\\.public\\.blob\\.vercel-storage\\.com/naptime/${m.reel_id}-[A-Za-z0-9]+\\.mp4$`).test(pu);
    const fresh = Date.parse(m.media.public_url_expires_at || "") > Date.now();
    if (!okHost || !fresh || !m.platforms?.instagram?.container_id) errs.push("media.public_url not a live upload of this reel: refuse (clear it to re-upload)");
  }
  ```
- **Effort:** XS

#### [P1-2] "Approved" is a string any agent can write; the poster never binds to the spec
- **Where:** `post.mjs:49` (`["kenneth","auto-gate"].includes(m.approved_by) && m.approved_at`). The poster "never reads the spec" (header, `contracts/queue.md` section 4).
- **What:** The approval gate is two self-asserted manifest fields. The spec's `status: approved`, `compliance.reviewed_by` and `render.sha256` are never checked against the manifest, and the contract's "first 20 reels require `kenneth`" rule is enforced nowhere. Any process that writes `queue/` can post any mp4 that sits under `renders/<id>/` by writing `approved_by: "kenneth"` and that file's sha256.
- **Why it matters:** The banned-term scan is the only content control actually standing between an agent-written manifest and four public accounts, and it is a 20-word list. The decision authorizes autonomy *with* the STRATEGY compliance rules. The human-review window is the control that makes the first 20 reels safe, and right now it is a field an agent can type.
- **Fix (S):** bind the manifest to the spec in `validateManifest`:
  ```js
  const sp = await safeResolve(m.spec_path, ["scripts"], { exts: [".json"] });
  const spec = JSON.parse(await fsp.readFile(sp.abs, "utf8"));
  if (spec.id !== m.reel_id) errs.push("spec id != reel_id");
  if (!["approved", "queued"].includes(spec.status)) errs.push(`spec status ${spec.status} is not approved`);
  if (spec.render?.sha256 !== m.media.sha256) errs.push("manifest sha256 != spec.render.sha256");
  if (spec.compliance?.reviewed_by !== m.approved_by) errs.push("approved_by disagrees with spec.compliance.reviewed_by");
  const postedCount = new Set(readLedger().filter((e) => e.event === "posted").map((e) => e.reel_id)).size;
  if (postedCount < 20 && m.approved_by !== "kenneth") errs.push("first 20 reels need approved_by kenneth");
  ```
  **Tradeoff:** an agent can still write `reviewed_by: kenneth` in the spec too. A cryptographic approval (an HMAC key that only Kenneth's review tool holds) is the real fix, but it costs more than a solo founder needs this week. Binding to the spec at least makes a forged approval take two coordinated wrong writes plus a matching render hash, instead of one field.
- **Effort:** S

#### [P1-3] The spend guard fails open on 2026-11-12, and one paid TTS call skips it entirely
- **Where:** `pipeline/lib/spend.mjs:22-23` (`totalUsd` sums only rows with `ts < CAP_WINDOW_END`). `pipeline/make.mjs:209` calls `synth()` with no `guardedSpend`.
- **What:** (a) From 2026-11-12T00:00 ET, `totalUsd()` returns the pre-window sum, a frozen number, and every new row is excluded from it. The $150 cap therefore stops binding at all. Only the $3/reel ceiling remains, with an unlimited number of reels. (b) If no video vendor is configured, a `hero_clip` beat that speaks calls `synth()` directly. With a valid ElevenLabs `sk_` key that call is paid and unlogged: it is not prechecked, not appended to `spend.log`, and invisible to the cap.
- **Why it matters:** This is the "spend guard not bypassable" requirement, broken on a calendar date. A pipeline left on a schedule after launch week spends with no total ceiling.
- **Fix (XS):** fail closed when the window ends, and guard the stray call:
  ```js
  // spend.mjs precheck(), first line
  if (Date.now() >= Date.parse(CAP_WINDOW_END)) throw new Error(`SPEND GUARD: cap window ended ${CAP_WINDOW_END}; Kenneth sets a new cap + window before any paid call`);
  ```
  ```js
  // make.mjs:209
  const t = await guardedSpend({ reelId: id, vendor: "elevenlabs", model: "tts", purpose: "tts", estUsd: estimateTtsUsd(pickProvider(b.speaker, voices), b.dialog) },
    () => synth({ speaker: b.speaker, text: b.dialog, settings: spec.voice[b.speaker], outPath: f2 }));
  ```
- **Effort:** XS

#### [P1-4] Paid generation runs on shared fleet keys, not venture credentials
- **Where:** `pipeline/lib/common.mjs:61-77`. `env()` merges `jarvis-voice/.env`. `geminiKey()` falls back through `GOOGLE_API_KEY_MERCEDES` / `GOOGLE_API_KEY_FERRARI`. **Verified:** no `GEMINI_API_KEY` exists, so today it resolves to `GOOGLE_API_KEY_MERCEDES`. `ELEVENLABS_API_KEY` also comes from `jarvis-voice/.env`.
- **What:** The Omni adapter is blocked only because that key's project has no billing (`vendor-state.json`). The documented unblock, "re-run after fixing billing" (`vendors/video.mjs:23`), turns billing on for the **mercedes fleet key**. From then on every fleet agent on that key can spend money with no cap, and venture spend can no longer be told apart from research spend on the bill. The decision says "The venture uses its own credentials", and the task forbids Kenneth's tokens.
- **Why it matters:** The step that unblocks the venture is the same step that turns a free-tier 429 (a natural safety stop) into open-ended billing for the whole research lane.
- **Fix (XS):** the venture reads only its own file.
  ```js
  // common.mjs env(): drop the jarvis-voice/.env merge
  _env = { ...parseEnvFile(VENTURE_SECRETS) };
  // geminiKey(): venture key only
  const v = env("GEMINI_API_KEY"); return v ? { name: "GEMINI_API_KEY", key: v } : null;
  ```
  Then create a dedicated GCP project `naptime-gen` with billing and a **per-day quota cap on the Generative Language API**. A budget alert only emails you after the money is gone. A quota cap actually stops the calls. Set fal's account spending limit and an ElevenLabs plan with usage-based billing off. Vendor-side caps are the real ceiling. `spend.log` is bookkeeping (see P2-5).
- **Effort:** XS code + S console work for Kenneth

### P2 - fix this month (before the 5-minute tick loop is installed)

#### [P2-1] A lost response after a successful upload is retried, so YouTube and Facebook can double-post
- **Where:** `adapters.mjs:83-90` (YT final chunk: status 0/5xx is retried 3x, then returns an error). `adapters.mjs:184-190` (FB `finish`). `post.mjs:203-207` (any non-creds error sets `pending` and retries at 5/20/60 min).
- **What:** The ledger covers a crash between "posted" and the write-back. It does not cover a lost response: a timeout on the YT final chunk, or on the FB `finish PUBLISHED` call, where the platform completed the publish. The next tick starts a fresh upload.
- **Why it matters:** Duplicate public posts look like spam or inauthentic content to the platforms, and a strike is the kill condition.
- **Fix (S):** have adapters return `{ ok:false, ambiguous:true }` when the failing step was the final chunk or FB `finish` and the status was 0, 5xx or a timeout. In `finishPlatform`, `if (r.ambiguous) { p.status = "held"; p.error = "ambiguous: verify on platform"; }`. Never auto-retry it.
- **Effort:** S

#### [P2-2] The idempotency ledger lives in the auto-committed repo
- **Where:** `post.mjs:15` (`logs/poster-state.jsonl`), manifests in `queue/` and `posted/`, `queue/.poster.lock`. `git check-ignore` confirms none of these are ignored.
- **What:** The ledger and the manifest are both repo files that the Stop hook commits. A repo restore, checkout or rebase recovery reverts both of them together. There is precedent for this in this repo: the repo-restore wipe and the watchdog's stuck rebase. After a revert, a `posted` platform reads `pending` with no ledger row, and it reposts. The lock file also gets committed.
- **Fix (S):** move the ledger to `%LOCALAPPDATA%\jarvis\ai-baby-reels\poster-state.jsonl`, outside git, and keep a copy in `logs/` for visibility only. Add `queue/.poster.lock` to `.gitignore`. Treat a ledger `posted` row as authoritative over the manifest (it already is).
- **Effort:** S

#### [P2-3] The two-key live switch can be thrown by one actor in one command
- **Where:** `lib.mjs:39-41`, `flag(k) = (process.env[k] ?? secret(k)) === "1"`.
- **What:** Both keys can come from the process environment, and the environment overrides the file. Once credentials exist, any agent can run `NAPTIME_ALLOW_POST=1 NAPTIME_ENABLE_YOUTUBE=1 node run.mjs` and post live, with nothing touched on Kenneth's side.
- **Fix (XS):** the environment may only turn things off. On is decided by Kenneth's file.
  ```js
  export function flag(k) { return secret(k) === "1" && process.env[k] !== "0"; }
  ```
  An honest limit: agents can write `%LOCALAPPDATA%` too. There is no OS-level boundary between agents and Kenneth on this box. This fix moves the switch from a throwaway env var to a deliberate edit of the secrets file, which is a visible act.
- **Effort:** XS

#### [P2-4] The analytics puller holds posting tokens, and its scopes don't match its API calls
- **Where:** `build/growth/pull.mjs:77-91`. It reuses `YT_REFRESH_TOKEN` (minted `youtube.upload` only), `IG_ACCESS_TOKEN` (content_publish) and `FB_PAGE_TOKEN` (manage_posts). The header says "Read-only API scopes".
- **What:** YouTube Analytics `v2/reports` needs `yt-analytics.readonly`, and `channels?mine=true` needs `youtube.readonly`. The upload-only token will 403. IG insights need `instagram_business_manage_insights`, and FB video insights need `read_insights`. SETUP grants neither, so those per-metric calls fail into empty cells (NO-READ, which is at least not fake zeros). The likely "fix" is re-consenting with the broad `youtube` scope (delete and manage) for one token. That would widen the posting token, and the reader would then hold it.
- **Fix (S):** a separate read-only Google refresh token. Add `get-youtube-token.mjs --read` to mint `YT_READ_REFRESH_TOKEN` with `yt-analytics.readonly youtube.readonly`, and have pull.mjs use only that. For Meta, add the two insights permissions to the existing tokens (Meta has no cheap read-only split; accept it). Fix the header comment so it stops claiming read-only.
- **Effort:** S

#### [P2-5] The generation path ignores the kill files and logs estimates as spend
- **Where:** `pipeline/lib/spend.mjs` `guardedSpend`. `vendors/video.mjs:81,121` returns `usd: this.estimateUsd(durS)`, and the per-second rates are marked "ESTIMATE ... UNVERIFIED".
- **What:** (a) `queue/PAUSE` stops posting but not paid generation, so there is no spend kill switch. (b) `spend.log` records the estimate, not the billed amount. If Omni really costs 3x the $0.15/s guess, the $150 guard lets about $450 through. (c) Two concurrent `make.mjs` runs both precheck and then both spend (a TOCTOU race). There is no lock.
- **Fix (S):** at the top of `guardedSpend`, `if (fs.existsSync(path.join(ROOT,"queue","PAUSE")) || fs.existsSync(path.join(ROOT,"queue","PAUSE.spend"))) throw new Error("SPEND GUARD: PAUSE present")`. Take an `fs.openSync(spend.lock,"wx")` around precheck, call and append. After the first paid clip, replace the estimate with the measured rate and reconcile against the vendor invoice weekly. The vendor-side caps in P1-4 are what actually bound the loss.
- **Effort:** S

### P3 - backlog

#### [P3-1] Unvalidated paths and ids from agent-written specs and manifests
- **Where:** `make.mjs:268-270` (`spec.music.track` joined unchecked, so `..\..\..` traversal copies any local file into `renders/<id>/audio/bed.mp3`, which can then be mixed into a public video). `pull.mjs:125,144` (manifest `post_id` interpolated into Graph URL paths). `post.mjs:104` (queue-dir check is `startsWith` with no separator, so `queue-x/` passes).
- **Fix (XS each):** `if (!/^[A-Za-z0-9._-]+\.mp3$/.test(spec.music.track)) throw ...`. Check `post_id` against `/^[0-9_]+$/` (Meta) or `/^[A-Za-z0-9_-]{11}$/` (YT). Use `isInside()` from lib.mjs for the queue check.

#### [P3-2] Credentials go to vendor-returned URLs, and Remotion is spawned with `shell: true`
- **Where:** `vendors/video.mjs:76,111,115` (Gemini key goes to `fileUri`, FAL key goes to `status_url`/`response_url`). `adapters.mjs:176` (FB token goes to `upload_url`). `make.mjs:293` (`shell: true`, safe today only because `id` is pattern-locked).
- **Fix:** pin the hosts before attaching credentials (`generativelanguage.googleapis.com`, `queue.fal.run`, `rupload.facebook.com`). Spawn Remotion with `shell: false` (`spawnSync("cmd.exe", ["/d","/s","/c", remotionBin, ...args])` or the node entry directly).

#### [P3-3] Small robustness gaps in the poster
- **Where:** `post.mjs:233` (global `PAUSE` is checked once per tick, not again between platforms during a 10-minute IG poll). `refresh-ig-token.mjs:15` and `get-youtube-token.mjs:28` write tokens via `String.replace` with a string replacement (a `$&`/`$1` in a token would corrupt `secrets.env`). The sha256 check and the upload read are separate opens (TOCTOU on renders/).
- **Fix:** call `pausedGlobal()` inside the platform loop. Use `txt.replace(re, () => line)`. Hash the buffer that actually gets uploaded.

## Not checked

- Live API behavior. Every request shape marked UNVERIFIED (Blob REST, IG refresh header form, FB `is_ai_generated`, Buffer GraphQL, Omni/fal response shapes) was read, not exercised. There are no credentials, by design.
- `jarvis-reels/stills.mjs` (Cloudflare FLUX path, free, outside the venture folder) and the Remotion composition `src/napIndex.ts`.
- Kenneth's console state: the Meta app mode, the Vercel Blob store's team/ownership, GCP billing on the mercedes project, and the ElevenLabs plan overage setting.
- The auto-commit Stop hook's own exclude logic. I relied on `git check-ignore` plus the venture `.gitignore`.
- GitHub Dependabot/code-scanning/secret-scanning were not pulled. The venture code has zero npm dependencies, and the local history grep came back clean.
- The task named `poster/`, but no such directory exists. The poster is `build/distribution/`, and that is what was audited.

## For Vision (knowledge-gap topics)

- Check what the sink actually consumes, not what you validated: integrity checks that pin a local artifact (hash, realpath) while the publish call fetches a different reference (remote URL, cached container), plus self-asserted approval fields versus approvals bound to the artifact  [ultron other 2026-11-04 P1]
- Fail-closed design for budget and time-boxed controls: what a spend guard must do when its window or config expires, why an app-side estimate ledger is not a cap, and how vendor-side hard quotas (GCP API quota limits vs budget alerts) bound loss  [ultron other 2026-11-04 P1]

## Next pass

1. Re-verify P1-1..P1-4 after the fixes. The P1-1 probe script is trivial to rerun: set `public_url` on a scratch fixture, dry-run, and assert REFUSED. Then a supervised first live post per platform with `YT_PRIVATE_ONLY=1`.
2. Audit whatever writes `queue/*.post.json`. It does not exist as code yet: the contract says "distribution", but there is no writer script, which means an agent hand-writes manifests. That writer is now the most security-relevant component in the venture.
