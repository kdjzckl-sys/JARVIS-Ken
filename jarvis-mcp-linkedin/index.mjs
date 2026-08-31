/**
 * JARVIS — LinkedIn MCP server (self-hosted, Kenneth-owned)
 *
 * Posts to KENNETH'S OWN feed via LinkedIn's official UGC Posts API + the
 * `w_member_social` scope. This is the SANCTIONED path (the member authorizes
 * his own app) — NOT browser automation / session-driving (which is the
 * account-ban risk we never touch).
 *
 * Transport: stdio (launched by .mcp.json via `node index.mjs`). Outbound HTTPS
 * to api.linkedin.com only. Auth: LINKEDIN_ACCESS_TOKEN (a member token carrying
 * scopes `openid profile w_member_social`). Mint it once with get-token.mjs.
 *
 * ── FAIL-SAFE POSTING ─────────────────────────────────────────────────────────
 * This is a SEND surface. By default it is DRY-RUN: the post tools validate and
 * return exactly what WOULD be posted, but DO NOT post, unless LINKEDIN_ALLOW_POST=1
 * is set in the environment. So even if a tool is invoked by mistake (or an
 * overnight loop), nothing reaches Kenneth's feed without that explicit flag.
 * Per CLAUDE.md, posting only ever happens on Kenneth's deliberate approval —
 * never autonomously. Ultron gates this before it is wired to any auto-path.
 *
 * Tools:
 *   linkedin_whoami            - the authenticated member (person URN, name)   (read)
 *   linkedin_create_text_post  - a text post to your feed                      (gated send)
 *   linkedin_post_video        - upload a local MP4 + post it (a reel)         (gated send)
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { readFile, stat } from "node:fs/promises";

// A missing var can reach us as the literal "${LINKEDIN_ACCESS_TOKEN}": .mcp.json
// interpolates, and an unresolved placeholder is passed through unexpanded. That is
// non-empty, so it sails past the guards below and LinkedIn answers with an opaque
// 401 instead of us saying "not configured". Treat a placeholder as unset.
const isUnset = (v) => !v || (v.startsWith("${") && v.endsWith("}"));

const rawToken = process.env.LINKEDIN_ACCESS_TOKEN ?? "";
const rawAllowPost = process.env.LINKEDIN_ALLOW_POST ?? "";

const TOKEN = isUnset(rawToken) ? "" : rawToken;
// Belt and braces on the send gate: a placeholder never equals "1", so this already
// failed safe — now it does so by construction rather than by coincidence.
const ALLOW_POST = !isUnset(rawAllowPost) && rawAllowPost === "1";
const API = "https://api.linkedin.com";
// The upload PUT carries the bearer, so the host it goes to is a trust boundary.
const LINKEDIN_HOST_SUFFIX = ".linkedin.com";

if (!TOKEN) {
  console.error(
    "[linkedin-mcp] LINKEDIN_ACCESS_TOKEN is not set. The server will start but " +
      "every tool call returns an auth error. Mint a token with get-token.mjs.",
  );
}

// ── REST helper ───────────────────────────────────────────────────────────────

async function li(method, path, { body, headers, raw, timeoutMs = 30000 } = {}) {
  if (!TOKEN) return { ok: false, error: "LINKEDIN_ACCESS_TOKEN is not configured on the server." };
  const url = path.startsWith("http") ? path : API + path;
  const ctrl = new AbortController();
  const timeout = setTimeout(() => ctrl.abort(), timeoutMs);
  try {
    const res = await fetch(url, {
      method,
      headers: {
        Authorization: `Bearer ${TOKEN}`,
        "X-Restli-Protocol-Version": "2.0.0",
        ...(raw ? {} : { "Content-Type": "application/json" }),
        ...(headers ?? {}),
      },
      body: raw ? body : body ? JSON.stringify(body) : undefined,
      signal: ctrl.signal,
    });
    const text = await res.text();
    let json;
    try { json = text ? JSON.parse(text) : {}; } catch { json = { raw: text }; }
    if (!res.ok) {
      const msg = json?.message ?? json?.error_description ?? res.statusText;
      return { ok: false, error: `LinkedIn ${res.status}: ${msg}`, status: res.status };
    }
    return { ok: true, data: json, headers: res.headers };
  } catch (e) {
    if (e?.name === "AbortError") {
      return { ok: false, error: `LinkedIn request timed out after ${Math.round(timeoutMs / 1000)}s.` };
    }
    return { ok: false, error: `LinkedIn request failed: ${e?.message ?? "unknown"}` };
  } finally {
    clearTimeout(timeout);
  }
}

function asText(v) {
  return { content: [{ type: "text", text: typeof v === "string" ? v : JSON.stringify(v, null, 2) }] };
}

let _meCache = null;
async function getAuthorUrn() {
  if (_meCache) return _meCache;
  const r = await li("GET", "/v2/userinfo");
  if (!r.ok) return r;
  const sub = r.data?.sub;
  if (!sub) return { ok: false, error: "userinfo returned no `sub` — token is missing the openid/profile scope." };
  _meCache = { ok: true, urn: `urn:li:person:${sub}`, name: r.data?.name };
  return _meCache;
}

function ugcBody({ author, text, visibility, mediaCategory = "NONE", media }) {
  const content = {
    "com.linkedin.ugc.ShareContent": {
      shareCommentary: { text },
      shareMediaCategory: mediaCategory,
    },
  };
  if (media) content["com.linkedin.ugc.ShareContent"].media = media;
  return {
    author,
    lifecycleState: "PUBLISHED",
    specificContent: content,
    visibility: { "com.linkedin.ugc.MemberNetworkVisibility": visibility },
  };
}

// ── MCP server ────────────────────────────────────────────────────────────────

const server = new McpServer({ name: "linkedin", version: "0.1.0" });

server.tool(
  "linkedin_whoami",
  "Get the authenticated LinkedIn member — person URN (used as the post author) and name. Read-only.",
  {},
  async () => {
    const me = await getAuthorUrn();
    if (!me.ok) return asText({ error: me.error });
    return asText({ author_urn: me.urn, name: me.name, posting_enabled: ALLOW_POST });
  },
);

server.tool(
  "linkedin_create_text_post",
  "Post text to your own LinkedIn feed. GATED: dry-run unless LINKEDIN_ALLOW_POST=1. Posting is only ever Kenneth's deliberate action, never autonomous.",
  {
    text: z.string().min(1).max(3000).describe("The post body."),
    visibility: z.enum(["PUBLIC", "CONNECTIONS"]).default("PUBLIC"),
  },
  async ({ text, visibility }) => {
    const me = await getAuthorUrn();
    if (!me.ok) return asText({ error: me.error });
    const body = ugcBody({ author: me.urn, text, visibility });
    if (!ALLOW_POST) {
      return asText({ dry_run: true, note: "LINKEDIN_ALLOW_POST is not set — NOT posted. Would post:", would_post: body });
    }
    const r = await li("POST", "/v2/ugcPosts", { body });
    if (!r.ok) return asText({ error: r.error });
    return asText({ posted: true, post_id: r.headers?.get("x-restli-id") ?? r.data?.id });
  },
);

server.tool(
  "linkedin_post_video",
  "Upload a local MP4 (e.g. a rendered reel) and post it to your own feed. GATED: dry-run unless LINKEDIN_ALLOW_POST=1. Three steps: registerUpload → upload bytes → create VIDEO share.",
  {
    video_path: z.string().min(1).describe("Absolute path to the local .mp4 to post."),
    text: z.string().min(1).max(3000).describe("The post caption."),
    visibility: z.enum(["PUBLIC", "CONNECTIONS"]).default("PUBLIC"),
  },
  async ({ video_path, text, visibility }) => {
    const me = await getAuthorUrn();
    if (!me.ok) return asText({ error: me.error });

    // Validate the file up front (fail before touching the API).
    let size;
    try {
      const st = await stat(video_path);
      if (!st.isFile()) return asText({ error: "video_path is not a file." });
      size = st.size;
      if (!/\.mp4$/i.test(video_path)) return asText({ error: "video_path must be an .mp4." });
    } catch {
      return asText({ error: `video_path not found: ${video_path}` });
    }

    if (!ALLOW_POST) {
      return asText({
        dry_run: true,
        note: "LINKEDIN_ALLOW_POST is not set — NOT posted.",
        would_post: { author: me.urn, text, visibility, video_path, bytes: size },
      });
    }

    // 1. registerUpload
    const reg = await li("POST", "/v2/assets?action=registerUpload", {
      body: {
        registerUploadRequest: {
          recipes: ["urn:li:digitalmediaRecipe:feedshare-video"],
          owner: me.urn,
          serviceRelationships: [{ relationshipType: "OWNER", identifier: "urn:li:userGeneratedContent" }],
        },
      },
    });
    if (!reg.ok) return asText({ error: `registerUpload failed: ${reg.error}` });
    const uploadUrl = reg.data?.value?.uploadMechanism?.["com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest"]?.uploadUrl;
    const asset = reg.data?.value?.asset;
    if (!uploadUrl || !asset) return asText({ error: "registerUpload returned no uploadUrl/asset." });

    // 2. upload the bytes (PUT binary to the returned URL)
    // LinkedIn requires the bearer on this PUT, and the destination comes from the
    // API response — so pin it. Never send the posting credential to a host we were
    // merely told to use.
    let uploadHost;
    try {
      uploadHost = new URL(uploadUrl).hostname;
    } catch {
      return asText({ error: "registerUpload returned an unparseable uploadUrl." });
    }
    if (uploadHost !== "linkedin.com" && !uploadHost.endsWith(LINKEDIN_HOST_SUFFIX)) {
      return asText({ error: `refusing to upload: uploadUrl host is ${uploadHost}, not a linkedin.com host.` });
    }

    const bytes = await readFile(video_path);
    // Video bytes need a real budget. The 30s default aborts mid-upload on any
    // realistic reel and orphans the asset registered in step 1.
    const up = await li("PUT", uploadUrl, {
      raw: true,
      body: bytes,
      headers: { "Content-Type": "application/octet-stream" },
      timeoutMs: 10 * 60 * 1000,
    });
    if (!up.ok) return asText({ error: `media upload failed: ${up.error}`, asset });

    // 3. create the VIDEO share
    const body = ugcBody({
      author: me.urn,
      text,
      visibility,
      mediaCategory: "VIDEO",
      media: [{ status: "READY", media: asset, title: { text: text.slice(0, 60) } }],
    });
    const post = await li("POST", "/v2/ugcPosts", { body });
    if (!post.ok) return asText({ error: `create video share failed: ${post.error}`, asset });
    return asText({ posted: true, asset, post_id: post.headers?.get("x-restli-id") ?? post.data?.id });
  },
);

// ── Boot ──────────────────────────────────────────────────────────────────────

const transport = new StdioServerTransport();
await server.connect(transport);
console.error(
  `[linkedin-mcp] ready (stdio). posting ${ALLOW_POST ? "ENABLED" : "DRY-RUN (LINKEDIN_ALLOW_POST unset)"}. ` +
    "Tools: whoami, create_text_post, post_video",
);
