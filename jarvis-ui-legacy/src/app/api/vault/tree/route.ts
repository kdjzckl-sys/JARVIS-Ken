import { VAULT_PATH } from "@/lib/vault/paths";
import { resolveVaultPath } from "@/lib/vault/fs-safe";
import { promises as fs } from "node:fs";
import path from "node:path";
import { NextResponse } from "next/server";

export const dynamic = "force-dynamic";

interface Node {
  name: string;
  path: string;
  type: "dir" | "file";
  children?: Node[];
}

const BLOCKED = new Set([
  ".git", ".venv", "node_modules", ".next", "__pycache__", ".claude",
]);
const SHOW_EXTS = new Set([".md", ".yaml", ".yml", ".json", ".txt"]);

async function walk(absDir: string, relParts: string[], depth: number): Promise<Node[]> {
  if (depth > 6) return [];
  let entries: import("node:fs").Dirent[];
  try {
    entries = await fs.readdir(absDir, { withFileTypes: true });
  } catch {
    return [];
  }
  const nodes: Node[] = [];
  for (const e of entries) {
    if (BLOCKED.has(e.name)) continue;
    if (e.name.startsWith(".") && e.name !== ".gitkeep") continue;
    const relPath = [...relParts, e.name].join("/");
    if (e.isDirectory()) {
      const children = await walk(path.join(absDir, e.name), [...relParts, e.name], depth + 1);
      nodes.push({ name: e.name, path: relPath, type: "dir", children });
    } else if (e.isFile()) {
      const ext = path.extname(e.name).toLowerCase();
      if (ext && !SHOW_EXTS.has(ext)) continue;
      nodes.push({ name: e.name, path: relPath, type: "file" });
    }
  }
  nodes.sort((a, b) => {
    if (a.type !== b.type) return a.type === "dir" ? -1 : 1;
    return a.name.localeCompare(b.name);
  });
  return nodes;
}

export async function GET() {
  if (!VAULT_PATH) {
    return NextResponse.json({ ok: false, error: "VAULT_PATH not set" }, { status: 500 });
  }
  const root = resolveVaultPath([]);
  if (!root) return NextResponse.json({ ok: false }, { status: 500 });
  const tree = await walk(root, [], 0);
  return NextResponse.json({ ok: true, tree });
}
