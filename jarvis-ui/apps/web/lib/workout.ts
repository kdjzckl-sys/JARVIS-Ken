import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "@/lib/vault";

/**
 * Resolve TODAY'S training session, live, from Bolt's current block.
 *
 * Mirrors bin/agents/daily-workout.ps1 in TypeScript so the cockpit /train route
 * is self-sufficient: it computes the session on each request instead of relying
 * on the 5am file-writer having fired. Read-only; sandboxed to the vault root via
 * getVaultPath(). No LLM.
 */

const DOW_ABBR = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"] as const;
const DOW_FULL = [
  "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
] as const;

export type Intensity = "high" | "moderate" | "low";
export const INTENSITIES: Intensity[] = ["high", "moderate", "low"];

/**
 * The day's planned CNS demand, off the day header (`**Mon** — planned: HIGH`).
 *
 * This is a DIFFERENT AXIS from Intensity. CNS is what Bolt planned for the day;
 * Intensity is how Kenneth feels that morning and which of the three readiness
 * variants he taps. They must never be mapped onto each other: a LOW-CNS day's
 * prescribed session is still its `### High` readiness variant — the A-effort
 * version of an easy day — not its `### Low` one.
 */
export type CnsTag = "HIGH" | "LOW" | "OFF";

/** The three readiness-scaled versions of today's session, when Bolt has baked
 *  them into the block. Each value is the markdown body for that intensity. */
export interface WorkoutVariants {
  high: string | null;
  moderate: string | null;
  low: string | null;
}

/** One row of the weekly training log (areas/health/training-log.csv). */
export interface LogEntry {
  date: string; // YYYY-MM-DD
  day: string; // Mon..Sun
  intensity: Intensity;
  block: string; // brief slug the session came from
}

export interface TodayWorkout {
  dayFull: string;
  dayAbbr: string;
  date: string; // local YYYY-MM-DD
  phase: string;
  /** Today's planned CNS demand from the day header, when it carries one.
   *  Displayed as context — it does NOT choose a readiness variant. */
  cnsTag: CnsTag | null;
  /** Three readiness-scaled options, when the block bakes them in. Null when the
   *  current block predates the variant format — fall back to sectionMarkdown. */
  variants: WorkoutVariants | null;
  /** The whole day section, used when variants are absent (legacy blocks). */
  sectionMarkdown: string | null;
  briefRel: string | null;
  /** Slug of the current block (for stamping the log). */
  blockSlug: string | null;
  /** This week's logged sessions, Mon..Sun for the ISO week containing `now`. */
  week: (LogEntry | null)[];
}

async function readFileOrNull(p: string): Promise<string | null> {
  try {
    return await fs.readFile(p, "utf8");
  } catch {
    return null;
  }
}

/** Resolve the current block's repo-relative path from the area pointer, with a
 *  newest-brief fallback. */
