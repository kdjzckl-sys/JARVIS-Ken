# Poster SETUP (Kenneth's clicks)

Nothing posts until you do this AND flip the flags in section 7. Until then every run is a dry-run.
Facts marked **UNVERIFIED** were written from documentation memory and have not been exercised against the live API. Check them on first live use with a private/test post.

All secrets go in one file, outside the repo (the repo auto-commits):

`C:\Users\lionelke\AppData\Local\jarvis\ai-baby-reels\secrets.env`  (plain `KEY=value` lines, no quotes needed)

Never put a venture credential anywhere else. Never use the existing `mcp__instagram` token, `jarvis-mcp-instagram/.env`, or any personal Meta/Google token. This venture gets its own apps.

## 0. Route and trust boundary (2026-11-06, Ultron fix pass)

- **Route B is the default.** The poster sends one request per platform to Upload-Post (`UPLOADPOST_API_KEY`, `UPLOADPOST_USER`, optional `UPLOADPOST_FB_PAGE_ID`). The request shape is **UNVERIFIED** (no account, no call ever made); Ultron audits it before any live flag. Setting `NAPTIME_ROUTE=direct` in `secrets.env` revives the dormant YT/IG/FB sections below. In dry-run the poster never touches the network on either route.
- **Live switches come from `secrets.env` only.** `NAPTIME_ALLOW_POST`, `NAPTIME_ENABLE_*`, `NAPTIME_ROUTE`: process env and argv cannot throw them.
- **The ledger is `%LOCALAPPDATA%\jarvis\ai-baby-reels\poster-state.jsonl`**, outside the repo.
- **Ambiguous final upload step = hold.** Check the platform, then `node mark-posted.mjs <id> <platform> <url>` if the post is there, or `node clear-hold.mjs <id> <platform> --confirmed-not-posted` if it is not.
- **Approval is bound to the spec.** `node approve.mjs <id>` (rendered -> approved) stores the spec hash; edit the spec afterwards and `enqueue.mjs` and the poster refuse until you re-approve.
- **Analytics has its own read-only tokens**: `node get-youtube-token.mjs --read` writes `YT_READ_REFRESH_TOKEN`; Instagram/Facebook use `IG_READ_TOKEN` / `FB_READ_TOKEN`. Growth never reads the posting tokens.

## 1. Variable names (what the poster reads)

```
# YouTube
YT_CLIENT_ID=            YT_CLIENT_SECRET=        YT_REFRESH_TOKEN=     # token written by get-youtube-token.mjs
YT_PRIVATE_ONLY=0        # set 1 to force every upload private (see section 2, audit)
# Instagram (Instagram API with Instagram Login)
IG_USER_ID=              IG_ACCESS_TOKEN=         # long-lived, 60 days
# Facebook Page
FB_PAGE_ID=              FB_PAGE_TOKEN=           # non-expiring Page token
# Temporary public host for IG (and Buffer) - venture-only Vercel Blob store
BLOB_READ_WRITE_TOKEN=
# TikTok scheduler, only if route = buffer
BUFFER_API_KEY=          BUFFER_CHANNEL_ID=
# Live switches (all default off)
NAPTIME_ALLOW_POST=0
NAPTIME_ENABLE_YOUTUBE=0  NAPTIME_ENABLE_INSTAGRAM=0  NAPTIME_ENABLE_FACEBOOK=0  NAPTIME_ENABLE_TIKTOK=0
NAPTIME_ENABLE_TIKTOK_BUFFER=0
```

## 2. YouTube (Google Cloud project + OAuth client)

1. Sign in to console.cloud.google.com as the Google account that owns the Nap Time Network channel. Create project `naptime-poster`.
2. APIs & Services > Library > **YouTube Data API v3** > Enable.
3. APIs & Services > OAuth consent screen > User type **External** > app name `Nap Time Poster`, your email as support and developer contact > Scopes: add only `.../auth/youtube.upload` > Test users: add the channel-owner Google account > Save.
4. **Move the app from Testing to In production** (OAuth consent screen > Publish app). Reason: while the app is in Testing, Google expires its refresh token after **7 days**, and the 09:00/18:00 tasks would silently start failing. In production without verification the consent screen shows an "unverified app" warning; click Advanced > continue. This is fine for a single-user app (100-user cap).
5. Credentials > Create credentials > OAuth client ID > Application type **Desktop app** > Create. Copy Client ID and Client secret into `secrets.env` as `YT_CLIENT_ID` and `YT_CLIENT_SECRET`.
6. In a terminal in `build/distribution/`: `node get-youtube-token.mjs`. A browser opens, sign in as the channel owner, approve. `YT_REFRESH_TOKEN` is written into `secrets.env`; it is never printed.

