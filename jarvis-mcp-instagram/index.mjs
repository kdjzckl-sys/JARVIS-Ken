/**
 * JARVIS — Instagram MCP server (self-hosted, Kenneth-owned)
 *
 * Publishes to KENNETH'S OWN Instagram professional account via Meta's official
 * "Instagram API with Instagram Login" (graph.instagram.com). This is the
 * SANCTIONED path — he authorizes his own app against his own account. It is NOT
 * browser automation / session-driving, which is the account-ban risk CLAUDE.md
 * never touches.
 *
 * Transport: stdio (launched by .mcp.json via `node index.mjs`). Outbound HTTPS
 * to graph.instagram.com only (plus the media store, in media-store.mjs).
 * Auth: INSTAGRAM_ACCESS_TOKEN — a 60-day long-lived token carrying scopes
 * `instagram_business_basic,instagram_business_content_publish`. Mint it once
 * with get-token.mjs; keep it alive with refresh-token.mjs.
 *
 * ── FAIL-SAFE POSTING ─────────────────────────────────────────────────────────
 * This is a SEND surface. By default it is DRY-RUN: the publish tools validate
 * and return exactly what WOULD be posted but publish nothing — and do not even
 * upload the media — unless INSTAGRAM_ALLOW_POST=1. So even if a tool is invoked
 * by mistake (or by an overnight loop), nothing reaches his grid without that
 * explicit flag. Per CLAUDE.md, posting is only ever Kenneth's deliberate
 * action, never autonomous. Ultron gates this before it is wired to any
 * auto-path.
 *
 * ── WHAT THIS SERVER DELIBERATELY CANNOT DO ───────────────────────────────────
 *   - No delete/edit tool, by design (matches the LinkedIn connector).
 *   - No DM tool. Meta's messaging API can only REPLY inside a 24h window after
 *     someone messages first — it cannot open a thread. Cold IG DM is manual by
 *     API design, so apex's IG lane stays hand-sent. There is nothing to wire.
 *   - No competitor scraping. Reading another account beyond Business Discovery
 *     means driving a logged-in session, which is the banned path.
 *
 * Tools:
 *   instagram_whoami            - the authenticated account + gate state       (read)
 *   instagram_publishing_limit  - remaining quota in the 24h window            (read)
 *   instagram_list_media        - recent media (ids, permalinks, timestamps)   (read)
 *   instagram_media_insights    - per-post metrics; ground truth for /posted   (read)
 *   instagram_publish_reel      - publish a rendered reel                      (gated send)
 *   instagram_publish_image     - publish a single JPEG                        (gated send)
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { resolveMediaPath, putPublic, checkPublicUrl, storeStatus } from "./media-store.mjs";

// A missing var can reach us as the literal "${INSTAGRAM_ACCESS_TOKEN}": .mcp.json
// interpolates, and an unresolved placeholder is passed through unexpanded. That is
// non-empty, so it sails past a truthiness guard and Meta answers with an opaque
// code 190 instead of us saying "not configured". Treat a placeholder as unset.
const isUnset = (v) => !v || (v.startsWith("${") && v.endsWith("}"));

const rawToken = process.env.INSTAGRAM_ACCESS_TOKEN ?? "";
const rawAllowPost = process.env.INSTAGRAM_ALLOW_POST ?? "";

const TOKEN = isUnset(rawToken) ? "" : rawToken;
// Belt and braces on the send gate: a placeholder never equals "1", so this already
// failed safe — now it does so by construction rather than by coincidence.
const ALLOW_POST = !isUnset(rawAllowPost) && rawAllowPost === "1";

const API = "https://graph.instagram.com";
const rawVersion = process.env.INSTAGRAM_API_VERSION ?? "";
const VERSION = isUnset(rawVersion) ? "v23.0" : rawVersion;

if (!TOKEN) {
  console.error(
    "[instagram-mcp] INSTAGRAM_ACCESS_TOKEN is not set. The server will start but " +
      "every tool call returns an auth error. Mint a token with get-token.mjs.",
  );
}

// ── REST helper ───────────────────────────────────────────────────────────────

/**
 * Call the Instagram Graph API. The token goes in the Authorization header, never
 * the query string — a token in a URL leaks into logs and error text.
 */
