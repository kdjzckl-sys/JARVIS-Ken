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

export interface TodayWorkout {
  dayFull: string;
  dayAbbr: string;
  date: string; // local YYYY-MM-DD
  phase: string;
  sectionMarkdown: string | null;
  briefRel: string | null;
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

export async function getTodayWorkout(now: Date = new Date()): Promise<TodayWorkout> {
  const root = getVaultPath();
  const idx = now.getDay();
  const dayAbbr = DOW_ABBR[idx];
  const dayFull = DOW_FULL[idx];
  const date = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, "0")}-${String(now.getDate()).padStart(2, "0")}`;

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
  return { dayFull, dayAbbr, date, phase, sectionMarkdown, briefRel };
}
