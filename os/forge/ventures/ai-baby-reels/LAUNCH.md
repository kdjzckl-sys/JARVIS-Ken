# Nap Time Network: launch status (integrator, 2026-11-04)

**Overall: AMBER, not postable yet.** Script → render → manifest → poster works end to end in dry-run. Three things block a public post:

- No paid video vendor.
- Barry's design reads as a franchise lookalike.
- Ultron NO-GO, with one P1 still open.

Spend so far: **$0.00**. No `spend.log` exists.

## Lane status (proven = executed here)

| Lane | Status | Evidence |
|---|---|---|
| Creative | GREEN | 20/20 specs pass the schema and `validate.mjs`. `make.mjs --dry-run` passes the gate at $0.00 and writes nothing. |
| Pipeline | AMBER | Free path renders: 22.0 s, 1080x1920, H.264/AAC 48k, 6.2 MB. Paid path unproven: Gemini has no billing; the ElevenLabs key is a key ID. Nothing promotes scripted → gated. |
| Characters | RED | I viewed the anchor and frames. Barry's pinstripe suit, red tie and tuft read as a studio character. Bare feet. Hair drifts between beats. |
| Channel | AMBER | Avatar, banner and cover exist. No Barry art. Use YT `@naptimenetworktv`. |
| Poster | AMBER | Real render → `enqueue.mjs` → `run-slot --dry-run` returns WOULD POST on YT, IG and FB and writes the TikTok outbox, with 0 refusals. Selftest 20/20. |
| Growth | GREEN (code) | Selftest passes. No live pull yet (no tokens). |
| Spend guard | GREEN | Refuses a $3.50 reel and a $151 total. Refuses after 11-12 and on `PAUSE.spend`. |

**Claimed, not proven:** vendor request shapes and prices, ElevenLabs TTS, every live HTTP call, Meta insight metric names.

## Fixed this pass

- **New `build/distribution/enqueue.mjs`** covers approved → queued. It requires all of:
  - spec status `approved`;
  - `reviewed_by` set (kenneth for the first 20);
  - sha256 matching the master;
  - `made_for_kids` false.
- **Ultron P1, foreign `public_url`:** IG now reuses only its own unexpired Blob URL. Proven with a poisoned manifest.
- **Ultron P1, spend:**
  - The guard fails closed after the cap window and on PAUSE.
  - `make.mjs:209` TTS is now guarded.
- **Other:**
  - `.gitignore` covers the poster lock and `*.tmp`.
  - Added `channel/secrets.env.example`.

## Still broken

1. **P1, approval binding.** The poster trusts the manifest's `approved_by`. queue.md §4 forbids it from reading the spec, so this needs a contract change.
2. **P1, fleet key.** Never enable billing on the Mercedes project. Use a venture `GEMINI_API_KEY`; the code already prefers it.
3. **No gate lane.** There is no compliance judge.
4. **1-in-5 cap.** STRATEGY allows 1 stills-only post in 5. Without a vendor, the queue starves.
5. **Duration.** At the measured 1.8 words/s, dialog runs 13-18% over target.
6. **Music.** All 20 specs use the Auctus brand bed.
7. **P2s open:**
   - A lost final response can double-post.
   - The ledger lives in the repo.
   - An env var can flip the live switch.
   - Growth reuses the posting tokens.

## Kenneth's actions, in order

1. Free C: to 5 GB or more with Windows Update Cleanup. It has 3.1 GB now. **10 min**
2. Re-style Barry: no pinstripe suit or red tie, always shod. File a decision note. **5 min**
3. Make one purchase. **20 min**
   - **Option A:** a NEW Google Cloud project with billing, an API quota cap and $10-20. Put `GEMINI_API_KEY` in `%LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env`.
   - **Option B:** $10-20 on fal.ai, as `FAL_KEY`.
4. ElevenLabs Starter ($5/mo): add the `sk_` key as `ELEVENLABS_API_KEY`, then run `node pipeline/voices.mjs`. **10 min**
5. Create YouTube, IG pro, the FB Page and TikTok, with 2FA, per `channel/ACCOUNT-SHEET.md`. **40 min**
6. Google OAuth (SETUP §2): publish to production, then run `get-youtube-token.mjs`. **20 min**
7. Meta app, IG Login and the Page token (SETUP §3-4). **30 min**
8. Venture Vercel Blob token. **5 min**
9. Review 6 reels. Approve with `status: approved` and `compliance.reviewed_by: kenneth`. **15 min**
10. Buffer for TikTok: yes or no. **1 min**
11. After Ultron GO: run `install-schedule.ps1`. **2 min**

Total: about 2 h 40 min.

## Go-live sequence

1. Gate the specs.
2. Run `make.mjs`, one render at a time (1.5 GB RAM or more, about 8 min each).
3. Kenneth approves.
4. Run `enqueue.mjs <id>`.
5. Run `run.mjs --dry-run`.
6. First YouTube post by hand with `YT_PRIVATE_ONLY=1`; confirm in Studio.
7. FB, then IG, by hand. TikTok from the outbox, then `mark-posted.mjs`.
8. Ultron re-audit returns GO.
9. Install the schedule for the 09:00 and 18:00 ET slots.

## Day by day

- **11-05:** K does actions 1-4. Build the gate judge, run the ≤$10 vendor test, re-anchor Barry, swap the music bed, and do the Ultron fix pass.
- **11-06:** K does actions 5-8. Render 6. Ultron re-audits.
- **11-07:** K reviews (action 9). First post at 18:00 by hand: YouTube private, then public, then FB and IG. TikTok by hand.
- **11-08:** If GO, install the schedule. Post at 09:00 and 18:00. Render 4 more.
- **11-09 and 11-10:** 2 posts a day. K reviews 10 min a day or less. Analytics pull at 23:00.
- **11-11:** Day-7 read; it is a 4-day pace check and doesn't bind. K sets the monthly budget and a new cap window. Paid calls stop on 11-12 without it.

## Open risks

Barry IP strike · stills-only inauthentic flag · double-post · ledger revert on repo restore · 1-2 GB RAM (8-min renders) · day-14 kill check 11-18 (under 50k views parks it).