async function ig(method, path, { query, form, timeoutMs = 60000 } = {}) {
  if (!TOKEN) return { ok: false, error: "INSTAGRAM_ACCESS_TOKEN is not configured on the server." };

  const url = new URL(path.startsWith("http") ? path : `${API}/${VERSION}${path}`);
  for (const [k, v] of Object.entries(query ?? {})) {
    if (v !== undefined && v !== null && v !== "") url.searchParams.set(k, String(v));
  }

  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), timeoutMs);
  try {
    const init = {
      method,
      headers: { Authorization: `Bearer ${TOKEN}`, Accept: "application/json" },
      signal: ctl.signal,
    };
    if (form) {
      init.body = new URLSearchParams(
        Object.fromEntries(Object.entries(form).filter(([, v]) => v !== undefined && v !== null && v !== "")),
      );
      init.headers["Content-Type"] = "application/x-www-form-urlencoded";
    }

    const res = await fetch(url, init);
    const text = await res.text();
    let data;
    try {
      data = text ? JSON.parse(text) : {};
    } catch {
      data = { raw: text.slice(0, 500) };
    }

    if (!res.ok || data?.error) {
      const e = data?.error ?? {};
      // Meta's error envelope is the useful part; surface it rather than a bare status.
      return {
        ok: false,
        error:
          `Instagram API ${res.status}: ${e.message ?? text.slice(0, 300)}` +
          (e.code ? ` (code ${e.code}${e.error_subcode ? `/${e.error_subcode}` : ""})` : ""),
        status: res.status,
      };
    }
    return { ok: true, data };
  } catch (err) {
    if (err?.name === "AbortError") return { ok: false, error: `Instagram API timed out after ${timeoutMs}ms.` };
    return { ok: false, error: `Instagram API request failed: ${String(err?.message ?? err)}` };
  } finally {
    clearTimeout(timer);
  }
}

const asText = (obj) => ({ content: [{ type: "text", text: JSON.stringify(obj, null, 2) }] });

let cachedId = null;
/** The IG user id that owns every publish. Cached — it never changes for a token. */
async function getIgUserId() {
  if (cachedId) return { ok: true, id: cachedId };
  const r = await ig("GET", "/me", { query: { fields: "user_id,username" } });
  if (!r.ok) return r;
  // `user_id` is the id the publishing endpoints want; `id` is the app-scoped one.
  const id = r.data?.user_id ?? r.data?.id;
  if (!id) return { ok: false, error: "could not resolve the Instagram user id from /me." };
  cachedId = String(id);
  return { ok: true, id: cachedId, username: r.data?.username };
}

/**
 * Poll a media container until Meta finishes transcoding.
 * Docs: "Query a container's status once per minute, for no more than 5 minutes."
 * We poll every 5s to stay responsive and cap at the documented 5-minute ceiling.
 */
async function awaitContainer(containerId, { intervalMs = 5000, maxMs = 5 * 60 * 1000 } = {}) {
  const deadline = Date.now() + maxMs;
  let last = null;
  while (Date.now() < deadline) {
    const r = await ig("GET", `/${containerId}`, { query: { fields: "status_code,status" } });
    if (!r.ok) return { ok: false, error: `container status check failed: ${r.error}` };
    last = r.data?.status_code;
    if (last === "FINISHED") return { ok: true };
    if (last === "ERROR") return { ok: false, error: `Meta rejected the media: ${r.data?.status ?? "ERROR"}` };
    if (last === "EXPIRED") return { ok: false, error: "the media container expired before it was published." };
    await new Promise((resolve) => setTimeout(resolve, intervalMs));
  }
  return { ok: false, error: `container did not finish within 5 minutes (last status: ${last ?? "unknown"}).` };
}

/**
 * The shared publish path for reels and images.
 * `buildForm(mediaUrl)` returns the container params for the media type.
 */
