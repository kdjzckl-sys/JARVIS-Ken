import { resolveVaultPath } from "@/lib/vault/fs-safe";
import { promises as fs } from "node:fs";
import { NextResponse } from "next/server";

export const dynamic = "force-dynamic";

const MAX_WRITE_BYTES = 256_000;  // 256 KB ceiling — vault files are small

function relFromQuery(req: Request): string[] | null {
  const url = new URL(req.url);
  const raw = url.searchParams.get("path");
  if (!raw) return null;
  return raw.split("/").filter(Boolean);
}

export async function GET(req: Request) {
  const rel = relFromQuery(req);
  if (!rel) return NextResponse.json({ ok: false, error: "missing path" }, { status: 400 });
  const abs = resolveVaultPath(rel);
  if (!abs) return NextResponse.json({ ok: false, error: "blocked path" }, { status: 400 });
  try {
    const [raw, stat] = await Promise.all([fs.readFile(abs, "utf8"), fs.stat(abs)]);
    return NextResponse.json({ ok: true, content: raw, mtime: stat.mtime.toISOString(), size: stat.size });
  } catch (err) {
    const code = (err as NodeJS.ErrnoException).code;
    if (code === "ENOENT") {
      return NextResponse.json({ ok: true, content: "", mtime: null, size: 0 });
    }
    return NextResponse.json({ ok: false, error: String(err) }, { status: 500 });
  }
}

export async function PUT(req: Request) {
  const rel = relFromQuery(req);
  if (!rel) return NextResponse.json({ ok: false, error: "missing path" }, { status: 400 });
  const abs = resolveVaultPath(rel);
  if (!abs) return NextResponse.json({ ok: false, error: "blocked path" }, { status: 400 });

  let body: { content?: string };
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON" }, { status: 400 });
  }
  const content = body.content ?? "";
  if (Buffer.byteLength(content, "utf8") > MAX_WRITE_BYTES) {
    return NextResponse.json({ ok: false, error: "file too large" }, { status: 413 });
  }

  try {
    await fs.writeFile(abs, content, "utf8");
    const stat = await fs.stat(abs);
    return NextResponse.json({ ok: true, mtime: stat.mtime.toISOString(), size: stat.size });
  } catch (err) {
    return NextResponse.json({ ok: false, error: String(err) }, { status: 500 });
  }
}
