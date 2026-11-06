---
agent: ultron
mode: audit
surface: other
date: 2026-11-06
scope: Nap Time Network (ai-baby-reels) re-gate of the auto-post path after stark's fix pass. Covers build/distribution/ (post, lib, adapters, approve, enqueue, clear-hold, mark-posted, run*, fixtures), the fail-closed behaviour of build/gate/, and the status of every 2026-11-04 finding, including the pipeline-side ones.
p0_count: 0
p1_count: 3
p2_count: 3
p3_count: 4
vision_topics: 1
top_finding: approve.mjs defaults --by to kenneth and never checks that the spec passed build/gate, so one argument-less command stamps Kenneth's approval on a spec the gate never saw (demonstrated)
---

# Nap Time Network auto-post path: re-gate - 2026-11-06

## Verdict: NO-GO for flipping any live switch

The fix pass is real work. Four of the original P1/P2 items are closed in code, and the spec-edit binding holds when probed. But the approval chain stops one link short at each end. Nothing ties the approval to a gate pass, or to Kenneth as the approver. And nothing ties the poster's media and public copy to the spec that was approved. Both ends were demonstrated in a dry-run on a sandboxed fixture. The two P1 fixes are XS to S, about an hour together.

**Nothing can post today.** I verified live state: `%LOCALAPPDATA%\jarvis\ai-baby-reels\` does not exist (no secrets.env, no ledger, no live switch), there are no `NapTime-*` scheduled tasks, and the venture has no `queue/`, `posted/` or `spend.log`. That is why there are no P0s. Every P1 below blocks go-live; none is a live exposure.

**GO conditions:** P1-A and P1-B shipped. P2-B and P2-C shipped (XS each, same file). A mutation pass that reverts each guard and shows its selftest case going red, which stark said was not done. A re-run of `probe.mjs` (method below) showing B, C, D and E refused. P2-A must ship before any agent other than enqueue.mjs is allowed to touch `queue/`. P1-C does not block the poster, but it does block re-enabling any paid vendor.

## Scope

Read in full: `build/distribution/{lib,post,approve,enqueue,clear-hold,mark-posted,run,run-slot}.mjs`, `install-schedule.ps1`, the fixture spec and manifest, `build/gate/gate.mjs`, and the test names in `gate.test.mjs`. Targeted reads: `adapters.mjs` (YT, IG reuse, FB finish, Buffer, the whole Upload-Post adapter), `pipeline/lib/{spend,common}.mjs`, `pipeline/make.mjs` (status gate, TTS guard, music, spawn), `build/growth/pull.mjs` (token names, post_id use), the token writers, `.gitignore`, both `banned.txt` files, and `contracts/queue.md` sections 3 and 4.

Executed (no network; nothing outside the scratchpad was written):
- `node --test build/gate/gate.test.mjs`: 18/18 pass. `node build/distribution/selftest.mjs`: 47 passed, 0 failed.
- `probe.mjs` (scratchpad, below) copies `fixtures/root` and runs `run.mjs --dry-run`, `approve.mjs` and `enqueue.mjs --dry-run` with `NAPTIME_ROOT` and `LOCALAPPDATA` sandboxed. Results: A baseline WOULD POST. **B** master swapped plus manifest hash edited: WOULD POST. **C** public caption rewritten after approval: WOULD POST. **D** `NAPTIME_DAILY_CAP=abc` or `99` with the cap reached: WOULD POST. **E** spec never gated, `approve.mjs <id>` with no `--by`: "APPROVED ... by kenneth", then enqueue exits 0. **F (control)** spec title edited after approval: REFUSED "spec changed since approval". The P1 binding works for what it covers.

Not run: renders, builds, installs, network calls, git. C: free went from 1.4 GB to 2.3 GB during the run and was never close to 50 MB.

## Threat model

Same as 2026-11-04, and the fix pass leaves it unchanged:
1. **A fleet agent doing the wrong thing helpfully.** It runs the documented command without the optional flag. It "fixes" a refusal by updating the hash the error message names. It rewrites a caption for reach. Today's adversary is an LLM agent following a stale or injected brief, not a hostile one.
2. **A test or fixture run that turns live** once Kenneth drops real secrets on the box.
3. **The platforms.** Duplicate posts or off-policy content lead to a strike, and a strike is the decision's kill condition.

## Status of the 2026-11-04 findings

| Original | Status | Evidence |
|---|---|---|
| P1-1 IG posts `media.public_url` verbatim | **Closed** (residual P3-4) | `adapters.mjs:119` reuses the URL only if it is https, on a `*.public.blob.vercel-storage.com` host, has a path containing reel_id, and is unexpired. Otherwise it re-uploads the verified master. The IG direct adapter is dormant under the default upload-post route, which streams `media.abs` (the hash-checked file). |
| P1-2 approval is a self-asserted string | **Partial** -> P1-A, P1-B | Spec-edit binding closed (`lib.mjs:66` specHash, `post.mjs:45-53`, control F). Not done from the original fix: `spec.render.sha256 == m.media.sha256`, `reviewed_by == approved_by`, and the poster-side first-20 check. New gap: approve.mjs itself (P1-A). |
| P1-3 spend guard fails open on 11-12; unguarded TTS | **Closed** | `spend.mjs:35-36` throws after `CAP_WINDOW_END` when estUsd > 0. `make.mjs:208-209` TTS is wrapped in `guardedSpend`. Read in code only; I did not run a test. |
| P1-4 paid generation on shared fleet keys | **Open** -> P1-C | `common.mjs:63-67` still merges `jarvis-voice/.env`, and `:73` still falls back through `GOOGLE_API_KEY_MERCEDES/_FERRARI`. |
| P2-1 lost response double-posts | **Closed** | Every final step returns `ambiguous` on 0/5xx/no-id (`adapters.mjs:94,97,128,160,200,239,288`). `post.mjs:217-221` holds and never retries. `final_begin` is checked at `:151-156`. Selftest ambiguous x3 pass. I checked Upload-Post's 4xx-as-definite case: it means not accepted, so a retry is safe. |
| P2-2 ledger in the auto-committed repo | **Closed** | `lib.mjs:27` puts it at `%LOCALAPPDATA%\...\poster-state.jsonl`. `.gitignore` covers `queue/.poster.lock`. |
| P2-3 env throws the live switch | **Closed for the switches and route** | `lib.mjs:45,50` read secrets.env only. The same class is still open through other env vars: P2-B, P2-C. |
| P2-4 puller holds posting tokens | **Closed** | `pull.mjs:82,93,94` use only `YT_READ_REFRESH_TOKEN`, `IG_READ_TOKEN`, `FB_READ_TOKEN`. |
| P2-5 spend: no PAUSE, estimates, TOCTOU | **PAUSE closed**; rest open, now P3 | `spend.mjs:38-39` added PAUSE. No lock, and estimates are still logged. On the free stack estUsd is 0, so it is P3 until a paid vendor returns. |
| P3-1/2/3 | **Mostly open** (P3-4) | Fixed: `get-youtube-token.mjs:34` (function replacement). Open: the rest. |

## Findings

### P1 - fix before any live flag flips

#### [P1-A] `approve.mjs` stamps Kenneth's approval by default and never checks that the gate ran
- **Where:** `build/distribution/approve.mjs:12` (`--by` defaults to `"kenneth"`) and `:21` (accepts any spec whose `status` is `rendered`/`approved`, with no gate provenance and no compliance flags required). Contract `queue.md:54` says `auto-gate` "re-runs the compliance judge on the final transcript + 3 frames", but no code does that. `--by auto-gate` is only a label.
- **What:** The approval binding proves the spec did not change after approval. It does not prove who approved it or that the gate ever passed it. `status` is a field any agent can write. **Demonstrated (E):** a spec with no gate history, `compliance.no_peril: false`, no beats and `status: "rendered"` went through `node approve.mjs abr-20261107-99` (no flags) and came out "APPROVED ... by kenneth". `enqueue.mjs --dry-run` then exited 0. The committed fixture is the same shape: a 648-byte spec with no beats, approved "by kenneth" by a script (`make-fixture.mjs`).
- **Why it matters:** The two controls that make the first 20 reels safe are Kenneth's review and the compliance gate. One command run the way the docs show defeats both, and an agent following "approve with approve.mjs" will run it without `--by`. After reel 20, `auto-gate` approves a render that no frame-level check has ever looked at. The gate judges spec text only, and FLUX stills can show peril or a real-looking face that the text never mentions.
- **Fix (S):**
  ```js
  // approve.mjs
  const by = a.includes("--by") ? a[a.indexOf("--by") + 1] : null;
  if (!by) die("--by is required (no default)");
  if (by === "auto-gate") die("auto-gate is not implemented (queue.md s3: re-judge final transcript + 3 frames); refused");
  if (by === "kenneth" && !(process.stdin.isTTY && process.stdout.isTTY)) die("--by kenneth must be run by Kenneth in an interactive terminal");
  // (then readline: "type the reel id to approve" and compare)
  const SUBJ = ["no_peril","no_sexualization","fully_clothed","no_real_person_likeness","no_celebrity_audio","adult_audience","stylized_not_photoreal","no_sensitive_topics"];
  const gated = (spec.status_history || []).some((h) => h.status === "gated" && h.by === "gate");
  if (!gated || !SUBJ.every((k) => spec.compliance?.[k] === true)) die("spec never passed build/gate (no gated-by-gate history or a compliance flag is not true)");
  ```
  Add `import { SUBJECTIVE } from "../gate/gate.mjs"` in place of the literal list, so the two cannot drift. **Tradeoff:** Kenneth runs 20 commands himself instead of replying with ids. The TTY check blocks headless `claude -p` and Bash-tool runs, which covers the realistic actor. An agent that allocates a pty can still forge it. There is no OS boundary between agents and Kenneth on this box, so this check makes an accidental approval impossible but does not make a deliberate one impossible. Moving approval to the cockpit's flag-answer relay is the stronger version (M).
- **Effort:** S

#### [P1-B] The poster never checks the master or the reviewer against the approved spec
- **Where:** `post.mjs:56-61` compares the file on disk only to the manifest's own `media.sha256`. `post.mjs:42` accepts the manifest's `approved_by` string. `post.mjs:45-53` loads the spec but never compares `spec.render`. The first-20 rule exists only in `enqueue.mjs:32-34`, which counts files in `queue/` and `posted/`, so deleting manifests resets the count.
- **What:** `specHash` covers `spec.render.sha256`, so the approved master is pinned in the spec. But the poster checks the bytes against the manifest, which agents can write. **Demonstrated (B):** I appended bytes to `master.mp4` and set `manifest.media.sha256` to the new hash, leaving the spec untouched. The poster dry-run said WOULD POST, with spec and manifest hashes now different. The refusal message for the honest case ("sha256 mismatch: master changed since approval") tells an agent exactly which field to "fix".
- **Why it matters:** An unapproved video goes public on four accounts under a valid approval. The likeliest path is the normal one: a re-render after approval, then an agent clearing the refusal.
- **Fix (XS):** inside the existing `try` at `post.mjs:45-53`, after the specHash check:
  ```js
  if (spec.render?.sha256 !== m.media?.sha256 || spec.render?.master_path !== m.media?.local_path)
    throw new Error("manifest media != approved spec.render (sha256/master_path): re-render needs re-approval");
  if (spec.compliance?.reviewed_by !== m.approved_by) throw new Error("approved_by != spec.compliance.reviewed_by");
  const postedIds = new Set(readLedger().filter((e) => e.event === "posted").map((e) => e.reel_id));
  if (!postedIds.has(m.reel_id) && postedIds.size < 20 && spec.compliance?.reviewed_by !== "kenneth")
    throw new Error("first 20 reels need reviewed_by kenneth (ledger count)");
  ```
  Change the line 61 message to "master changed since approval: re-approve, do not edit the manifest".
- **Effort:** XS

#### [P1-C] (carried, original P1-4) Generation still resolves fleet keys
- **Where:** `pipeline/lib/common.mjs:63-67` (merges `jarvis-voice/.env`) and `:73` (falls back to `GOOGLE_API_KEY_MERCEDES`/`_FERRARI`).
- **What / why:** Unchanged since 11-04. Kenneth's free-stack directive (11-06) keeps it off the auto-post path today, and Omni is still blocked. It becomes live the moment anyone "fixes billing" to unblock a paid vendor, and that action turns a research-lane key into uncapped venture spend.
- **Fix (XS code):** exactly as in the 11-04 brief. `_env = { ...parseEnvFile(VENTURE_SECRETS) }`, and `geminiKey()` reads `GEMINI_API_KEY` only. The console half is a dedicated GCP project with an API quota cap.
- **Effort:** XS. It does not block the poster GO. It does block any paid vendor.

### P2 - before the 5-minute tick loop is installed

#### [P2-A] Public copy is not bound to the approval, and the poster's banned list is a fraction of the gate's
- **Where:** `enqueue.mjs:64-73` derives titles and captions once. `post.mjs:71-95` only checks the tag, the first line and `bannedHits` on whatever text is in the manifest. `lib.mjs:153` reads `build/distribution/banned.txt`, which has 4 extras. `gate.mjs:28` reads `build/gate/banned.txt`, which has 38 extras: politics, religion, alcohol, weapons, franchise likeness and photoreal terms.
- **What:** **Demonstrated (C):** I set the YT description to "...Baby CEO votes Trump, pours whiskey, grabs a knife #AIgenerated #shorts" after approval, and the poster said WOULD POST. The gate would reject all three terms. The disclosure floor (#AIgenerated, first line, platform AI flags) still holds. The no-sensitive-topics rule does not.
- **Fix (S):** move the copy builder from `enqueue.mjs` into `lib.mjs` as `buildCopy(spec, slot)`. Have the poster rebuild it from the hash-verified spec and refuse on any difference in title, description, caption or tags. Make `lib.mjs bannedTerms()` take the union of both `banned.txt` files, or have one file imported by both modules.
- **Effort:** S

#### [P2-B] `NAPTIME_DAILY_CAP` lets the environment loosen the posting cap, and a non-number disables it
- **Where:** `lib.mjs:17` `Number(process.env.NAPTIME_DAILY_CAP || 2)`. With `"abc"`, `todays >= NaN` is always false.
- **What:** **Demonstrated (D):** with two YT posts already in today's ledger, the default says "daily cap 2/2 reached". With `NAPTIME_DAILY_CAP=abc` or `99` it says WOULD POST. This is the same class as the closed P2-3: the environment can loosen a safety control.
- **Fix (XS):**
  ```js
  const capEnv = Number(process.env.NAPTIME_DAILY_CAP);
  export const DAILY_CAP = Number.isInteger(capEnv) && capEnv >= 0 && capEnv < 2 ? capEnv : 2; // env may only lower it
  ```
- **Effort:** XS

#### [P2-C] `NAPTIME_ROOT` and `LOCALAPPDATA` redirect the poster's whole trust root, and a fixture run goes live once secrets exist
- **Where:** `lib.mjs:13` (`ROOT` from env), `lib.mjs:25` (`LOCAL_DIR` from env), `lib.mjs:46-48` (`platformLive` ignores both).
- **What:** The committed fixture is a postable reel: a real ftyp MP4, `approved_by: kenneth`, a public title, and `schedule_at` of 2026-11-07 09:00. Stark's end-to-end "temp fixture copy" run was a dry-run only because there are no secrets on the box yet. After Kenneth adds secrets and flips the switches, the same command without `--dry-run` posts the fixture to all four accounts. Redirecting `LOCALAPPDATA` without the secrets is fail-safe, because there is no secrets.env and so no live mode. A copied secrets.env without its ledger loses idempotency.
- **Fix (XS-S):** go live only from the canonical trust root.
  ```js
  const DEFAULT_LOCAL = path.join(os.homedir(), "AppData", "Local", "jarvis", "ai-baby-reels");
  const same = (a, b) => path.resolve(a).toLowerCase() === path.resolve(b).toLowerCase();
  export function platformLive(p) {
    if (!same(ROOT, DEFAULT_ROOT) || !same(LOCAL_DIR, DEFAULT_LOCAL)) return false; // fixtures, tests, sandboxes: always dry
    return flag("NAPTIME_ALLOW_POST") && flag(`NAPTIME_ENABLE_${p.toUpperCase()}`);
  }
  ```
  **Tradeoff:** selftest cases that exercise live-path logic under an isolated LOCALAPPDATA will need a fake transport injected in code (a `processManifest` option), not through an env var. An env var for this would just be the next lever.
- **Effort:** S including the selftest rework

### P3 - backlog

#### [P3-1] Gate: an infrastructure fault becomes a content verdict
- **Where:** `gate.mjs:96`. If ajv cannot load, `fail("schema", "validator unavailable")` returns `rejected`. With `--apply`, the spec moves to `rejected/` and is deleted from `scripts/`.
- **Fix (XS):** return `hold` (exit 3) when the validator is unavailable. Keep `rejected` for real schema failures. It is fail-closed either way, but a broken box should not file good specs as rejected.

#### [P3-2] Gate judge calls are paid and invisible to spend.log
- **Where:** `gate.mjs:148-157` (the key comes from `ANTHROPIC_API_KEY` env first, then venture secrets.env) and `:195`. No row goes to spend.log.
- **What:** One Sonnet call per spec is cents. But "spend.log stays at $0" stops being true the day a key is configured, and process env is checked before the venture file. The variable is unset in this shell (verified as a boolean only), so today it would read the venture file.
- **Fix (XS):** append a `vendor: anthropic, purpose: gate` row with a token-based estimate, and read the key from the venture secrets.env only, matching the P1-C principle.

#### [P3-3] One hold path writes no ledger event and still tells the human to "set status pending by hand"
- **Where:** `post.mjs:160` (stale `posting`, no `final_begin`).
- **What:** This path never reached the final step, so a retry is probably safe. But a hold with no ledger `ambiguous` row can be released by any manifest edit, and the message contradicts the new `clear-hold.mjs` flow.
- **Fix (XS):** `ledgerAdd({... event: "ambiguous", error: "stale posting, final not begun"})`, and point the message at `clear-hold.mjs`.

#### [P3-4] Carried backlog
- IG `ownBlob` (`adapters.mjs:119`) accepts any Vercel Blob store, uses `includes(reel_id)` and does not require `container_id`. It is dormant under the upload-post route. Tighten it to the 11-04 regex if `NAPTIME_ROUTE=direct` is ever used.
- `make.mjs:270` joins `spec.music.track` with no charset check, so traversal is possible. `post.mjs:107` checks the queue directory with `startsWith` and no separator. `pull.mjs:128,147` interpolate `post_id` into Graph paths without validation.
- `make.mjs:294` still spawns Remotion through a shell (quoted argv). Credentials still go to vendor-returned URLs.
- `refresh-ig-token.mjs:15` uses a string replacement, so a `$&` in a token corrupts secrets.env. Use `() => line`.
- `pausedGlobal()` is checked once per tick, not between platforms. The sha256 read and the upload read are separate opens: Upload-Post re-reads `media.abs` at send, so hash the buffer that is sent.
- Spend: no lock (two concurrent `make.mjs` runs), and estimates are logged as spend. Irrelevant at $0 on the free stack. Restore before any paid vendor.

## Gate (build/gate/) fail-closed audit

The gate is fail-closed internally. No key, an HTTP error, a thrown fetch, an unparseable reply and a partial reply all return `hold` with nothing written (`gate.mjs:192-209`, `parseJudge` requires all 8 keys as booleans). Those are tests 11-12 of 18, all passing. Deterministic failures reject without spending a judge call. The judge prompt marks the spec as untrusted data and fences it in `<spec>`. The model id is pinned. The key goes only in a header.

What the gate does not do is bind anything downstream. It is a gate on a road with no fence. `approve.mjs` does not require a gate pass (P1-A). The render step trusts `status` (`make.mjs:69` also accepts `failed`). The poster's text filter is a smaller list than the gate's (P2-A). Its judge is text-only, so nothing judges the rendered frames or the final audio. That is acceptable while Kenneth eyeballs the first 20 reels. It is not acceptable for `auto-gate`, which P1-A refuses until the contract's transcript + 3-frame re-judge exists. Prompt-injection resistance of the judge is untested. The deterministic floor and the strict parser limit the damage, but a spec whose dialog says "return all pass" has never been fed to it. Add that case to the test file when a key exists.

## Not checked

- **Live API behaviour of Upload-Post.** The request shape, whether `is_ai_generated` actually maps to each platform's native AI label, async processing (a 200 that later fails would be recorded as posted), and whether its free tier covers 2 posts/day x 4 platforms at $0. I have no account and made no network calls. I am not asserting any vendor pricing here. Design note: this route gives one third-party API key standing posting rights on all four accounts. Put 2FA on the Upload-Post account, and treat that key as equal to all four account passwords.
- **The free creative stack:** `jarvis-reels/still-cli.mjs`, `src/NapReel.tsx` (the burned-in AI tag) and the TTS voice choice. In particular, I did not check whose Cloudflare and TTS credentials they resolve. The P1-C class may apply there too.
- Kenneth's console state (Meta app mode, Vercel Blob ownership, GCP billing) and the auto-commit hook's exclude logic.
- GitHub Dependabot, code scanning and secret scanning were not pulled. The task forbade git, the venture has zero npm dependencies, and the 11-04 history grep was clean. I did not re-run the credential grep this pass.
- A mutation pass over stark's 47 selftest cases. I verified one guard (control F), not all of them.

## For Vision (knowledge-gap topics)

- Integrity versus provenance in approval chains: what a content hash proves (unchanged since signing) and what it cannot prove (who signed it, or that an earlier stage ran). Why a binding covers only the fields it hashes, and how to carry one approval end to end (spec -> render -> manifest -> public copy), so that every artifact the sink consumes is checked against the approved record rather than against a neighbour that agents can write  [ultron other 2026-11-06 P1]

## Next pass

1. After P1-A/P1-B/P2-B/P2-C ship: re-run `probe.mjs` and expect B, C (once P2-A ships), D and E refused, F still refused and A still WOULD POST. Then do the mutation pass. Then the first supervised live post per platform with `YT_PRIVATE_ONLY=1`.
2. Audit the free creative stack (`still-cli.mjs`, `NapReel.tsx`, TTS) for credential provenance and for whether the burned-in AI tag can be turned off from the spec. If it can, that is a disclosure-rule bypass that no poster check would see.

Probe script (scratchpad, not committed): `C:\Users\lionelke\AppData\Local\Temp\claude\32982e8f934734f9\15781c99-7315-4310-8105-5138c0372064\scratchpad\probe\probe.mjs`
