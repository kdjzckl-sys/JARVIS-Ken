# Queue contract: folders, files, lifecycle, manifests, analytics

Root: `C:/Users/lionelke/Downloads/JARVIS/os/forge/ventures/ai-baby-reels/` (written `<root>` below). All times are **America/New_York** and serialized as ISO 8601 with explicit offset (EST = `-05:00` from 2026-11-01). Compute "today" with `lib/day.mjs` (ET), never UTC.

## 1. Folder layout and ownership

```
<root>/
  STRATEGY.md  BRIEF.md  .gitignore
  spend.log                      # pipeline appends (JSONL)            [pipeline]
  contracts/                     # read-only for builders              [synthesis]
  characters/                    # anchors + registry.json             [pipeline]
    registry.json
    <char_id>/anchor.png  candidates/
  scripts/<reel_id>.json         # ReelSpec (contracts/reel-spec.schema.json)
                                 # created by creative; status fields advanced by pipeline
  renders/<reel_id>/             # GITIGNORED: never commit media      [pipeline]
    master.mp4  thumb.jpg  render.json  clips/<n>.mp4|png  audio/<n>.mp3  captions.srt
  queue/<reel_id>.post.json      # post manifest, one per reel         [distribution]
  queue/PAUSE  queue/PAUSE.<platform>   # kill switches (empty files)   [anyone; growth on strike]
  posted/<reel_id>.post.json     # manifest moved here when terminal   [distribution]
  rejected/<reel_id>.json        # specs that failed gate or review    [pipeline]
  channel/                       # account pack: names, bios, avatar, banner, secrets.env.example [channel-setup]
  analytics/metrics.csv          # append-only snapshots               [growth]
  analytics/recommendations.md   # weekly mix/format recommendations   [growth]
  logs/<lane>-YYYY-MM-DD.log
  build/<lane>/                  # each lane's code
```

Secrets are never under `<root>`: `%LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env` (YouTube OAuth client + refresh token, Meta app id/secret + IG user token + Page token, bucket keys, Buffer key, vendor keys). `channel/secrets.env.example` lists the variable names with no values.

## 2. Filename convention

- Reel id: `abr-YYYYMMDD-NN`, where the date is the planned first-post ET date and `NN` = `01`..`99` in slot order (`01` = 09:00 slot, `02` = 18:00 slot, `03+` = extra/test). Long-form: `abr-YYYYMMDD-LNN`.
- The id is the filename stem everywhere: `scripts/abr-20261107-01.json`, `renders/abr-20261107-01/master.mp4`, `queue/abr-20261107-01.post.json`.
- Ids are never reused. A rejected reel keeps its id in `rejected/`; its slot gets a new `NN`.
- Master: H.264 High, AAC 48 kHz stereo, 30 fps, 1080x1920 (shorts) or 1920x1080 (long-form), ≤ 60 s for shorts, ≤ 100 MB, faststart, no watermark, metadata (SynthID/C2PA) preserved.

## 3. Status lifecycle

ReelSpec `status` (in `scripts/<id>.json`; append to `status_history` on every change):

```
draft ──> scripted ──> gated ──> rendering ──> rendered ──> approved ──> queued ──> posted
             │            │           │             │            │
             └──> rejected└─> rejected└──> failed    └─> rejected └─> held (PAUSE / strike)
```

| Transition | Who | Rule |
|---|---|---|
| draft → scripted | creative | Schema-valid; voice_id may be null. |
| scripted → gated | pipeline (gate) | Hook ≤ 8 words; ≤ 2 `hero_clip` beats (shorts); Σ beat duration within ±15% of target; banned-hashtag and banned-word scan (see §6); `premise_key` not in last 30 specs; `similarity_max` ≤ 0.30 (word-3-gram Jaccard of lowercased, punctuation-stripped concatenated dialog vs each of the last 20 gated specs); compliance booleans all true (Sonnet low-effort judge; Opus high only on a flag). Else → `rejected/`. |
| gated → rendering → rendered | pipeline | Spend precheck (§7) before every paid call. Fill `render`, `beats[].generator`, `beats[].asset_path`, `cost`. One render at a time (RAM). On 3 failed attempts → `failed`. |
| rendered → approved | Kenneth for the first 20 reels (`reviewed_by: kenneth`); after that `auto-gate` (re-runs the compliance judge on the final transcript + 3 frames) | Kenneth approves by replying with ids; the approval is recorded by `approve.mjs`, which binds it to the spec hash (see §4); a rejection moves the spec to `rejected/` with a note. |
| approved → queued | distribution | Writes `queue/<id>.post.json` with per-platform schedule. |
| queued → posted | distribution | Set when the manifest moves to `posted/` (every enabled platform terminal). |
| any → held | anyone | `PAUSE` file present, a strike, or Kenneth's word. |

