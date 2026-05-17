import "server-only";
import matter from "gray-matter";
import {
  bulletList,
  normalizeHeading,
  readMd,
  splitH2Sections,
  stripH1,
} from "./md";
import { FILES } from "./paths";
import type {
  Area,
  AreaDetail,
  AreaSlug,
  Cadence,
  CadenceAnchor,
  CadenceBlock,
  Compass,
  FocusContract,
  FocusContractRow,
  InboxItem,
} from "./types";
import fs from "node:fs/promises";
import path from "node:path";

// ─────────────────────────────────────────────────────────────────
// Compass
// ─────────────────────────────────────────────────────────────────

export async function parseCompass(): Promise<Compass | null> {
  const { raw, exists } = await readMd(FILES.compass());
  if (!exists || !raw.trim()) return null;
  const { content } = matter(raw);

  const refreshedAt = pickQuoteLine(content, /Refreshed:\s*(.+)$/m);
  const nextRefreshDueAt = pickQuoteLine(
    content,
    /Next refresh due:\s*(.+)$/m,
  );
  const quarter = pickFirstH1Quarter(content);

  const sections = splitH2Sections(content);
  const get = (k: string) => sections[normalizeHeading(k)] ?? "";

  // The template uses "[ ]" as placeholder — treat as empty.
  const clean = (s: string) => {
    const stripped = s.trim();
    if (!stripped || stripped === "[ ]" || stripped === "[]") return "";
    // Drop leading description paragraph from template if present.
    // Sections often have "Question text…" on first line, then [ ].
    return stripped;
  };

  const three = bulletList(get("the three things that if true in 90 days mean im on track"))
    .concat(bulletList(get("the three things that, if true in 90 days, mean i'm on track")))
    .filter(Boolean);

  const daysUntilRefresh = (() => {
    if (!nextRefreshDueAt) return null;
    const d = parseLooseDate(nextRefreshDueAt);
    if (!d) return null;
    const diff = Math.round(
      (d.getTime() - Date.now()) / (1000 * 60 * 60 * 24),
    );
    return diff;
  })();

  return {
    quarter,
    refreshedAt,
    nextRefreshDueAt,
    theBet: clean(get("the bet")),
    thisWorked: clean(get("what \"this worked\" looks like")) || clean(get("what this worked looks like")),
    walkingToward: clean(get("who im walking toward")) || clean(get("who i'm walking toward")),
    walkingAway: clean(get("who im walking away from")) || clean(get("who i'm walking away from")),
    refuseToTrade: clean(get("what i refuse to trade")),
    threeThings90d: three.slice(0, 3),
    daysUntilRefresh,
  };
}