**Unverified-project rule and audit.** YouTube has restricted videos uploaded through `videos.insert` by API projects that have not passed an API compliance audit: they may be locked to `private` regardless of the requested privacy (long-standing policy for projects created after 2020-07-28). STRATEGY.md notes a 2026-11-02 change allowing public uploads from unverified projects; that is **UNVERIFIED** here. The poster does not assume either:
- If the first upload comes back private, the poster records it in the manifest `error` field as a NOTE (`YT forced privacy public -> private`) and the video stays private until you flip it in YouTube Studio by hand (30 seconds) or the audit passes.
- Safe first run: set `YT_PRIVATE_ONLY=1`, post one reel, confirm it lands in Studio, then flip to 0.
- To lift the restriction, file the **YouTube API Services - Audit and Quota Extension Form** (search that title; it is on the YouTube API Services support site) for project `naptime-poster`. Say: single-owner automation, uploads our own original scripted animated comedy, 2 videos/day, scope `youtube.upload` only, no user data stored. Review takes days to weeks.
- Quota: default 10,000 units/day, `videos.insert` costs 1,600 -> about 6 uploads/day. We use 2. Thumbnails cost 50.
- `containsSyntheticMedia: true` (altered/synthetic disclosure) and `selfDeclaredMadeForKids: false` are sent on every upload; the poster refuses to send otherwise.

## 3. Instagram (Meta app, Instagram API with Instagram Login)

Prereq: the venture Instagram account (`@naptimenetwork` or whatever you got) must be a **Professional account** (Creator or Business): Instagram app > Settings > Account type and tools > Switch to professional.

