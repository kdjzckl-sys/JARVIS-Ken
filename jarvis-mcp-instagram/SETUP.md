# Instagram connector — setup & runbook

Publishes to **your own** Instagram professional account via Meta's official
**Instagram API with Instagram Login** (`graph.instagram.com`). This is
sanctioned — you authorize your own app against your own account — NOT browser
automation, which stays the banned path.

Status: **built, 18/18 offline tests green, NOT Ultron-cleared, no Meta app yet,
no token, no blob store.** Wired into root `.mcp.json`; inert until a token
exists.

---

## 1. The URL problem, and how it was scoped

LinkedIn takes bytes — `linkedin_post_video` uploads your local MP4 directly.
**Instagram does not.** Meta's own words: *"We cURL media used in publishing
attempts, so the media must be hosted on a publicly accessible server at the time
of the attempt."* You hand it a URL; it fetches. So publishing a reel that lives
in `jarvis-reels/out/` means putting that file on the public internet first, for
about a minute.

Four options were scoped:

| Option | Verdict |
|---|---|
| **Vercel Blob** | **Chosen.** |
| Supabase Storage | Workable, but the upload credential is a `service_role`-class key — god-mode on a project that also holds PropSignal data. Wrong blast radius for a file host. |
| Tailscale Funnel | Tempting (no vendor, no new secret) but **Funnel is not enabled on this node** — `tailscale status` shows no funnel capability, only tailnet-scoped Serve on :8080. Turning it on needs an ACL edit and makes the home box a public origin that must be awake during Meta's fetch. More moving parts than it looks. |
| Cloudflare R2 | New account, new keys, no advantage over Blob. |

**Why Vercel Blob wins:** the credential is scoped to blob storage only — it
cannot touch a database, unlike the Supabase option. Vercel is already in the
stack with a working token and a self-hosted MCP. The free tier is not close to
binding: rendered reels in `jarvis-reels/out/` run 1.4–3.6 MB, so 1 GB holds
several hundred, and the connector **deletes the blob after every publish** — so
steady state is zero objects. Bandwidth is one Meta fetch per post.

Two consequences worth stating plainly:

- **A public file exists for ~60 seconds per post.** Unavoidable — it is how the
  API works. Mitigated by an unguessable random suffix in the pathname, and by
  deletion in a `finally` that runs whether the publish succeeded or failed.
- **A dry run uploads nothing.** The gate is checked before the upload and
  before auth, so `INSTAGRAM_ALLOW_POST` unset means no file ever leaves the box.

## 2. The fail-safes you should know about

This is a SEND surface.

- **Dry-run by default.** The publish tools validate and show exactly what
  *would* post, but publish nothing, unless `INSTAGRAM_ALLOW_POST=1`. Per
  CLAUDE.md that flag is only ever set for your deliberate approval, never for an
  unattended/overnight path.
- **Path allowlist — the one that matters.** Reel specs are *agent-authored*.
  Without a root allowlist, a prompt-injected agent could hand the server any
  local path and it would faithfully publish it to a public URL — an
  arbitrary-file-exfiltration primitive. So a local path must resolve (after
  `realpath`, which defeats `..` and symlinks) inside `jarvis-reels/out`,
  `jarvis-reels/tmp`, or `areas/reels/queue`. Tested both directions.
- **No delete or edit tool**, by design, matching the LinkedIn connector.
- **URL guard**: https only, no loopback/private/link-local hosts.

## 3. Make the account eligible

Instagram → Settings → Account type → switch to **Professional** (Business or
Creator). A Personal account cannot use this API at all. Thirty seconds, and it
is the actual first step — everything below fails without it.

## 4. Create the Meta app

1. https://developers.facebook.com/apps → **Create app** → use case **Other** →
   type **Business**.
2. Add product **Instagram** → **API setup with Instagram login**.
3. Note the **Instagram App ID** and **Instagram App Secret** (these are the
   Instagram ones under the product, not the top-level Facebook app ID).
4. Under **Business login settings**, add the redirect URI exactly:
   `https://localhost:8911/callback`
   Nothing needs to listen there — Meta redirects your *browser*, it never
   fetches this. Meta requires the URI to be HTTPS, which is why the token
   helper uses a paste flow instead of a local listener.
5. Add yourself under **App roles** so you can authorize before App Review.

Honest uncertainty: publishing to your **own** account with yourself as a tester
should work on standard access. Meta moves the App Review line periodically —
you will find out at the app-config screen, not from this file. If it demands
Advanced Access for `instagram_business_content_publish`, that is a review
submission, not a code change.

## 5. Mint the token (once, then ~monthly)

