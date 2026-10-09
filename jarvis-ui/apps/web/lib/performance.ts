import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import type { ReelRecord } from "./reels";
import { etToday } from "./day.mjs";

/**
 * Ground-truth capture — the write side of the [GT] seam.
 *
 * `bin/loops/reflect-gt.ps1` distills lessons from what the MARKET rewarded
 * (posts that booked calls) rather than what the judge rewarded. It reads a
 * per-brand JSONL store that, until now, only `bin/loops/log-post.ps1 register`
 * could write — a manual CLI call at post time, from a terminal, about content
 * that lives in the cockpit. It was never once called: the store has been 0
 * bytes since it was committed, and zero [GT] lessons exist.
 *
 * This closes that gap by writing the row at the moment the cockpit already
 * knows a reel went live (`mark_posted`), so the only manual act left is
 * logging the outcome days later.
 *
 * Row shape is byte-compatible with log-post.ps1 so both writers and
 * reflect-gt.ps1 agree:
 *   { id, posted, platform, cta_keyword, hook, impressions, replies,
 *     calls_booked, status, snapshot }
 *
 * Store: <vault>/areas/content/<brand>/performance.jsonl — the exact paths
 * reflect-content.ps1 already passes as -Store for auctus and altego.
 *
 * Written BOM-LESS UTF-8 via append (never read-modify-rename): the store is
 * append-only, and a rename under the cockpit's status poll is what dropped
 * writes in the deals.json bug.
 */

/** One line of the performance store. Field names are the PS contract — do not rename. */
export type PerformanceRow = {
  id: string;
  posted: string;
  platform: string;
  cta_keyword: string;
  hook: string;
  impressions: number | null;
  replies: number | null;
  calls_booked: number | null;
  status: "posted" | "measured";
  snapshot: string;
};

const HOOK_MAX = 140;

/** The per-brand store + archive dir. Mirrors reflect-content.ps1's -Store paths. */
function brandDir(brand: string): string {
  return path.join(getVaultPath(), "areas", "content", brand);
}

export function performanceStorePath(brand: string): string {
  return path.join(brandDir(brand), "performance.jsonl");
}

/**
 * ASCII-clean a label field, matching log-post.ps1's normalization exactly.
 * Snapshots keep full UTF-8; this field stays ASCII so no downstream ANSI read
 * (PS 5.1 is the consumer) can mangle it.
 */
function toAsciiLabel(s: string): string {
  return s
    .replace(/[‘’‛]/g, "'")
    .replace(/[“”]/g, '"')
    .replace(/[—–]/g, "-")
    .replace(/…/g, "...")
    .replace(/[^\x20-\x7E]/g, "")
    .slice(0, HOOK_MAX);
}

/**
 * Extract the coined CTA keyword — the attribution key. Same pattern as
 * log-post.ps1: `Reply "seam"`. Empty string when the post coined none, which
 * reflect-gt treats as unattributable rather than guessing.
 */
