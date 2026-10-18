import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";

/**
 * Read-only view of OUTCRY's S&T recruiting workbook for the /network S&T rail.
 *
 * The workbook is BUILT by `py -3 os/career/st-workbook/build.py` (career-owned).
 * This module never writes it, never runs the build, and never touches the
 * RECONCILE file — it stats two files, reads one small markdown file, and hands
 * the newest workbook to the download route. The paths are fixed constants: no
 * part of any path comes from a request, so there is nothing to traverse.
 *
 * Two build outputs exist on purpose. When Excel holds the workbook open, the
 * build cannot replace it, so it writes `ST-Recruiting-Workbook.NEW.xlsx` and
 * says so. Whichever of the two is newer is the current build; the meta reports
 * which one it served so the rail can say "Excel held it open".
 */

const DIR = "os/career/st-workbook";
const MAIN = "ST-Recruiting-Workbook.xlsx";
const NEW = "ST-Recruiting-Workbook.NEW.xlsx";
const LOCK = "~$ST-Recruiting-Workbook.xlsx";
const RECONCILE = "RECONCILE.md";

/** Hard ceiling on what the download route will buffer. The live file is ~0.4 MB. */
export const WORKBOOK_MAX_BYTES = 50 * 1024 * 1024;

export interface WorkbookMeta {
  /** False when neither build output exists yet. */
  exists: boolean;
  /** File the download serves: the main workbook, or the .NEW copy when it is newer. */
  file: string | null;
  /** True when the served file is the .NEW copy — Excel held the main file at build time. */
  servedNew: boolean;
  /** ISO time of the served file's mtime — the build time. */
  builtAt: string | null;
  bytes: number | null;
  /** Excel's owner file (`~$…`) is present: the workbook is open in Excel right now. */
  openInExcel: boolean;
  reconcile: {
    exists: boolean;
    /** Rows typed Yes in the workbook that the outcome ledger lacks — one `- **` line each. */
    open: number;
    /** The date in the file's heading, as the build wrote it. */
    asOf: string | null;
  };
}

function abs(name: string): string {
  return path.join(getVaultPath(), DIR, name);
}

async function statFile(name: string): Promise<{ mtimeMs: number; size: number } | null> {
  try {
    const s = await fs.stat(abs(name));
    return s.isFile() ? { mtimeMs: s.mtimeMs, size: s.size } : null;
  } catch {
    return null;
  }
}

/** Main vs .NEW: the newer one is the current build. */
async function pickCurrent(): Promise<{ name: string; mtimeMs: number; size: number; isNew: boolean } | null> {
  const [main, next] = await Promise.all([statFile(MAIN), statFile(NEW)]);
  if (next && (!main || next.mtimeMs > main.mtimeMs)) return { name: NEW, ...next, isNew: true };
  if (main) return { name: MAIN, ...main, isNew: false };
  return null;
}

/**
 * Count open reconcile lines. The build writes one `- **Name** (key): …` bullet
 * per row to log, and a single sentence when there are none — so the count is
 * exactly the bullets, never a guess at prose.
 */
export function countReconcile(text: string): { open: number; asOf: string | null } {
  const asOf = /^#[^\n]*\((\d{4}-\d{2}-\d{2})\)/m.exec(text)?.[1] ?? null;
  const open = text.split(/\r?\n/).filter((l) => l.startsWith("- **")).length;
  return { open, asOf };
}

export async function readWorkbookMeta(): Promise<WorkbookMeta> {
  const [cur, lock] = await Promise.all([pickCurrent(), statFile(LOCK)]);
  let reconcile: WorkbookMeta["reconcile"] = { exists: false, open: 0, asOf: null };
  try {
    const text = await fs.readFile(abs(RECONCILE), "utf8");
    reconcile = { exists: true, ...countReconcile(text) };
  } catch {
    // no reconcile file yet: report it absent, never a fake zero-with-date
  }
  return {
    exists: cur !== null,
    file: cur?.name ?? null,
    servedNew: cur?.isNew ?? false,
    builtAt: cur ? new Date(cur.mtimeMs).toISOString() : null,
    bytes: cur?.size ?? null,
    openInExcel: lock !== null,
    reconcile,
  };
}

/** The current build's bytes, for the download route. Null when absent or oversized. */
export async function readWorkbookFile(): Promise<
  { ok: true; body: Buffer; name: string; mtime: Date } | { ok: false; status: number; error: string }
> {
  const cur = await pickCurrent();
  if (!cur) return { ok: false, status: 404, error: "workbook not built yet - run py -3 os/career/st-workbook/build.py" };
  if (cur.size > WORKBOOK_MAX_BYTES) return { ok: false, status: 413, error: "workbook larger than the serve cap" };
  try {
    const body = await fs.readFile(abs(cur.name));
    return { ok: true, body, name: cur.name, mtime: new Date(cur.mtimeMs) };
  } catch (e) {
    // Excel on Windows can hold a share lock that refuses reads mid-save.
    return { ok: false, status: 503, error: `workbook unreadable right now: ${e instanceof Error ? e.message : String(e)}` };
  }
}
