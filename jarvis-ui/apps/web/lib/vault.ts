import { promises as fs } from "fs";
import path from "path";

/**
 * Resolve the JARVIS vault root. Defaults to walking three levels up from
 * apps/web/ (jarvis-ui/apps/web → jarvis-ui/apps → jarvis-ui → JARVIS), which
 * matches the local-first single-user layout. Override with JARVIS_VAULT_PATH
 * for deploys or detached vaults.
 */
export function getVaultPath(): string {
  if (process.env.JARVIS_VAULT_PATH) return process.env.JARVIS_VAULT_PATH;
  return path.resolve(process.cwd(), "..", "..", "..");
}

async function readFileOrNull(absPath: string): Promise<string | null> {
  try {
    return await fs.readFile(absPath, "utf8");
  } catch {
    return null;
  }
}

export async function readCompass(): Promise<string | null> {
  return readFileOrNull(path.join(getVaultPath(), "compass.md"));
}

export async function readToday(): Promise<string | null> {
  return readFileOrNull(path.join(getVaultPath(), "today.md"));
}

/**
 * Read an arbitrary markdown file from inside the vault, sandboxed. Used to
 * serve agent briefs (e.g. `areas/auctus/aston/2026-06-03-x/brief.md`) to the
 * dashboard. Rejects traversal, absolute paths, anything outside the vault, and
 * non-markdown — briefs are the only thing this should ever surface.
 */
export async function readVaultMarkdown(relPath: string): Promise<string | null> {
  const cleaned = relPath.replace(/\\/g, "/").replace(/^\/+/, "");
  if (!cleaned || cleaned.includes("..") || !cleaned.endsWith(".md")) return null;
  const root = getVaultPath();
  const abs = path.resolve(root, cleaned);
  // Confine to the vault root after resolution — defends against any traversal
  // the textual check missed.
  const rootWithSep = root.endsWith(path.sep) ? root : root + path.sep;
  if (abs !== root && !abs.startsWith(rootWithSep)) return null;
  return readFileOrNull(abs);
}

export async function readAreaState(area: string): Promise<string | null> {
  // area is untrusted (will eventually come from the voice agent). Strip any
  // path traversal — only allow simple slugs like "auctus/mercedes".
  const safe = area.replace(/[^a-zA-Z0-9/_-]/g, "");
  if (!safe || safe.includes("..")) return null;
  return readFileOrNull(path.join(getVaultPath(), "areas", safe, "state.md"));
}

/**
 * Extract "the bet" from compass.md. Returns null when the section is missing,
 * absent, or still on its template placeholder ([ ] or empty). The compass
 * format is:
 *
 *   ## The bet
 *   <instruction paragraph — describing what the bet is>
 *
 *   <answer paragraph OR `[ ]` placeholder>
 *
 *   ## Next section
 */
export function parseBet(compass: string | null): string | null {
  if (!compass) return null;

  // Find "## The bet" heading. Tolerate trailing whitespace and case variants.
  const lines = compass.split(/\r?\n/);
  const startIdx = lines.findIndex((l) => /^##\s+the bet\s*$/i.test(l));
  if (startIdx === -1) return null;

  // Read forward until the next ## heading (any level >=2) or EOF.
  let endIdx = lines.length;
  for (let i = startIdx + 1; i < lines.length; i++) {
    if (/^##\s+/.test(lines[i])) {
      endIdx = i;
      break;
    }
  }

  // Section body excluding the heading line itself.
  const body = lines.slice(startIdx + 1, endIdx);

  // Split into blank-line-separated paragraphs.
  const paragraphs: string[] = [];
  let current: string[] = [];
  for (const line of body) {
    if (line.trim() === "") {
      if (current.length) {
        paragraphs.push(current.join(" ").trim());
        current = [];
      }
    } else {
      current.push(line.trim());
    }
  }
  if (current.length) paragraphs.push(current.join(" ").trim());

  // First paragraph = the instruction. Second+ = candidate answer.
  // If only one paragraph, there's no answer — instruction wasn't replaced.
  if (paragraphs.length < 2) return null;

  const answer = paragraphs.slice(1).join(" ").trim();

  // Treat placeholder forms as empty.
  if (!answer) return null;
  if (/^\[\s*\]$/.test(answer)) return null;
  if (/^\[\s*[xX]\s*\]$/.test(answer)) return null;

  return answer;
}
