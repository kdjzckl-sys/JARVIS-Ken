# Resume point (paused 2026-11-04 on Kenneth's word: "stop continue after i update my computer")

**Done:**
- WF1 research, run `wf_ba18d27e-07d`. Five Sonnet lanes went into `research/`, and one Opus synthesis wrote `STRATEGY.md` and `contracts/`.
- The verdict is GO-NARROWED. The concept is Nap Time Network.
- The authorization is `decisions/2026-11-04-ai-baby-reels-autonomous.md`.

**Blocked on:** C: had 0.04 GB free and 2.55 GB of RAM free.
- Don't launch writes until C: has at least 5 GB free. Check with `Get-PSDrive C`.
- The biggest safe win is the 12.4 GB at `C:/Windows/SoftwareDistribution/Download`. Clear it with Settings → Storage → Temporary files → Windows Update Cleanup.

**Next step (as of 2026-11-04, after WF2 + integrator; full detail in `LAUNCH.md`, status AMBER, $0 spent):**
- **Kenneth first.** Do LAUNCH.md actions 1-4:
  - Free C: to 5 GB or more.
  - Re-style Barry and file a decision note. He reads as a studio-franchise lookalike.
  - Buy one vendor through a NEW GCP project with a quota cap, or through fal. Never turn on billing for the Mercedes key.
  - Buy ElevenLabs Starter and add its `sk_` key to the venture `secrets.env`.
- **Then WF3, the fix + gate pass.** It needs Kenneth's purchases first:
  - **Gate lane:** write `build/gate/`, the Sonnet compliance judge that moves scripted → gated.
  - **Vendor acceptance test:** `node pipeline/acceptance.mjs`, $10 or less.
  - **Characters and creative:** re-anchor Barry, swap `auctus-bed.mp3` for a venture music bed, and trim dialog to the measured 1.8 words/s.
  - **Ultron fix pass:**
    - P1: bind approval to the spec. This needs a `contracts/queue.md` §4 change.
    - P2: an ambiguous final upload step holds instead of re-posting.
    - P2: move the ledger to `%LOCALAPPDATA%`.
    - P2: the live switch can only be thrown from `secrets.env`.
    - P2: a separate read-only token for analytics.
  - **Then Ultron re-audits.**
- **Then render 6, Kenneth reviews, and the first posts go out by hand.** Approved reels go out through `node build/distribution/enqueue.mjs <id>`, then YouTube private-only first.

**Posting route: Kenneth picked B, one scheduler for all four platforms (2026-11-04).**
- **Leading candidate: Upload-Post.** Its docs map one `is_ai_generated` flag to TikTok `is_aigc` and YouTube `containsSyntheticMedia`, which covers our AI-label compliance rule natively. Paid plans start around $24/mo (around $16/mo billed annually) with unlimited API uploads and per-account daily caps, for example 15/day on TikTok. The free tier gets a 403 on TikTok.
- **Fallback: Publer Business.** About $21/mo for 3 accounts plus $7 per extra account, so about $28/mo for 4. The API covers YT, TikTok, IG and FB Reels. The AI-label fields are UNCONFIRMED.
- **Rejected: Metricool.** Its API needs the Advanced plan, at about $118–147/mo.
- **Before Kenneth pays:**
  - Confirm on upload-post.com/pricing that the plan covers all 4 platforms plus TikTok direct-post.
  - Ultron audits the integration (CLAUDE.md §6).
- **Effect on WF3:**
  - **Poster:** gets an `upload-post` adapter. The YT/IG/FB direct adapters stay as a dormant fallback.
  - **Ultron findings that no longer matter:** IG Blob hosting, YT private-only, Meta app. The approval-binding P1, the ledger location and the live-switch P2s still apply.

**Ultron fix pass applied 2026-11-06 (Stark, free stack, $0, dry-run only; awaiting Ultron re-audit):**
- P1 approval bound to the spec: `build/distribution/approve.mjs` stores `compliance.approved_spec_sha256`; `enqueue.mjs` and the poster recompute it and refuse on any spec edit. Contract in `contracts/queue.md` §4; schema gained the optional hash field.
- P2 ambiguous final upload step holds (`ambiguous` ledger event, `clear-hold.mjs` / `mark-posted.mjs` to release).
- P2 ledger moved to `%LOCALAPPDATA%\jarvis\ai-baby-reels\poster-state.jsonl`.
- P2 live switches and `NAPTIME_ROUTE` read from `secrets.env` only.
- P2 analytics uses `YT_READ_REFRESH_TOKEN` (`get-youtube-token.mjs --read`), `IG_READ_TOKEN`, `FB_READ_TOKEN`, never the posting tokens.
- Upload-Post adapter added (`uploadPost` in `adapters.mjs`), the default route, dry-run only. Request shape UNVERIFIED (no account). Direct YT/IG/FB adapters dormant behind `NAPTIME_ROUTE=direct`.
- Tests: `node build/distribution/selftest.mjs` 47/47, `node --test build/gate/gate.test.mjs` 18/18, `node build/growth/selftest.mjs` all pass.

**Open asks to Kenneth:**
1. Buy ElevenLabs Starter ($5/mo) and $10–20 of video credits (new GCP project with a quota cap, or fal.ai).
2. Create the 4 accounts per `channel/ACCOUNT-SHEET.md`. The YouTube handle is `@naptimenetworktv`.
3. Free C: back to 5 GB or more. It was 3.1 GB.
4. Approve the Upload-Post purchase once Ultron clears it.

**WF3 is held** until free RAM is at least 1.5 GB (it was 945 MB at 46% battery) and items 1 and 2 are done.

## 2026-11-07: "like real people talk" voice pass (JARVIS)
Kenneth: "the reels should be like real people talk but its ai". He okayed the A/B (ai-job-security-channel/renders/voice-test/3-baby-L01-*).
- Dialog: L01 to L05 got a spoken pass (111 lines, contractions and natural phrasing; jokes, numbers and callbacks kept). Schema and gate pass on all five.
- pipeline/lib/dialog.mjs: runs of consecutive lines between 2 characters (narrator excluded, max 8) are voiced as ONE Gemini multi-speaker call. A DP split then cuts the run back per beat, scoring pause length, character share and pauses per sentence. If the cut fails its check, those beats are voiced one by one.
  - gemini-3.8 TTS wants per-turn parts with `speechMetadata.speaker`.
  - It rejects systemInstruction and untagged notes, so the naturalness lives in the text.
- make.mjs: every line gets the sitcom talk direction (TALK_VERSION is in the cache key). A spoken still beat now lasts its line plus a 0.35 s end gap (min 1.2 s), not its planned duration_s; the padding was the dead air. `--voice-only` voices and stops.
- Effect: L01 clip 1 is 23.1 s of speech (the old render was 45 s). The long-forms will come out much shorter than duration_target_s; that's expected, since the target was the padded plan.
- Free quota: about 96 TTS calls for all five long-forms (278 line by line). Queued as abr-*-talk (orders 52, 53, 61-65). Renders wait on the 5 GB disk floor, which needs a reboot to shrink the pagefile.
