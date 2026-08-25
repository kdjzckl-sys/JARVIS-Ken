import { promises as fs } from "fs";
import path from "path";
import os from "os";
import { getVaultPath } from "./vault";

/**
 * Reels data layer — the file-based contract between the overnight reel factory
 * (drafting agents + the Remotion renderer at repo-root jarvis-reels/) and this
 * review pane.
 *
 * Reels live under `areas/reels/queue/<id>/`, one folder per reel:
 *   spec.json    — the reel spec (authoritative schema: jarvis-reels/src/schema.ts)
 *   reel.mp4     — the rendered video (may be absent if not yet rendered)
 *   status.json  — review state (see ReelStatus below)
 *
 * If status.json is missing, the reel is treated as "rendered" and its fields
 * are synthesized from spec.json. We never expose absolute paths to the client.
 */

export type Brand = "auctus" | "altego";
export type ReelStatus = "rendered" | "approved" | "changes_requested" | "posted";

/** The persisted review record. */
export type ReelRecord = {
  id: string;
  slug: string;
  title: string;
  brand: Brand;
  platforms: string[];
  status: ReelStatus;
  caption: string;
  /** The end-card CTA. Carries the coined //keyword that attribution depends on. */
  outro: string;
  hashtags: string[];
  feedback?: string;
  createdAt: string;
  updatedAt: string;
};

/** What the client receives — the record plus whether the mp4 is on disk. */
export type Reel = ReelRecord & { hasVideo: boolean };

/** The slice of spec.json we read to synthesize a record. */
type ReelSpec = {
  brand?: string;
  hook?: string;
  cards?: { text?: string }[];
  outro?: string;
  caption?: string;
  hashtags?: string[];
};

const VALID_ID = /^[a-zA-Z0-9_-]+$/;
const VALID_BRANDS: Brand[] = ["auctus", "altego"];
const VALID_STATUSES: ReelStatus[] = ["rendered", "approved", "changes_requested", "posted"];
const FEEDBACK_MAX = 4000;
const CAPTION_MAX = 8000;

/**
 * The queue directory. Defaults to `<vault>/areas/reels/queue`; override with
 * REELS_DIR for detached factories. Never derived from request input.
 */
export function reelsDir(): string {
  if (process.env.REELS_DIR) return process.env.REELS_DIR;
  return path.join(getVaultPath(), "areas", "reels", "queue");
}

/**
 * Validate + normalize a reel id from untrusted input. Must match
 * ^[a-zA-Z0-9_-]+$ — no slashes, no dots, no traversal. Returns null on reject.
 */
export function safeId(id: string | undefined | null): string | null {
  if (!id || typeof id !== "string") return null;
  if (id.length > 128) return null;
  if (!VALID_ID.test(id)) return null;
  return id;
}

/**
 * Resolve the on-disk path for a reel's mp4, fail-closed. Returns null unless
 * the id is valid AND the resolved path stays strictly inside reelsDir().
 * Defense in depth on top of safeId — the textual check can't be bypassed, but
 * we confirm containment after resolution regardless.
 */
export function resolveReelVideoPath(id: string): string | null {
  const clean = safeId(id);
  if (!clean) return null;
  // Normalize the root to OS-native separators first — REELS_DIR may use forward
  // slashes while path.resolve() emits backslashes on Windows, which would make
  // the containment check below spuriously fail (and 404 a real file).
  const root = path.resolve(reelsDir());
  const abs = path.resolve(root, clean, "reel.mp4");
  const rootWithSep = root.endsWith(path.sep) ? root : root + path.sep;
  if (!abs.startsWith(rootWithSep)) return null;
  return abs;
}

function slugify(s: string): string {
  return s
    .toLowerCase()
    .trim()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 64);
}

function coerceBrand(v: unknown): Brand {
  return v === "altego" ? "altego" : "auctus";
}

function coerceStatus(v: unknown): ReelStatus {
  return VALID_STATUSES.includes(v as ReelStatus) ? (v as ReelStatus) : "rendered";
}

function coerceStringArray(v: unknown): string[] {
  if (!Array.isArray(v)) return [];
  return v.filter((x): x is string => typeof x === "string").map((x) => x.trim()).filter(Boolean);
}

/** Default platforms when synthesizing from spec.json (status.json is authoritative). */
function defaultPlatforms(brand: Brand): string[] {
  return brand === "auctus" ? ["linkedin"] : ["instagram"];
}

async function fileExists(p: string): Promise<boolean> {
  try {
    const st = await fs.stat(p);
    return st.isFile();
  } catch {
    return false;
  }
}

async function readJson<T>(p: string): Promise<T | null> {
  try {
    const raw = await fs.readFile(p, "utf8");
    return JSON.parse(raw) as T;
  } catch {
    return null;
  }
}

/** Synthesize a record from spec.json when status.json is absent. */
function recordFromSpec(id: string, spec: ReelSpec | null, mtime: string): ReelRecord {
  const brand = coerceBrand(spec?.brand);
  const title = (spec?.hook ?? "").trim() || id;
  return {
    id,
    slug: slugify(title) || id,
    title,
    brand,
    platforms: defaultPlatforms(brand),
    status: "rendered",
    caption: (spec?.caption ?? "").slice(0, CAPTION_MAX),
    outro: (spec?.outro ?? "").slice(0, CAPTION_MAX),
    hashtags: coerceStringArray(spec?.hashtags),
    createdAt: mtime,
    updatedAt: mtime,
  };
}