function pickFirstH1Quarter(md: string): string | null {
  const m = md.match(/^#\s+Compass\s*—?\s*(.+)$/m);
  return m ? m[1].trim() : null;
}

function pickQuoteLine(md: string, re: RegExp): string | null {
  const m = md.match(re);
  if (!m) return null;
  const v = m[1].trim().replace(/^\[|\]$/g, "").trim();
  return v || null;
}

function parseLooseDate(s: string): Date | null {
  if (!s) return null;
  const d = new Date(s);
  return Number.isNaN(d.getTime()) ? null : d;
}

// ─────────────────────────────────────────────────────────────────
// Today's focus contract
// ─────────────────────────────────────────────────────────────────

export async function parseToday(): Promise<FocusContract | null> {
  const { raw, exists } = await readMd(FILES.today());
  if (!exists || !raw.trim()) return null;
  // Treat the placeholder file as "no contract".
  if (/^_No contract yet/m.test(raw)) {
    return { date: null, on: [], off: [] };
  }

  const date =
    raw.match(/^#\s+Focus Contract\s*—?\s*(.+)$/m)?.[1].trim() ?? null;
  const sections = splitH2Sections(raw);
  const on = parseContractRows(sections[normalizeHeading("ON today")] ?? "");
  const off = parseContractRows(
    sections[normalizeHeading("OFF today (and when they come back)")] ?? "",
  );
  return { date, on, off };
}

function parseContractRows(md: string): FocusContractRow[] {
  return bulletList(md).map((line) => {
    // ON pattern:  **<area>** — outcome: <text>
    const onMatch = line.match(/\*\*(.+?)\*\*\s*—\s*outcome:\s*(.+)$/i);
    if (onMatch) {
      return { area: onMatch[1].trim(), outcome: onMatch[2].trim() };
    }
    // OFF pattern: <area> → <date/time>
    const offMatch = line.match(/^(.+?)\s*→\s*(.+)$/);
    if (offMatch) {
      return { area: offMatch[1].trim(), returnsAt: offMatch[2].trim() };
    }
    return { area: line.replace(/^\*\*|\*\*$/g, "").trim() };
  });
}

// ─────────────────────────────────────────────────────────────────
// Cadence
// ─────────────────────────────────────────────────────────────────

export async function parseCadence(): Promise<Cadence | null> {
  const { raw, exists, mtime } = await readMd(FILES.cadence());
  if (!exists || !raw.trim()) return null;
  const sections = splitH2Sections(raw);

  const anchorsMd =
    sections[normalizeHeading("Fixed anchors (don't move)")] ??
    sections[normalizeHeading("Fixed anchors")] ??
    "";
  const anchors: CadenceAnchor[] = bulletList(anchorsMd).map((line) => {
    const m = line.match(/^(.+?):\s*(.+)$/);
    return m
      ? { label: m[1].trim(), when: m[2].trim() }
      : { label: line, when: "" };
  });

  // Work blocks — H3 sections inside the "Work blocks" H2.
  const workBlocksMd =
    sections[normalizeHeading("Work blocks (named, domain-locked)")] ??
    sections[normalizeHeading("Work blocks")] ??
    "";
  const blocks = parseCadenceBlocks(workBlocksMd);

  const bufferMd = sections[normalizeHeading("Buffer")] ?? "";
  const offMd =
    sections[normalizeHeading("Off-hours")] ??
    sections[normalizeHeading("Off hours")] ??
    "";

  return {
    lastEditedAt: mtime ? mtime.toISOString() : null,
    anchors,
    blocks,
    bufferWhen: pluckField(bufferMd, "When") ?? bufferMd.trim(),
    offHours: pluckField(offMd, "When") ?? offMd.trim(),
  };
}

function parseCadenceBlocks(md: string): CadenceBlock[] {
  const chunks = md.split(/^###\s+/m).slice(1);
  return chunks.map((chunk) => {
    const lines = chunk.split(/\r?\n/);
    const name = (lines.shift() ?? "").trim();
    const body = lines.join("\n");
    const when = pluckField(body, "When") ?? "";
    const hours = pluckField(body, "Total hours/week");
    const shape = pluckField(body, "Shape") ?? "";
    const belongs = pluckField(body, "Belongs") ?? "";
    const doesNot = pluckField(body, "Does NOT belong") ?? "";
    return {
      name,
      when,
      hoursPerWeek: hours ? parseInt(hours, 10) || null : null,
      shape,
      belongs,
      doesNotBelong: doesNot,
    };
  });
}

function pluckField(md: string, key: string): string | null {
  const re = new RegExp(`^-\\s*${escapeRegex(key)}:\\s*(.+)$`, "mi");
  const m = md.match(re);
  if (!m) return null;
  const v = m[1].trim().replace(/^\[|\]$/g, "").trim();
  return v || null;
}

function escapeRegex(s: string): string {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

// ─────────────────────────────────────────────────────────────────
// Areas — list + detail
// ─────────────────────────────────────────────────────────────────

export async function listAreas(): Promise<Area[]> {
  try {
    const entries = await fs.readdir(FILES.areasDir(), { withFileTypes: true });
    const slugs = entries
      .filter((e) => e.isDirectory())
      .map((e) => e.name)
      .filter((n) => !n.startsWith("."));
    return Promise.all(
      slugs.map(async (slug): Promise<Area> => {
        const displayName = await deriveAreaDisplayName(slug);
        const last = await mostRecentMtime([
          FILES.areaState(slug),
          FILES.areaParked(slug),
        ]);
        return {
          slug,
          displayName,
          lastTouchedAt: last ? last.toISOString() : null,
        };
      }),
    );
  } catch (err) {
    if ((err as NodeJS.ErrnoException).code === "ENOENT") return [];
    throw err;
  }
}

async function deriveAreaDisplayName(slug: AreaSlug): Promise<string> {
  const { raw } = await readMd(FILES.areaState(slug));
  const h1 = raw.match(/^#\s+(.+)$/m);
  if (h1) return h1[1].trim();
  return slug
    .split(/[-_]/)
    .map((s) => s.charAt(0).toUpperCase() + s.slice(1))
    .join(" ");
}

async function mostRecentMtime(filepaths: string[]): Promise<Date | null> {
  let best: Date | null = null;
  for (const f of filepaths) {
    try {
      const stat = await fs.stat(f);
      if (!best || stat.mtime > best) best = stat.mtime;
    } catch {
      /* ignore missing */
    }
  }
  return best;
}

export async function getArea(slug: AreaSlug): Promise<AreaDetail | null> {
  const state = await readMd(FILES.areaState(slug));
  const parked = await readMd(FILES.areaParked(slug));
  if (!state.exists && !parked.exists) return null;

  const displayName = await deriveAreaDisplayName(slug);
  const last = await mostRecentMtime([
    FILES.areaState(slug),
    FILES.areaParked(slug),
  ]);

  const stateSections = splitH2Sections(stripH1(state.raw));
  const parkedSections = splitH2Sections(stripH1(parked.raw));

  // Parsed parked may have a "Last parked: <date>" line in the pre.
  const lastParkedAt = parked.exists
    ? parked.raw.match(/Last parked:\s*(.+)$/m)?.[1].trim() ?? null
    : null;

  return {
    slug,
    displayName,
    lastTouchedAt: last ? last.toISOString() : null,
    state: {
      currentStateMd:
        stateSections[normalizeHeading("Current state")] ?? "",
      openThreadsMd:
        stateSections[normalizeHeading("Open threads")] ?? "",
      recentContextMd:
        stateSections[normalizeHeading("Recent context")] ?? "",
    },
    parked: parked.exists
      ? {
          lastParkedAt:
            lastParkedAt && lastParkedAt !== "—" ? lastParkedAt : null,
          bodyMd: parked.raw.trim(),
        }
      : null,
  };
}

// ─────────────────────────────────────────────────────────────────
// Inbox
// ─────────────────────────────────────────────────────────────────

export async function readInboxItems(): Promise<InboxItem[]> {
  const { raw, exists } = await readMd(FILES.inbox());
  if (!exists) return [];
  return bulletList(raw).map((line) => {
    // - [2026-05-13 14:32] [DECISION] some text
    const ts = line.match(/^\[([^\]]+)\]\s*(.*)$/);
    if (!ts) return { raw: line, timestamp: null, text: line, tag: null };
    const rest = ts[2];
    const tagMatch = rest.match(/^\[(DECISION)\]\s*(.*)$/);
    return {
      raw: line,
      timestamp: ts[1],
      text: tagMatch ? tagMatch[2] : rest,
      tag: tagMatch ? (tagMatch[1] as "DECISION") : null,
    };
  });
}

// ─────────────────────────────────────────────────────────────────
// Daily notes — list + read
// ─────────────────────────────────────────────────────────────────

export async function listDailyNoteFiles(): Promise<string[]> {
  try {
    const entries = await fs.readdir(FILES.journalDailyDir());
    return entries
      .filter((f) => /^\d{4}-\d{2}-\d{2}\.md$/.test(f))
      .map((f) => f.replace(/\.md$/, ""))
      .sort()
      .reverse();
  } catch (err) {
    if ((err as NodeJS.ErrnoException).code === "ENOENT") return [];
    throw err;
  }
}

export async function readDailyNoteRaw(date: string): Promise<string> {
  const { raw } = await readMd(FILES.journalDaily(date));
  return raw;
}

// ─────────────────────────────────────────────────────────────────
// Sync status — whether the vault is reachable + newest file mtime
// ─────────────────────────────────────────────────────────────────

export async function vaultSyncStatus() {
  const { VAULT_PATH } = await import("./paths");
  if (!VAULT_PATH) {
    return { vaultPath: "(unset)", readableNow: false, newestFileMtime: null };
  }
  try {
    const stat = await fs.stat(VAULT_PATH);
    // approximate "newest file" by checking a few hot paths
    const newest = await mostRecentMtime([
      FILES.compass(),
      FILES.today(),
      FILES.inbox(),
      FILES.cadence(),
    ]);
    return {
      vaultPath: VAULT_PATH,
      readableNow: stat.isDirectory(),
      newestFileMtime: newest ? newest.toISOString() : null,
    };
  } catch {
    return {
      vaultPath: VAULT_PATH,
      readableNow: false,
      newestFileMtime: null,
    };
  }
}

// Re-export path helper for the capture API route.
export { path };