async function resolveCurrentBriefRel(root: string): Promise<string | null> {
  const area = await readFileOrNull(
    path.join(root, "areas", "health", "training-plan.md"),
  );
  if (area) {
    const m = area.match(/^Current block:\s*`([^`\r\n]+)`/im);
    if (m) return m[1].trim();
  }
  // Fallback: newest program/revision brief in the bolt folder.
  const boltDir = path.join(root, "JARVIS", "wiki", "raw", "agents", "bolt");
  try {
    const files = (await fs.readdir(boltDir)).filter((f) => f.endsWith(".md"));
    if (files.length) {
      const stated = await Promise.all(
        files.map(async (f) => ({
          f,
          m: (await fs.stat(path.join(boltDir, f))).mtimeMs,
        })),
      );
      stated.sort((a, b) => b.m - a.m);
      return `JARVIS/wiki/raw/agents/bolt/${stated[0].f}`;
    }
  } catch {
    /* no bolt dir yet */
  }
  return null;
}

/** Pull the "**<Day> ...**" block out of the brief: from the day header line to
 *  the next day header or the next "## " section. */
function extractDaySection(brief: string, abbr: string): string | null {
  const lines = brief.split(/\r?\n/);
  const dayHeader = /^\*\*(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\b/;
  const start = new RegExp("^\\*\\*" + abbr + "\\b");
  const out: string[] = [];
  let inSection = false;
  for (const l of lines) {
    if (inSection) {
      if (/^\s*##\s/.test(l) || dayHeader.test(l)) break;
      out.push(l);
    } else if (start.test(l)) {
      inSection = true;
      out.push(l);
    }
  }
  const text = out.join("\n").trim();
  return text || null;
}

/** Read the planned CNS tag off a day header line (`**Mon** — planned: HIGH`).
 *  Prefers the explicit `planned:` form; falls back to a word scan for headers
 *  written before the contract. Returns null when the header carries no tag. */
function cnsFromHeader(daySection: string | null): CnsTag | null {
  if (!daySection) return null;
  const first = daySection.split(/\r?\n/, 1)[0].toUpperCase();
  const m = first.match(/PLANNED:\s*(HIGH|LOW|OFF)\b/);
  if (m) return m[1] as CnsTag;
  // Legacy headers: check OFF/REST first so "**Sun** — OFF, no high work" can't
  // read as a HIGH day off its trailing prose.
  if (/\b(OFF|REST)\b/.test(first)) return "OFF";
  if (/\bHIGH\b/.test(first)) return "HIGH";
  if (/\bLOW\b/.test(first)) return "LOW";
  return null;
}

/** Split a day section into its `### High` / `### Moderate` / `### Low`
 *  readiness variants. Returns null when the section carries no such headers
 *  (legacy single-session blocks). Header matching is case-insensitive and
 *  tolerates "Mod" for "Moderate". */
function parseVariants(daySection: string | null): WorkoutVariants | null {
  if (!daySection) return null;
  const lines = daySection.split(/\r?\n/);
  const buckets: Record<Intensity, string[]> = { high: [], moderate: [], low: [] };
  let current: Intensity | null = null;
  let found = false;
  for (const l of lines) {
    const h = l.match(/^\s*###\s+(high|mod(?:erate)?|low)\b/i);
    if (h) {
      const key = h[1].toLowerCase();
      current = key.startsWith("mod") ? "moderate" : (key as Intensity);
      found = true;
      continue; // drop the header line itself; the buttons label the intensity
    }
    if (current) buckets[current].push(l);
  }
  if (!found) return null;
  const trim = (a: string[]): string | null => {
    const t = a.join("\n").trim();
    return t || null;
  };
  return { high: trim(buckets.high), moderate: trim(buckets.moderate), low: trim(buckets.low) };
}

const LOG_REL = path.join("areas", "health", "training-log.csv");

/** Monday-of-week (local) for the ISO-style week containing `d`. Week runs
 *  Mon..Sun to match Bolt's template. */
function mondayOf(d: Date): Date {
  const copy = new Date(d.getFullYear(), d.getMonth(), d.getDate());
  const dow = copy.getDay(); // 0=Sun..6=Sat
  const delta = dow === 0 ? -6 : 1 - dow; // back up to Monday
  copy.setDate(copy.getDate() + delta);
  return copy;
}

function ymd(d: Date): string {
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

/** Parse the append-only training-log.csv into a date->entry map. Tolerates a
 *  header row, blank lines, and quoted block slugs. Never throws. */
async function readLogEntries(root: string): Promise<Map<string, LogEntry>> {
  const raw = await readFileOrNull(path.join(root, LOG_REL));
  const map = new Map<string, LogEntry>();
  if (!raw) return map;
  for (const line of raw.split(/\r?\n/)) {
    const t = line.trim();
    if (!t || /^date\s*,/i.test(t)) continue;
    // date,day,intensity,block  — block may be quoted and contain commas.
    const m = t.match(/^([0-9]{4}-[0-9]{2}-[0-9]{2}),\s*([A-Za-z]{3}),\s*(high|moderate|low),\s*(.*)$/i);
    if (!m) continue;
    const block = m[4].trim().replace(/^"(.*)"$/, "$1");
    // Last write wins for a given date (a re-pick overrides an earlier one).
    map.set(m[1], {
      date: m[1],
      day: m[2],
      intensity: m[3].toLowerCase() as Intensity,
      block,
    });
  }
  return map;
}

/** The current Mon..Sun week's log rows, aligned to weekday slots (index 0=Mon).
 *  A slot is null when nothing was logged that day. */
export async function readWeek(now: Date = new Date()): Promise<(LogEntry | null)[]> {
  const root = getVaultPath();
  const entries = await readLogEntries(root);
  const mon = mondayOf(now);
  const out: (LogEntry | null)[] = [];
  for (let i = 0; i < 7; i++) {
    const d = new Date(mon.getFullYear(), mon.getMonth(), mon.getDate() + i);
    out.push(entries.get(ymd(d)) ?? null);
  }
  return out;
}

/**
 * Append (or override) today's picked session in the training log. Append-only:
 * a re-pick writes a new row rather than mutating an old one, and readLogEntries'
 * last-write-wins collapses same-day rows. Vault-scoped; creates the file with a
 * header on first write.
 */
export async function appendLogEntry(entry: LogEntry): Promise<void> {
  const root = getVaultPath();
  const abs = path.join(root, LOG_REL);
  const existing = await readFileOrNull(abs);
  const header = "date,day,intensity,block\n";
  const block = /[",\n]/.test(entry.block) ? `"${entry.block.replace(/"/g, '""')}"` : entry.block;
  const row = `${entry.date},${entry.day},${entry.intensity},${block}\n`;
  const body = existing ? (existing.endsWith("\n") ? existing : existing + "\n") + row : header + row;
  await fs.writeFile(abs, body, "utf8");
}

export async function getTodayWorkout(now: Date = new Date()): Promise<TodayWorkout> {
  const root = getVaultPath();
  const idx = now.getDay();
  const dayAbbr = DOW_ABBR[idx];
  const dayFull = DOW_FULL[idx];
  const date = ymd(now);

  const briefRel = await resolveCurrentBriefRel(root);
  let sectionMarkdown: string | null = null;
  let phase = "cut";
  if (briefRel) {
    const brief = await readFileOrNull(path.join(root, briefRel));
    if (brief) {
      sectionMarkdown = extractDaySection(brief, dayAbbr);
      const pm = brief.match(/^phase:\s*(\w+)/im);
      if (pm) phase = pm[1];
    }
  }

  const blockSlug = briefRel
    ? path.basename(briefRel).replace(/\.md$/i, "")
    : null;
  const variants = parseVariants(sectionMarkdown);
  const cnsTag = cnsFromHeader(sectionMarkdown);
  const week = await readWeek(now);

  return {
    dayFull,
    dayAbbr,
    date,
    phase,
    cnsTag,
    variants,
    sectionMarkdown,
    briefRel,
    blockSlug,
    week,
  };
}