```powershell
$env:INSTAGRAM_APP_ID="<instagram app id>"
$env:INSTAGRAM_APP_SECRET="<instagram app secret>"
node get-token.mjs
```

Open the printed URL, approve, then copy the whole address bar off the page that
fails to load and paste it back. The helper extracts the code, exchanges it for a
short-lived token, and immediately upgrades it to the 60-day long-lived one.
Store it by PASTING at a prompt — never on the command line, where PSReadLine
persists it to history in plaintext:

```powershell
[Environment]::SetEnvironmentVariable("INSTAGRAM_ACCESS_TOKEN", (Read-Host "token"), "User")
```

Then close + reopen the terminal and restart Claude Code so the MCP server
respawns with it.

**The token is perishable and has a hard deadline.** 60 days, refreshable with
`node refresh-token.mjs` — but only while it is at least 24h old *and has not yet
expired*. There is no refresh-after-expiry; a lapsed token means re-running the
whole OAuth flow. Same lesson as the dead NVIDIA model pins: a credential that
worked last month is not a credential that works today.

## 6. Create the blob store

Vercel dashboard → **Storage** → **Create** → **Blob**. Name it anything
(`jarvis-media` is fine). Copy the `BLOB_READ_WRITE_TOKEN` it generates.

```powershell
[Environment]::SetEnvironmentVariable("BLOB_READ_WRITE_TOKEN", (Read-Host "token"), "User")
```

There is currently **no blob store on the account** (checked: `stores: []`), so
this step is required before any local file can be published. To skip hosting
entirely and pass your own public URLs instead, set
`INSTAGRAM_MEDIA_STORE=none`.

## 7. Verify

```powershell
node test.mjs          # 18 offline checks, no token or network needed
# restart Claude Code, then call:
#   instagram_whoami             -> username, account_type, posting_enabled:false
#   instagram_publishing_limit   -> quota usage
#   instagram_publish_reel       -> a dry_run preview (nothing uploaded, nothing posted)
```

## 8. Go live (only when you mean it)

`setx INSTAGRAM_ALLOW_POST 1` flips publishing on. Do this only after **Ultron
clears the surface** — per CLAUDE.md §6 every new MCP server is gated the same
way a deploy is, and this one adds a public-egress hop, so the audit is not
optional. Until then it stays a safe dry-run.

## Tools

| Tool | Access |
|---|---|
| `instagram_whoami` | read — account + gate state + store config |
| `instagram_publishing_limit` | read — quota used of 100 per rolling 24h |
| `instagram_list_media` | read — recent posts, ids, permalinks |
| `instagram_media_insights` | read — per-post reach/views/likes/saves/shares |
| `instagram_publish_reel` | **gated send** |
| `instagram_publish_image` | **gated send** — JPEG only |

`instagram_media_insights` is the quietly valuable one. Per
`project_reels_learning_layer`, 209 reels have been produced and 0 posted, so the
learning layer has never had real engagement data. This is the endpoint that
would finally close that loop — but only for posts published *through* the API,
so it is downstream of actually shipping one.

## What this connector deliberately cannot do

- **No DMs.** Meta's messaging API can only *reply* within 24 hours of someone
  messaging you first — it cannot open a thread. Cold IG DM is impossible by API
  design, so `apex`'s Instagram lane stays hand-sent no matter what gets built.
  Related: `bosch` currently harvests IG handles that can only ever produce
  hand-typed DMs — worth deciding whether that enrichment effort is well spent.
- **No competitor ingest.** `ferrari`'s "live-ingest a handle" needs comments and
  engagement depth that Business Discovery does not return. The rest is scraping
  a logged-in session — the banned path.

## Limits and specs

- **100 API-published posts per rolling 24 hours.** Far above any real cadence.
- **JPEG only** for images. PNG and extended JPEG (MPO/JPS) are rejected.
- Caption max 2200 chars (enforced in the tool schema).
- Reel video specs are not stated in the publishing guide; the widely documented
  values are MP4/MOV, H.264, AAC, up to 60fps, 9:16. The rendered reels
  (1080x1920 H.264 + AAC, 1.4–3.6 MB) sit comfortably inside that. Rather than
  hard-code limits that cannot be verified, the connector lets Meta's container
  status be the authority and surfaces the rejection reason verbatim.

## Versions (pinned)

- self-hosted here; deps `@modelcontextprotocol/sdk@1.12.1`, `zod@3.23.8`,
  `@vercel/blob@0.27.3`
- API: Instagram API with Instagram Login, `graph.instagram.com` `v23.0`
  (override with `INSTAGRAM_API_VERSION`)
- Scopes: `instagram_business_basic,instagram_business_content_publish`