async function publishFlow({ source, contentType, buildForm, dryRunPreview }) {
  // THE GATE IS THE FIRST THING CHECKED — before auth, before the network, before
  // the upload. A dry run must not put a file on the public internet (that would
  // make "nothing was posted" quietly untrue), and it must not need a token
  // either: the fail-safe should be demonstrable on a box with no credentials at
  // all. Ordering this check first is what makes that true.
  if (!ALLOW_POST) {
    return asText({
      dry_run: true,
      note: "INSTAGRAM_ALLOW_POST is not set — NOT published, and nothing was uploaded.",
      would_post: { ig_user_id: cachedId ?? "(not resolved — no API call made)", ...dryRunPreview },
    });
  }

  const me = await getIgUserId();
  if (!me.ok) return asText({ error: me.error });

  let mediaUrl;
  let cleanup = null;
  if (source.kind === "url") {
    mediaUrl = source.url;
  } else {
    const up = await putPublic(source.path, contentType);
    if (!up.ok) return asText({ error: up.error });
    mediaUrl = up.url;
    cleanup = up.cleanup;
  }

  try {
    const create = await ig("POST", `/${me.id}/media`, { form: buildForm(mediaUrl) });
    if (!create.ok) return asText({ error: `container creation failed: ${create.error}` });
    const containerId = create.data?.id;
    if (!containerId) return asText({ error: "container creation returned no id." });

    const ready = await awaitContainer(containerId);
    if (!ready.ok) return asText({ error: ready.error, container_id: containerId });

    const pub = await ig("POST", `/${me.id}/media_publish`, { form: { creation_id: containerId } });
    if (!pub.ok) return asText({ error: `publish failed: ${pub.error}`, container_id: containerId });

    const mediaId = pub.data?.id;
    const detail = await ig("GET", `/${mediaId}`, { query: { fields: "permalink,media_type,timestamp" } });

    return asText({
      posted: true,
      media_id: mediaId,
      permalink: detail.ok ? detail.data?.permalink : undefined,
      media_type: detail.ok ? detail.data?.media_type : undefined,
      timestamp: detail.ok ? detail.data?.timestamp : undefined,
      next: "Register it with /posted so the ground-truth store has this one.",
    });
  } finally {
    // Always de-host the media, published or not. An orphan is a public file that
    // outlived its purpose — the cleanup result is reported, never swallowed.
    if (cleanup) {
      const c = await cleanup();
      if (!c.deleted) console.error(`[instagram-mcp] WARNING: blob cleanup failed for ${c.url}: ${c.error}`);
    }
  }
}

// ── MCP server ────────────────────────────────────────────────────────────────

const server = new McpServer({ name: "instagram", version: "0.1.0" });

server.tool(
  "instagram_whoami",
  "Get the authenticated Instagram professional account (user id, username, account type) plus this server's gate state and media-store config. Read-only. Call this first to confirm the connector is live.",
  {},
  async () => {
    const r = await ig("GET", "/me", { query: { fields: "user_id,username,account_type,media_count" } });
    if (!r.ok) return asText({ error: r.error });
    return asText({
      ...r.data,
      posting_enabled: ALLOW_POST,
      api_version: VERSION,
      media_store: storeStatus(),
    });
  },
);

server.tool(
  "instagram_publishing_limit",
  "How many of the 100 API-published posts allowed in the rolling 24-hour window are already used. Read-only. Check before a batch.",
  {},
  async () => {
    const me = await getIgUserId();
    if (!me.ok) return asText({ error: me.error });
    const r = await ig("GET", `/${me.id}/content_publishing_limit`, { query: { fields: "config,quota_usage" } });
    if (!r.ok) return asText({ error: r.error });
    return asText(r.data);
  },
);

server.tool(
  "instagram_list_media",
  "List recent media on the account — id, permalink, caption, media_type, timestamp. Read-only. Use it to find the media_id that instagram_media_insights needs.",
  {
    limit: z.number().int().min(1).max(50).default(10).describe("How many recent posts to return."),
  },
  async ({ limit }) => {
    const me = await getIgUserId();
    if (!me.ok) return asText({ error: me.error });
    const r = await ig("GET", `/${me.id}/media`, {
      query: { fields: "id,caption,media_type,media_product_type,permalink,timestamp", limit },
    });
    if (!r.ok) return asText({ error: r.error });
    return asText({ media: r.data?.data ?? [] });
  },
);

server.tool(
  "instagram_media_insights",
  "Per-post metrics for one media object — the ground truth the reels learning layer has been missing. Read-only. Reels support reach, views, likes, comments, shares, saved, total_interactions, ig_reels_avg_watch_time.",
  {
    media_id: z.string().min(1).describe("The media id (from instagram_list_media or a publish result)."),
    metrics: z
      .array(z.string())
      .default(["reach", "views", "likes", "comments", "shares", "saved", "total_interactions"])
      .describe("Metric names. Reels-only extras: ig_reels_avg_watch_time, ig_reels_video_view_total_time."),
  },
  async ({ media_id, metrics }) => {
    const r = await ig("GET", `/${media_id}/insights`, { query: { metric: metrics.join(",") } });
    if (!r.ok) {
      return asText({
        error: r.error,
        hint: "Metric availability depends on media type and age; a metric invalid for this post fails the whole call. Retry with fewer metrics.",
      });
    }
    const flat = {};
    for (const m of r.data?.data ?? []) flat[m.name] = m.values?.[0]?.value;
    return asText({ media_id, metrics: flat });
  },
);

