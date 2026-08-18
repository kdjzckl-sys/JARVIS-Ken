/**
 * Pure helpers for the Framer MCP server — no network, no env reads, no side
 * effects. Split out of index.mjs so selftest.mjs can exercise them without
 * booting the stdio server (importing index.mjs would connect a transport).
 *
 * Everything here is the stuff that can be wrong silently: the write gates,
 * redaction, project-ref validation, node/result slimming, truncation.
 */

/** Writes are live ONLY on the exact string "1". Everything else fails closed. */
export function writeGate(value) {
  return value === "1";
}

/**
 * Publishing is double-gated: FRAMER_ALLOW_WRITE=1 AND FRAMER_ALLOW_PUBLISH=1.
 * Publishing pushes to a live domain — outward-facing and awkward to unwind —
 * so it does not ride along on the same flag that enables a CMS edit.
 */
export function publishGate(allowWrite, allowPublish) {
  return writeGate(allowWrite) && writeGate(allowPublish);
}

/**
 * Build a redactor that strips the API key from any string leaving the process,
 * in case an upstream error echoes it back. Empty/missing key → identity.
 */
export function makeRedactor(key) {
  if (!key) return (s) => s;
  return (s) => (typeof s === "string" ? s.split(key).join("[REDACTED]") : s);
}

/**
 * Validate the project reference before it reaches connect().
 *
 * Accepts either a full project URL (https://framer.com/projects/Name--id) or a
 * bare project id. Anything else is rejected rather than handed to the SDK —
 * a model-supplied URL is the one place an arbitrary host could be dialed, and
 * connect() opens a WebSocket to whatever it is given.
 */
export function parseProjectRef(ref) {
  const raw = String(ref ?? "").trim();
  if (!raw) {
    return { ok: false, error: "No project reference. Set FRAMER_PROJECT_URL or pass project_url." };
  }

  if (/^[A-Za-z0-9_-]+$/.test(raw)) return { ok: true, value: raw };

  let url;
  try {
    url = new URL(raw);
  } catch {
    return { ok: false, error: "Invalid project reference: pass a framer.com project URL or a bare project id." };
  }
  if (url.protocol !== "https:") {
    return { ok: false, error: "Project URL must be https." };
  }
  if (url.hostname !== "framer.com" && url.hostname !== "www.framer.com") {
    return { ok: false, error: `Refusing to connect to ${url.hostname}. Only framer.com project URLs are allowed.` };
  }
  if (!url.pathname.startsWith("/projects/")) {
    return { ok: false, error: "Project URL must be of the form https://framer.com/projects/<Name--id>." };
  }
  return { ok: true, value: `https://framer.com${url.pathname}` };
}

/** Keep a string from blowing up the transcript. */
export function truncate(s, max = 8000) {
  const str = typeof s === "string" ? s : String(s ?? "");
  if (str.length <= max) return str;
  return `${str.slice(0, max)}\n… [truncated ${str.length - max} more chars]`;
}

/** Clamp a model-supplied limit into a sane range. */
export function clampLimit(v, fallback, max) {
  const n = Number(v);
  if (!Number.isFinite(n) || n <= 0) return fallback;
  return Math.min(Math.floor(n), max);
}

/**
 * A canvas node arrives as a marshalled class instance. Reduce it to the fields
 * a build agent actually reasons about — dumping every trait of every node is
 * how a canvas read turns into a 40k-token response.
 */
export function slimNode(node, kind = "node") {
  if (!node) return null;
  const out = { id: node.id, kind };
  if (node.name) out.name = node.name;
  if (node.path) out.path = node.path;
  if (typeof node.visible === "boolean") out.visible = node.visible;
  if (typeof node.locked === "boolean" && node.locked) out.locked = true;
  if (node.width !== undefined) out.width = node.width;
  if (node.height !== undefined) out.height = node.height;
  return out;
}

/** Code files: metadata only. Source comes from framer_get_code_file on request. */
export function slimCodeFile(file) {
  if (!file) return null;
  return {
    id: file.id,
    name: file.name,
    path: file.path ?? undefined,
    exports: Array.isArray(file.exports)
      ? file.exports.map((e) => ({ name: e.name, type: e.type })).slice(0, 25)
      : undefined,
  };
}

/** Collections: shape + counts, never the full item set. */
export function slimCollection(collection, fields, itemCount) {
  if (!collection) return null;
  return {
    id: collection.id,
    name: collection.name,
    slug: collection.slug ?? undefined,
    itemCount,
    fields: Array.isArray(fields)
      ? fields.map((f) => ({ id: f.id, name: f.name, type: f.type }))
      : undefined,
  };
}

/**
 * Typecheck diagnostics, ranked errors-first and capped. A build agent needs
 * the first real error far more than it needs the eightieth warning.
 */
export function slimDiagnostics(diags, limit = 40) {
  if (!Array.isArray(diags)) return [];
  const rank = (d) => (String(d.category ?? d.severity ?? "").toLowerCase().startsWith("err") ? 0 : 1);
  return [...diags]
    .sort((a, b) => rank(a) - rank(b))
    .slice(0, limit)
    .map((d) => ({
      severity: d.category ?? d.severity ?? "error",
      code: d.code,
      message: truncate(d.text ?? d.message ?? "", 400),
      line: d.start?.line ?? d.line,
      column: d.start?.offset ?? d.column,
    }));
}

/**
 * Render a dry-run receipt. A blocked write must say exactly what it WOULD have
 * done, so the run is reviewable without re-reading the server source.
 */
export function dryRun(action, payload, gateHint) {
  return {
    dry_run: true,
    would: action,
    payload,
    to_execute: gateHint,
  };
}

/** Collapse an unknown thrown value into a clean, key-free string. */
export function errorText(err, redact) {
  const raw =
    err instanceof Error
      ? `${err.name}: ${err.message}`
      : typeof err === "string"
        ? err
        : JSON.stringify(err ?? "unknown error");
  return truncate(redact(raw), 1200);
}