Per-platform status inside the manifest: `pending → posting → posted | failed | skipped | held | manual_due`. `failed` retries up to 3 times with 5 / 20 / 60 min backoff, then stays `failed` and logs. `manual_due` is the TikTok-by-hand state until Buffer is live; Kenneth or the poster flips it to `posted` with the URL.

## 4. Post manifest: `queue/<reel_id>.post.json`

The poster reads this file plus the master. It reads the spec for exactly one purpose: recomputing the approval hash (below). It decides nothing else from the spec.

**Approval is bound to the spec (Ultron P1, 2026-11-06).** `rendered -> approved` is done only by `build/distribution/approve.mjs <id>`, which sets `compliance.reviewed_by/reviewed_at`, then stores `compliance.approved_spec_sha256` = sha256 of the canonical spec (keys sorted, minus `status`, `status_history`, `updated_at` and the hash field itself). Setting `status: approved` by hand no longer works. `enqueue.mjs` refuses unless the stored hash equals the recomputed one, and copies it into the manifest as `approval.spec_sha256`. The poster recomputes it from `scripts/<id>.json` on every run and refuses the whole reel on any of: hash missing, manifest hash != spec hash, recomputed hash != manifest hash. Any edit to a spec after approval (dialog, caption, hashtags, beats, the render block) voids the approval; re-approve with `approve.mjs`, which also requires the master's sha256 to still match `render.sha256`.

New manifest fields: `"approval": {"spec_sha256": "<64 hex>"}` (required) and `"route": "upload-post" | "direct"` (a record of the route at enqueue time, informational only; the live route is `NAPTIME_ROUTE` in secrets.env, default `upload-post`). Under `upload-post` the TikTok entry is `route: "upload-post", status: "pending"` instead of `manual_due`.

**Poster trust boundary (Ultron P2, 2026-11-06).**
- Live switches (`NAPTIME_ALLOW_POST`, `NAPTIME_ENABLE_<PLATFORM>`, `NAPTIME_ENABLE_TIKTOK_BUFFER`, `NAPTIME_ROUTE`) are read from `%LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env` only. Process env and argv are ignored for them.
- The idempotency ledger is `%LOCALAPPDATA%\jarvis\ai-baby-reels\poster-state.jsonl`, not `logs/` in the repo. Events: `start`, `final_begin`, `posted`, `failed`, `ambiguous`, `cleared`.
- An ambiguous final upload step holds. If the last request of an upload (YouTube final chunk, IG `media_publish`, FB `finish`, Buffer `createPost`, or the whole Upload-Post request) ends in a timeout, transport error, 5xx, or a success with no id, the platform status becomes `held` and an `ambiguous` ledger event is written. It is never retried. A run that dies after `final_begin` and before a result is held the same way on the next tick. A human verifies on the platform, then runs `mark-posted.mjs` (it is there) or `clear-hold.mjs <id> <platform> --confirmed-not-posted` (it is not).
- Analytics uses its own read-only credentials (`YT_READ_REFRESH_TOKEN`, `IG_READ_TOKEN`, `FB_READ_TOKEN`) and never the posting tokens.