/** Normalize a parsed status.json into a trusted record (clamps every field). */
function normalizeStatus(id: string, raw: Record<string, unknown>, spec: ReelSpec | null, mtime: string): ReelRecord {
  const brand = coerceBrand(raw.brand ?? spec?.brand);
  const title = (typeof raw.title === "string" && raw.title.trim()) || (spec?.hook ?? "").trim() || id;
  const platforms = coerceStringArray(raw.platforms);
  const feedback = typeof raw.feedback === "string" ? raw.feedback.slice(0, FEEDBACK_MAX) : undefined;
  return {
    id,
    slug: (typeof raw.slug === "string" && slugify(raw.slug)) || slugify(title) || id,
    title,
    brand,
    platforms: platforms.length ? platforms : defaultPlatforms(brand),
    status: coerceStatus(raw.status),
    caption: ((typeof raw.caption === "string" ? raw.caption : spec?.caption) ?? "").slice(0, CAPTION_MAX),
    outro: ((typeof raw.outro === "string" ? raw.outro : spec?.outro) ?? "").slice(0, CAPTION_MAX),
    hashtags: raw.hashtags !== undefined ? coerceStringArray(raw.hashtags) : coerceStringArray(spec?.hashtags),
    ...(feedback ? { feedback } : {}),
    createdAt: (typeof raw.createdAt === "string" && raw.createdAt) || mtime,
    updatedAt: (typeof raw.updatedAt === "string" && raw.updatedAt) || mtime,
  };
}

async function loadRecord(id: string): Promise<ReelRecord | null> {
  const clean = safeId(id);
  if (!clean) return null;
  const dir = path.join(reelsDir(), clean);
  const specPath = path.join(dir, "spec.json");
  const statusPath = path.join(dir, "status.json");

  const [spec, status] = await Promise.all([
    readJson<ReelSpec>(specPath),
    readJson<Record<string, unknown>>(statusPath),
  ]);

  // A folder is only a reel if it carries a spec or a status.
  if (!spec && !status) return null;

  // mtime as a sensible default timestamp when records omit one.
  let mtime = new Date().toISOString();
  try {
    const st = await fs.stat(status ? statusPath : specPath);
    mtime = st.mtime.toISOString();
  } catch {
    /* keep now() */
  }

  return status ? normalizeStatus(clean, status, spec, mtime) : recordFromSpec(clean, spec, mtime);
}

/** Status order for the review queue: needs-review first. */
const STATUS_ORDER: Record<ReelStatus, number> = {
  rendered: 0,
  changes_requested: 1,
  approved: 2,
  posted: 3,
};

/** Load every reel in the queue, grouped/sorted for review (rendered first). */
export async function listReels(): Promise<Reel[]> {
  let entries: import("fs").Dirent[];
  try {
    entries = await fs.readdir(reelsDir(), { withFileTypes: true });
  } catch {
    return []; // queue dir not created yet — empty state
  }

  const ids = entries.filter((e) => e.isDirectory() && safeId(e.name)).map((e) => e.name);

  const reels: Reel[] = [];
  await Promise.all(
    ids.map(async (id) => {
      const rec = await loadRecord(id);
      if (!rec) return;
      const hasVideo = await fileExists(path.join(reelsDir(), id, "reel.mp4"));
      reels.push({ ...rec, hasVideo });
    }),
  );

  reels.sort((a, b) => {
    const byStatus = STATUS_ORDER[a.status] - STATUS_ORDER[b.status];
    if (byStatus !== 0) return byStatus;
    return b.updatedAt.localeCompare(a.updatedAt); // newest first within a group
  });

  return reels;
}

/** Read a single reel (with video presence). */
export async function getReel(id: string): Promise<Reel | null> {
  const rec = await loadRecord(id);
  if (!rec) return null;
  const hasVideo = await fileExists(path.join(reelsDir(), rec.id, "reel.mp4"));
  return { ...rec, hasVideo };
}

/**
 * Persist a status patch atomically (temp file in the same dir, then rename).
 * Untrusted input is clamped through normalizeStatus before it touches disk.
 * Returns the new reel, or null if the reel doesn't exist / id is invalid.
 */
export async function updateReelStatus(
  id: string,
  patch: { status: ReelStatus; feedback?: string },
): Promise<Reel | null> {
  const clean = safeId(id);
  if (!clean) return null;
  if (!VALID_STATUSES.includes(patch.status)) return null;

  const current = await loadRecord(clean);
  if (!current) return null;

  const now = new Date().toISOString();
  const next: ReelRecord = {
    ...current,
    status: patch.status,
    updatedAt: now,
    createdAt: current.createdAt || now,
  };

  if (patch.status === "changes_requested") {
    next.feedback = (patch.feedback ?? "").slice(0, FEEDBACK_MAX);
  } else if (patch.feedback !== undefined) {
    next.feedback = patch.feedback.slice(0, FEEDBACK_MAX);
  }

  const dir = path.join(reelsDir(), clean);
  const finalPath = path.join(dir, "status.json");
  const tmpPath = path.join(dir, `.status.${process.pid}.${Date.now()}.${Math.random().toString(36).slice(2)}.tmp`);
  const body = JSON.stringify(next, null, 2) + os.EOL;

  try {
    await fs.writeFile(tmpPath, body, { encoding: "utf8", mode: 0o600 });
    await fs.rename(tmpPath, finalPath);
  } catch {
    try {
      await fs.unlink(tmpPath);
    } catch {
      /* best effort cleanup */
    }
    return null;
  }

  const hasVideo = await fileExists(path.join(dir, "reel.mp4"));
  return { ...next, hasVideo };
}

export { VALID_BRANDS, VALID_STATUSES };