server.tool(
  "instagram_publish_reel",
  "Publish a Reel to your own Instagram account. GATED: dry-run unless INSTAGRAM_ALLOW_POST=1, and a dry run uploads nothing. Give EITHER video_path (a locally rendered .mp4, which is uploaded to a public URL, published, then deleted) OR an already-public video_url. Publishing is only ever Kenneth's deliberate action, never autonomous.",
  {
    video_path: z
      .string()
      .optional()
      .describe("Absolute path to a rendered .mp4. Must sit inside an allowed media root (the reel render/queue dirs)."),
    video_url: z.string().optional().describe("An already-public https URL to the .mp4. Use instead of video_path."),
    caption: z.string().max(2200).default("").describe("The caption, hashtags included."),
    share_to_feed: z.boolean().default(true).describe("Also show the reel on the main profile grid."),
    cover_url: z.string().optional().describe("Optional public https URL to a custom cover image."),
  },
  async ({ video_path, video_url, caption, share_to_feed, cover_url }) => {
    if (!video_path && !video_url) return asText({ error: "give either video_path or video_url." });
    if (video_path && video_url) return asText({ error: "give video_path OR video_url, not both." });

    let source, preview;
    if (video_url) {
      const c = checkPublicUrl(video_url);
      if (!c.ok) return asText({ error: c.error });
      source = { kind: "url", url: c.url };
      preview = { media_type: "REELS", video_url: c.url, caption, share_to_feed };
    } else {
      const m = await resolveMediaPath(video_path, { exts: [".mp4", ".mov"] });
      if (!m.ok) return asText({ error: m.error });
      source = { kind: "path", path: m.path };
      preview = { media_type: "REELS", video_path: m.path, bytes: m.bytes, caption, share_to_feed };
    }

    let cover = cover_url;
    if (cover) {
      const c = checkPublicUrl(cover);
      if (!c.ok) return asText({ error: `cover_url: ${c.error}` });
      cover = c.url;
      preview.cover_url = cover;
    }

    return publishFlow({
      source,
      contentType: "video/mp4",
      dryRunPreview: preview,
      buildForm: (url) => ({ media_type: "REELS", video_url: url, caption, share_to_feed, cover_url: cover }),
    });
  },
);

server.tool(
  "instagram_publish_image",
  "Publish a single image to your own Instagram account. GATED: dry-run unless INSTAGRAM_ALLOW_POST=1, and a dry run uploads nothing. JPEG ONLY — Meta rejects PNG and extended JPEG (MPO/JPS). Give EITHER image_path or an already-public image_url.",
  {
    image_path: z.string().optional().describe("Absolute path to a .jpg/.jpeg inside an allowed media root."),
    image_url: z.string().optional().describe("An already-public https URL to the JPEG."),
    caption: z.string().max(2200).default("").describe("The caption, hashtags included."),
  },
  async ({ image_path, image_url, caption }) => {
    if (!image_path && !image_url) return asText({ error: "give either image_path or image_url." });
    if (image_path && image_url) return asText({ error: "give image_path OR image_url, not both." });

    let source, preview;
    if (image_url) {
      const c = checkPublicUrl(image_url);
      if (!c.ok) return asText({ error: c.error });
      if (!/\.jpe?g($|\?)/i.test(c.url)) {
        return asText({ error: "Instagram accepts JPEG only — image_url does not look like a .jpg/.jpeg." });
      }
      source = { kind: "url", url: c.url };
      preview = { image_url: c.url, caption };
    } else {
      const m = await resolveMediaPath(image_path, { exts: [".jpg", ".jpeg"] });
      if (!m.ok) return asText({ error: m.error });
      source = { kind: "path", path: m.path };
      preview = { image_path: m.path, bytes: m.bytes, caption };
    }

    return publishFlow({
      source,
      contentType: "image/jpeg",
      dryRunPreview: preview,
      buildForm: (url) => ({ image_url: url, caption }),
    });
  },
);

const transport = new StdioServerTransport();
await server.connect(transport);
console.error(
  `[instagram-mcp] ready — api ${VERSION}, posting_enabled=${ALLOW_POST}, store=${storeStatus().store}`,
);