1. developers.facebook.com > log in with a Facebook account that is NOT required to be personal-branded (use the venture login if you made one) > My Apps > Create App > use case **Other** > type **Business** > name `Nap Time Poster`.
2. App dashboard > Add product **Instagram** > **API setup with Instagram login**.
3. Roles > add the venture Instagram account as an **Instagram Tester**. Then in the Instagram app: Settings > Apps and websites > Tester invites > Accept.
4. Back in API setup with Instagram login > step 1 **Generate access tokens** > Add account > log in as the venture account > grant. Required permissions: `instagram_business_basic` and `instagram_business_content_publish`. Copy the token (this is already the long-lived 60-day token on current dashboards; if it shows a short-lived one, exchange it via the same page's instructions) into `IG_ACCESS_TOKEN`. Copy the account's Instagram user ID shown next to it into `IG_USER_ID`.
5. Standard Access is enough because the app only publishes to accounts that hold a role on the app (the tester). No App Review needed for that. Keep the app in Development mode.
6. **Refresh:** the token lives 60 days. `node refresh-ig-token.mjs` renews it (**UNVERIFIED** header form; if it errors, regenerate in step 4). Put a calendar reminder at day 45. An expired token makes Instagram posts fail with an OAuth error; YouTube and Facebook are unaffected.
7. **AI label:** the Instagram API has no verified field for the "AI info" label. The poster opens the caption with "AI-generated comedy." and flags `ai_label_manual_due: true` in the manifest. You toggle "AI info" on the reel by hand after it posts (10 seconds). Meta may also auto-label via C2PA/SynthID metadata, which the poster never strips.
8. Limits: 2 posts/day is far under the cap (documented 50-100 API-published posts per 24 h; the exact figure conflicts across docs).

### Public URL host (needed by Instagram and Buffer)
Instagram fetches the video from a public HTTPS URL. The poster uploads the master to Vercel Blob, passes the URL, and **deletes the object in a `finally` block** after the container reaches a terminal state (also nulls `media.public_url` in the manifest). If a delete ever fails the log shows `BLOB ORPHAN, delete by hand: <url>`.
1. vercel.com > Storage > Create > **Blob** > name `naptime-tmp` > access **Public** > Create. Use a Vercel account/team for the venture, not the Auctus or Alt. Ego stores.
2. Copy the read-write token into `BLOB_READ_WRITE_TOKEN`.
(The REST shape used is from `@vercel/blob` 0.27.x: **UNVERIFIED** against the live API. Dry-run output shows the exact request.)

## 4. Facebook Page Reels (same Meta app)

1. Create the venture Facebook Page (Pages > Create new Page). You must be its admin.
2. In the same Meta app: Add product **Facebook Login for Business** (or "Facebook Login"). Keep the app in Development mode (admins/developers only; no review needed for your own Page).
3. Open Graph API Explorer (developers.facebook.com/tools/explorer), pick the `Nap Time Poster` app, **User Token**, add permissions `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `publish_video`, Generate Access Token, approve for the venture Page.
4. Exchange it for a long-lived user token: Access Token Debugger (developers.facebook.com/tools/debug/accesstoken) > select the token > **Extend Access Token**.
5. In Graph API Explorer with the long-lived user token, run `GET /me/accounts`. The entry for your Page has `id` -> `FB_PAGE_ID` and `access_token` -> `FB_PAGE_TOKEN`. A Page token derived from a long-lived user token does not expire (until you change your password or revoke the app).
6. The poster sends `is_ai_generated=true` on the finish call. Whether Meta accepts that parameter is **UNVERIFIED**: if it rejects it, the poster retries without it, records `toggle the AI label by hand in Meta Business Suite`, and the reel still posts.

## 5. TikTok (buy nothing)

TikTok's posting API is private-only until an app audit passes, so there is no direct adapter.
- **Default, `route: manual`.** At the scheduled time the poster drops `tiktok-outbox/<reel_id>/video.mp4`, `caption.txt`, `README.txt` into `build/distribution/tiktok-outbox/` and leaves the platform status `manual_due`. You: move video.mp4 to your phone, upload in the TikTok app, paste caption.txt, **turn on "AI-generated content"**, audience not made for kids, post. Then run `node mark-posted.mjs <reel_id> tiktok <https tiktok url>` (or edit the manifest).
- **Optional, `route: buffer`.** Needs a Buffer account with the TikTok channel connected (Essentials about $5/channel/mo; Ultron audit first, per STRATEGY). Set `BUFFER_API_KEY` and `BUFFER_CHANNEL_ID` in `secrets.env`, `NAPTIME_ENABLE_TIKTOK_BUFFER=1`, and change `route` to `buffer` in the manifest. The Buffer GraphQL call shape is **UNVERIFIED** and Buffer cannot set TikTok's AIGC toggle, so you confirm it in the TikTok app. Until the flag is on, a `buffer` route falls back to dry-run.

## 6. Where tokens land and how long they live

| Item | File key | Lifetime | Renew |
|---|---|---|---|
| YouTube refresh token | `YT_REFRESH_TOKEN` | no expiry once the app is In production; revoked if unused 6 months or you remove access | rerun `get-youtube-token.mjs` |
| YouTube access token | never stored | 1 h, minted each run | automatic |
| Instagram token | `IG_ACCESS_TOKEN` | 60 days | `refresh-ig-token.mjs` at day ~45 |
| Facebook Page token | `FB_PAGE_TOKEN` | non-expiring from a long-lived user token | redo section 4 if revoked |
| Blob token | `BLOB_READ_WRITE_TOKEN` | no expiry | rotate in Vercel |

Secrets are never written to logs, manifests, URLs or stdout: tokens travel in `Authorization` headers or POST bodies, and `lib.mjs` redacts every secret value plus `Bearer`/`OAuth` strings before anything is logged.

## 7. Turning it on (in this order)

1. Fill `secrets.env` for one platform, keep `NAPTIME_ALLOW_POST=0`.
2. `node run.mjs --dry-run --manifest queue/<id>.post.json --platform youtube` and read the planned requests.
3. For the first live post set `NAPTIME_ALLOW_POST=1` and `NAPTIME_ENABLE_YOUTUBE=1` (YT_PRIVATE_ONLY=1). Run `node run.mjs --platform youtube` once by hand against a test reel. Confirm in Studio.
4. Repeat per platform. Only after Ultron's audit of the uploader (STRATEGY section 7), register the schedule: `powershell -ExecutionPolicy Bypass -File install-schedule.ps1` (add `-WithLoop` for the 5-minute retry tick). `-Remove` unregisters.

Kill switches: create an empty file `queue/PAUSE` (everything stops) or `queue/PAUSE.<platform>`. They are checked before every platform call. Unset `NAPTIME_ALLOW_POST` also stops all live posting.

## 8. What the poster enforces before every post

Dry-run unless `NAPTIME_ALLOW_POST=1` and `NAPTIME_ENABLE_<PLATFORM>=1` · media realpath inside `renders/` and a `.mp4` with an `ftyp` box, <= 100 MB, sha256 equal to the manifest · manifest `approved_by`/`approved_at` set · `made_for_kids` false everywhere · `#AIgenerated` in every caption/description · YouTube synthetic flag, FB `is_ai_generated`, TikTok `aigc_toggle` true · shared banned-term scan (queue.md section 6 plus `banned.txt`) · max 2 posts/platform/ET day (`NAPTIME_DAILY_CAP`) · idempotent per `reel_id`+platform via `logs/poster-state.jsonl` (a crash between post and write-back reconciles instead of re-posting; an ambiguous `posting` state goes to `held`, never auto-retried) · retries 3x at 5/20/60 min backoff · single-instance lock `queue/.poster.lock`. `node selftest.mjs` exercises all of these (20 cases, no network).
