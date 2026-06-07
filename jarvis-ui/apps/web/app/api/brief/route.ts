import { NextResponse } from "next/server";
import { readVaultMarkdown } from "@/lib/vault";

export const dynamic = "force-dynamic";

/**
 * Serve a single agent brief markdown file, e.g.
 * `/api/brief?path=areas/auctus/aston/2026-06-03-x/brief.md`. Path is sandboxed
 * to the vault root in readVaultMarkdown — traversal / non-markdown rejected.
 */
export async function GET(req: Request) {
  const path = new URL(req.url).searchParams.get("path");
  if (!path) {
    return NextResponse.json({ raw: null, error: "missing path" }, { status: 400 });
  }
  const raw = await readVaultMarkdown(path);
  if (raw === null) {
    return NextResponse.json({ raw: null, error: "not found" }, { status: 404 });
  }
  return NextResponse.json({ raw, path });
}