export function extractCtaKeyword(text: string): string {
  // Two authored forms have to be recognised here, because a keyword this
  // function fails to see is an outcome that can never be traced to a reel:
  //
  //   1. `(//workflow)` — what the reel generators actually emit (132/168 of
  //      the Auctus queue on 2026-08-25). This form was NEVER matched by the
  //      original `reply "X"` regex, so every reel would have logged an empty
  //      keyword the moment it was posted.
  //   2. `reply "X"` / `comment "X"` / `DM "X"` — the hand-written LinkedIn
  //      form, kept so existing drafts keep resolving.
  // The leading (?:^|[^:\w/]) guard keeps `https://example.com` from resolving
  // to the keyword "example" — a URL in a caption would otherwise poison the
  // attribution field with a hostname.
  const slash = /(?:^|[^:\w/])\/\/([A-Za-z0-9][A-Za-z0-9_-]*)/.exec(text);
  if (slash) return slash[1].toLowerCase();
  const quoted = /\b(?:reply|comment|dm|text)\s+["']([A-Za-z0-9][A-Za-z0-9_-]*)["']/i.exec(text);
  return quoted ? quoted[1].toLowerCase() : "";
}

/**
 * Platforms a posted piece can be logged against. Mirrors log-post.ps1's
 * $KnownPlatforms so both writers of the store speak the same vocabulary.
 */
export const KNOWN_PLATFORMS = [
  "linkedin",
  "instagram",
  "tiktok",
  "youtube",
  "x",
  "reddit",
  "newsletter",
  "email",
  "other",
] as const;

/**
 * PLATFORM IS EVIDENCE, NOT A LABEL (2026-10-09). This used to log
 * `reel.platforms[0]`, the first platform the SPEC planned for. Every Auctus
 * spec lists linkedin first, so a reel Kenneth posted to Instagram registered
 * as a LinkedIn post, which corrupts exactly the per-channel contrast the [GT]
 * rows exist for. The planned list says where a reel MIGHT go; only the person
 * who posted it knows where it went. So the platform must be supplied by the
 * mark-posted action, and anything else is refused rather than guessed - even a
 * single-platform spec, because that is still the plan, not the post.
 */
export function resolvePostedPlatform(
  given: unknown,
): { platform: string } | { error: string } {
  if (typeof given !== "string" || !given.trim()) {
    return { error: "platform required: say where this reel was posted" };
  }
  const g = given.trim().toLowerCase();
  if (!(KNOWN_PLATFORMS as readonly string[]).includes(g)) {
    return { error: `unknown platform "${given.slice(0, 40)}"` };
  }
  return { platform: g };
}

/** Read the ids already in the store, so a double-click can't double-log. */
async function existingIds(storePath: string): Promise<Set<string>> {
  const ids = new Set<string>();
  let raw: string;
  try {
    raw = await fs.readFile(storePath, "utf8");
  } catch {
    return ids; // no store yet
  }
  for (const line of raw.replace(/^﻿/, "").split(/\r?\n/)) {
    const t = line.trim();
    if (!t) continue;
    try {
      const row = JSON.parse(t) as { id?: unknown };
      if (typeof row.id === "string") ids.add(row.id);
    } catch {
      /* skip an unparseable line rather than failing the whole append */
    }
  }
  return ids;
}

/**
 * Record a reel that just went live. Idempotent by reel id.
 *
 * Returns what happened so the caller can surface it — a silent no-op here is
 * precisely how this lane stayed empty for months, so failure is reported, not
 * swallowed. Never throws: a logging fault must not fail the status update the
 * user actually asked for.
 */
export async function logPostedReel(
  reel: ReelRecord,
  platform: string,
): Promise<{ logged: boolean; reason?: string; id?: string; cta_keyword?: string; platform?: string }> {
  try {
    // Re-checked here as well as in the route: this is the only writer, so it
    // must not depend on every caller remembering to validate.
    const resolved = resolvePostedPlatform(platform);
    if ("error" in resolved) {
      return { logged: false, reason: resolved.error, id: reel.id };
    }

    const dir = brandDir(reel.brand);
    const archiveDir = path.join(dir, "archive");
    const storePath = performanceStorePath(reel.brand);

    const seen = await existingIds(storePath);
    if (seen.has(reel.id)) {
      return { logged: false, reason: "already logged", id: reel.id };
    }

    await fs.mkdir(archiveDir, { recursive: true });

    // Snapshot the copy as posted — reflect-gt reads these to contrast winners
    // against duds, so the text must survive even if the queue is pruned.
    const body = reel.caption?.trim() ? reel.caption : reel.title;
    const snapshotRel = path.join("areas", "content", reel.brand, "archive", `${reel.id}.md`);
    await fs.writeFile(path.join(archiveDir, `${reel.id}.md`), body, { encoding: "utf8" });

    // The coined keyword is authored in the OUTRO end-card, not the caption
    // (132/168 of the Auctus queue on 2026-08-25 vs 4/209 captions). Reading
    // only the caption is why this field would have logged empty on every reel.
    // Caption wins when both carry one — it is what the viewer can still read
    // after the video ends.
    const keyword =
      extractCtaKeyword(body) || extractCtaKeyword(reel.outro ?? "");

    const row: PerformanceRow = {
      id: reel.id,
      // ET: this is the day KENNETH posted the piece, and posting happens in
      // the evening. On UTC every late post was dated the next day, which then
      // misaligns the performance window against the platform's own numbers.
      posted: etToday(),
      platform: resolved.platform,
      cta_keyword: keyword,
      hook: toAsciiLabel(reel.title || reel.id),
      impressions: null,
      replies: null,
      calls_booked: null,
      status: "posted",
      snapshot: snapshotRel,
    };

    // Append-only, BOM-less, single write — no temp+rename (see header).
    await fs.appendFile(storePath, JSON.stringify(row) + "\n", { encoding: "utf8" });

    return { logged: true, id: row.id, cta_keyword: row.cta_keyword, platform: row.platform };
  } catch (err) {
    return { logged: false, reason: err instanceof Error ? err.message : "write failed" };
  }
}
