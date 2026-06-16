import { NextResponse } from "next/server";
import { searchVault } from "@/lib/vault";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const { searchParams } = new URL(req.url);
  const q = searchParams.get("q") ?? "";
  const limit = Math.min(Number(searchParams.get("limit") ?? "5"), 20);

  if (!q || q.trim().length < 2) {
    return NextResponse.json({ results: [] });
  }

  const results = await searchVault(q, limit);
  return NextResponse.json({ results });
}
