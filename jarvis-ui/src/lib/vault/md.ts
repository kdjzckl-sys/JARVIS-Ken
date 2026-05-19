import "server-only";
import fs from "node:fs/promises";
import { existsSync, statSync } from "node:fs";

/**
 * Read file with a friendly "doesn't exist" return shape.
 * Vault files may not exist yet — that's a normal state, not an error.
 *
 * We gate on sync existsSync first so no rejection is ever emitted for
 * missing files. Next.js 15 / React 19 dev mode otherwise captures every
 * server-side rejection — even ones swallowed by `.catch` — via async-hooks
 * and surfaces them on the dev error overlay, drowning the UI in red boxes
 * for normal missing daily notes.
 */
export async function readMd(
  filepath: string,
): Promise<{ raw: string; exists: boolean; mtime: Date | null }> {
  if (!existsSync(filepath)) return { raw: "", exists: false, mtime: null };
  const stat = statSync(filepath);
  const raw = await fs.readFile(filepath, "utf8");
  return { raw, exists: true, mtime: stat.mtime };
}

/**
 * Split a markdown body into sections keyed by their H2 heading text.
 * Heading text is normalized (lowercased, trimmed, quotes stripped).
 * Body is everything from the heading up to (but not including) the next H2
 * or EOF. The body BEFORE the first H2 is keyed as "_pre".
 *
 * Plain-text matching is intentional — we don't need a full AST walker here,
 * and remark's overhead doesn't pay off for these short files.
 */
export function splitH2Sections(md: string): Record<string, string> {
  const lines = md.split(/\r?\n/);
  const sections: Record<string, string> = {};
  let currentKey = "_pre";
  let buffer: string[] = [];

  const flush = () => {
    sections[currentKey] = (sections[currentKey] ?? "") + buffer.join("\n").trim() + "\n";
    buffer = [];
  };

  for (const line of lines) {
    const m = line.match(/^##\s+(.+?)\s*$/);
    if (m) {
      flush();
      currentKey = normalizeHeading(m[1]);
    } else {
      buffer.push(line);
    }
  }
  flush();
  // strip empty
  for (const k of Object.keys(sections)) {
    sections[k] = sections[k].trim();
    if (!sections[k]) delete sections[k];
  }
  return sections;
}

export function normalizeHeading(s: string): string {
  return s
    .toLowerCase()
    .replace(/[""'']/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

/**
 * Strip leading "- " bullets and return a clean list of items.
 * Ignores blank lines. Preserves multi-line continuations on a single bullet.
 */
export function bulletList(md: string): string[] {
  if (!md) return [];
  const lines = md.split(/\r?\n/);
  const items: string[] = [];
  let cur: string[] = [];
  const push = () => {
    const j = cur.join(" ").trim();
    if (j) items.push(j);
    cur = [];
  };
  for (const line of lines) {
    const m = line.match(/^[-*]\s+(.*)$/);
    if (m) {
      push();
      cur.push(m[1]);
    } else if (/^\s+\S/.test(line)) {
      cur.push(line.trim());
    } else if (line.trim() === "") {
      push();
    } else {
      cur.push(line.trim());
    }
  }
  push();
  return items;
}

/**
 * Strip H1 from the top of a markdown body if present, returning the rest.
 * Used for parked.md and similar where the H1 is just a label.
 */
export function stripH1(md: string): string {
  return md.replace(/^#\s+[^\n]*\n+/, "");
}