**Routes.** `upload-post` (default, Kenneth's pick B): one request per platform to Upload-Post with `is_ai_generated=true`; our poster keeps timing, caps, backoff, PAUSE files and the ledger. `direct`: the YT/IG/FB adapters, dormant. The Upload-Post request shape is UNVERIFIED against the live API (no account yet); Ultron audits it before any live flag is set.

```json
{
  "manifest_version": "1.0",
  "reel_id": "abr-20261107-01",
  "spec_path": "scripts/abr-20261107-01.json",
  "series": "nap-time-pod",
  "media": {
    "local_path": "renders/abr-20261107-01/master.mp4",
    "thumb_path": "renders/abr-20261107-01/thumb.jpg",
    "sha256": "<64 hex>",
    "duration_s": 24.2, "width": 1080, "height": 1920,
    "public_url": null,
    "public_url_expires_at": null
  },
  "made_for_kids": false,
  "disclosure": {
    "ai_generated": true,
    "caption_tag": "#AIgenerated",
    "first_line": "AI-generated comedy. Characters are fictional."
  },
  "approved_by": "kenneth",
  "approved_at": "2026-11-06T20:10:00-05:00",
  "approval": { "spec_sha256": "<64 hex, from approve.mjs>" },
  "route": "upload-post",
  "platforms": {
    "youtube": {
      "enabled": true,
      "title": "Baby CEO explains rent #shorts",
      "description": "AI-generated comedy. Characters are fictional.\n...\n#AIgenerated #shorts",
      "tags": ["ai comedy", "baby ceo"],
      "category_id": "23",
      "privacy": "public",
      "self_declared_made_for_kids": false,
      "contains_synthetic_media": true,
      "schedule_at": "2026-11-07T09:00:00-05:00",
      "status": "pending", "attempts": 0,
      "post_id": null, "url": null, "posted_at": null, "error": null
    },
    "instagram": {
      "enabled": true,
      "caption": "AI-generated comedy. ... #AIgenerated",
      "share_to_feed": true,
      "ai_label_api_set": false,
      "ai_label_manual_due": true,
      "schedule_at": "2026-11-07T09:00:00-05:00",
      "status": "pending", "attempts": 0,
      "container_id": null, "post_id": null, "url": null, "posted_at": null, "error": null
    },
    "facebook": {
      "enabled": true,
      "description": "AI-generated comedy. ... #AIgenerated",
      "is_ai_generated": true,
      "schedule_at": "2026-11-07T09:05:00-05:00",
      "status": "pending", "attempts": 0,
      "post_id": null, "url": null, "posted_at": null, "error": null
    },
    "tiktok": {
      "enabled": true,
      "route": "manual",
      "caption": "AI-generated comedy. ... #AIgenerated",
      "aigc_toggle": true,
      "made_for_kids": false,
      "schedule_at": "2026-11-07T09:00:00-05:00",
      "status": "manual_due", "attempts": 0,
      "post_id": null, "url": null, "posted_at": null, "error": null
    }
  }
}
```

Field rules:
- `schedule_at` is required per enabled platform, ET with offset. Default slots 09:00 and 18:00; FB offset +5 min to avoid concurrent uploads.
- YouTube `title` ≤ 100 chars, includes `#shorts` for 9:16; `description` first line = `disclosure.first_line`. Every caption/description on every platform must contain `#AIgenerated`; the poster refuses otherwise.
- `made_for_kids` must be `false` top-level and per platform where the field exists; the poster refuses on anything else.
- `route` for TikTok: `manual` | `buffer` | `api`. `api` stays unused until the TikTok audit passes.
- `public_url` is filled just before the IG call (venture-only bucket); the object is deleted after IG reports `FINISHED`, then both fields are nulled.
- Never post through `mcp__instagram` or any Kenneth personal token. Credentials come only from the venture `secrets.env`.

Poster loop (every 5 min, ET): exit if `queue/PAUSE`; for each manifest and platform with `status: pending` and `schedule_at <= now`, skip if `queue/PAUSE.<platform>`; post; write result fields back atomically (write temp, rename). When no platform is `pending|posting`, move the file to `posted/`.

## 5. Analytics row: `analytics/metrics.csv`

Append-only, UTF-8 without BOM, header once:

```
snapshot_at,reel_id,series,platform,post_id,hours_since_post,views,likes,comments,shares,saves,avg_view_duration_s,avg_pct_viewed,followers_gained,followers_total,cost_usd,source
```

- `snapshot_at` ET ISO with offset. `platform` ∈ `youtube|instagram|facebook|tiktok`. Unknown metrics are left empty, never 0.
- Snapshots at +1 h, +24 h, +72 h, +7 d after `posted_at`, plus a daily all-posts pull at 23:00 ET. `hours_since_post` rounded to 0.1.
- `cost_usd` = sum of `spend.log` rows for the reel (repeated on each row; dedupe by `reel_id` when summing).
- `source` ∈ `api|manual|buffer`.
- Account-level kill signal: growth writes `queue/PAUSE.<platform>` and a line in `analytics/recommendations.md` the same day any strike, restriction or demonetization notice appears.

## 6. Shared banned-term scan (gate and poster)

Reject if title, hook, dialog, caption, description or hashtags contain (case-insensitive): `kids`, `for kids`, `nursery`, `baby song`, `toddler songs`, `cocomelon`, `real baby`, `newborn`, any celebrity or real podcast name, `hurt`, `crying`, `danger`, `rescue`, `drown`, `falls off`, `bath`, `naked`, `beer`, `wine`, `vodka`, `gun`. Builders may extend the list in `build/<lane>/banned.txt`; never shrink it.

## 7. `spend.log` (JSONL, append-only)

```json
{"ts":"2026-11-05T11:02:13-05:00","vendor":"google","model":"gemini-omni-1.1-flash","reel_id":"abr-test-01","purpose":"acceptance_test","units":"6s","usd":0.60,"request_id":"<vendor id>"}
```

Precheck before every paid call: sum `usd` where `ts` < `2026-11-12T00:00:00-05:00`; refuse if sum + estimated cost > 150.00. Refuse any shorts reel whose running cost would exceed $3.00. Acceptance-test rows use `reel_id` `abr-test-NN`.
