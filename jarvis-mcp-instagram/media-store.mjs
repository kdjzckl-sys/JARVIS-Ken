/**
 * JARVIS — Instagram media store.
 *
 * WHY THIS FILE EXISTS: Instagram's Content Publishing API does NOT accept
 * uploaded bytes. Meta cURLs the media itself — "the media must be hosted on a
 * publicly accessible server at the time of the attempt". So publishing a
 * locally-rendered reel means putting the file on the public internet first.
 * That is a genuine egress surface, so it lives in one auditable file.
 *
 * Two controls, both fail-closed:
 *
 *   1. ROOT ALLOWLIST (the important one). The reel specs that drive this
 *      server are AGENT-AUTHORED. Without a path allowlist, a prompt-injected
 *      agent could hand us any local path and we would faithfully publish it to
 *      a public URL — an arbitrary-file-exfiltration primitive. So a local path
 *      must resolve (after realpath, which defeats `..` and symlinks) inside an
 *      allowlisted root. Default roots are the reel render/queue dirs only.
 *
 *   2. EPHEMERAL BY DEFAULT. Every upload returns a cleanup() that deletes the
 *      blob, and the caller runs it in a finally — published or failed. Steady
 *      state on the public store is zero objects.
 *
 * Stores: "vercel_blob" (default) | "none" (no local uploads; callers must pass
 * an already-public https URL).
 */

import { stat, realpath } from "node:fs/promises";
import { createReadStream } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const isUnset = (v) => !v || (v.startsWith("${") && v.endsWith("}"));

const env = (k) => {
  const v = process.env[k] ?? "";
  return isUnset(v) ? "" : v;
};

// The repo root is this file's parent's parent (jarvis-mcp-instagram/ sits at the root).
const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(HERE, "..");

const DEFAULT_ROOTS = [
  path.join(REPO_ROOT, "jarvis-reels", "out"),
  path.join(REPO_ROOT, "jarvis-reels", "tmp"),
  path.join(REPO_ROOT, "areas", "reels", "queue"),
];

const ROOTS = env("INSTAGRAM_MEDIA_ROOTS")
  ? env("INSTAGRAM_MEDIA_ROOTS").split(path.delimiter).filter(Boolean).map((r) => path.resolve(r))
  : DEFAULT_ROOTS;

export const STORE = env("INSTAGRAM_MEDIA_STORE") || "vercel_blob";
export const BLOB_TOKEN = env("BLOB_READ_WRITE_TOKEN");

export function storeStatus() {
  return {
    store: STORE,
    configured: STORE === "none" ? true : Boolean(BLOB_TOKEN),
    allowed_media_roots: ROOTS,
  };
}

/** Case-insensitive containment test (Windows paths). */
function isInside(child, parent) {
  const c = process.platform === "win32" ? child.toLowerCase() : child;
  const p = process.platform === "win32" ? parent.toLowerCase() : parent;
  return c === p || c.startsWith(p.endsWith(path.sep) ? p : p + path.sep);
}

/**
 * Resolve a caller-supplied local media path against the root allowlist.
 * Returns { ok, path, bytes } or { ok:false, error }.
 */
export async function resolveMediaPath(input, { exts }) {
  if (!input || typeof input !== "string") return { ok: false, error: "media path is required." };

  let abs;
  try {
    abs = await realpath(path.resolve(input));
  } catch {
    return { ok: false, error: `file not found: ${input}` };
  }

  // Realpath the roots too — a root that is itself a symlink would otherwise
  // never match the realpath'd candidate.
  const resolvedRoots = [];
  for (const r of ROOTS) {
    try {
      resolvedRoots.push(await realpath(r));
    } catch {
      /* a configured root that does not exist yet simply matches nothing */
    }
  }

  if (!resolvedRoots.some((r) => isInside(abs, r))) {
    return {
      ok: false,
      error:
        `refused: ${abs} is outside the allowed media roots. This server only publishes files ` +
        `from the reel render/queue directories. Allowed: ${ROOTS.join(", ")}. ` +
        `Override deliberately with INSTAGRAM_MEDIA_ROOTS.`,
    };
  }

  const ext = path.extname(abs).toLowerCase();
  if (!exts.includes(ext)) {
    return { ok: false, error: `refused: ${ext || "(no extension)"} — expected one of ${exts.join(", ")}.` };
  }

  const st = await stat(abs);
  if (!st.isFile()) return { ok: false, error: "media path is not a file." };
  if (st.size === 0) return { ok: false, error: "media file is empty (0 bytes)." };

  return { ok: true, path: abs, bytes: st.size };
}

/**
 * Publish bytes to a public URL. Returns { ok, url, cleanup } — ALWAYS run
 * cleanup() in a finally, whether or not the IG publish succeeded.
 */
export async function putPublic(absPath, contentType) {
  if (STORE === "none") {
    return {
      ok: false,
      error:
        "INSTAGRAM_MEDIA_STORE=none — this server will not upload local files. " +
        "Pass an already-public https URL instead (video_url / image_url).",
    };
  }
  if (STORE !== "vercel_blob") {
    return { ok: false, error: `unknown INSTAGRAM_MEDIA_STORE: ${STORE} (expected "vercel_blob" or "none").` };
  }
  if (!BLOB_TOKEN) {
    return { ok: false, error: "BLOB_READ_WRITE_TOKEN is not configured — cannot host the media. See SETUP.md." };
  }

  const { put, del } = await import("@vercel/blob");
  const key = `ig/${Date.now()}-${path.basename(absPath)}`;

  try {
    const res = await put(key, createReadStream(absPath), {
      access: "public",
      contentType,
      // Vercel appends an unguessable random suffix to the pathname by default,
      // so the object is not enumerable even during the seconds it exists.
      addRandomSuffix: true,
      token: BLOB_TOKEN,
    });
    return {
      ok: true,
      url: res.url,
      cleanup: async () => {
        try {
          await del(res.url, { token: BLOB_TOKEN });
          return { deleted: true, url: res.url };
        } catch (e) {
          // Surfaced, never thrown — a failed cleanup must not mask a successful post,
          // but it MUST be visible: an orphan means a public file outlived the publish.
          return { deleted: false, url: res.url, error: String(e?.message ?? e) };
        }
      },
    };
  } catch (e) {
    return { ok: false, error: `blob upload failed: ${String(e?.message ?? e)}` };
  }
}

/** Guard a caller-supplied public URL: https only, no private/loopback hosts. */
export function checkPublicUrl(u) {
  let url;
  try {
    url = new URL(u);
  } catch {
    return { ok: false, error: `not a valid URL: ${u}` };
  }
  if (url.protocol !== "https:") return { ok: false, error: "media URL must be https." };
  const h = url.hostname.toLowerCase();
  const priv =
    h === "localhost" ||
    h === "::1" ||
    h.endsWith(".local") ||
    h.endsWith(".internal") ||
    /^127\./.test(h) ||
    /^10\./.test(h) ||
    /^192\.168\./.test(h) ||
    /^169\.254\./.test(h) ||
    /^172\.(1[6-9]|2\d|3[01])\./.test(h);
  if (priv) return { ok: false, error: `refused: ${h} is not a publicly reachable host.` };
  return { ok: true, url: url.toString() };
}
