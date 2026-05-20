import "server-only";
import path from "node:path";
import { VAULT_PATH } from "./paths";

/**
 * Resolve a vault-relative path safely. Rejects:
 *  - empty input
 *  - absolute paths
 *  - any path that escapes VAULT_PATH (path traversal)
 *  - any segment starting with "." (dot-folders like .git, .venv)
 *  - any segment ending in unsafe extensions
 *
 * Returns the absolute filesystem path on success, null on rejection.
 */
const ALLOWED_EXTS = new Set([".md", ".yaml", ".yml", ".json", ".txt", ""]);
// Big dirs we never want to expose through the operator (perf + safety).
const BLOCKED_SEGMENTS = new Set([
  ".git",
  ".venv",
  "node_modules",
  ".next",
  "__pycache__",
  ".claude",      // not exposed via operator file viewer; user can edit via Claude Code itself
]);

export function resolveVaultPath(rel: string | string[]): string | null {
  if (!VAULT_PATH) return null;
  const parts = Array.isArray(rel) ? rel : rel.split("/");
  if (!parts.length) return VAULT_PATH;

  for (const seg of parts) {
    if (!seg || seg === "." || seg === "..") return null;
    if (BLOCKED_SEGMENTS.has(seg)) return null;
    if (seg.startsWith(".") && seg !== ".gitkeep") return null;
  }

  const joined = path.join(VAULT_PATH, ...parts);
  const resolved = path.resolve(joined);
  const root = path.resolve(VAULT_PATH);
  if (!resolved.startsWith(root + path.sep) && resolved !== root) return null;

  const ext = path.extname(resolved).toLowerCase();
  if (ext && !ALLOWED_EXTS.has(ext)) return null;

  return resolved;
}
