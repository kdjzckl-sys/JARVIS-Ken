import { NextResponse } from "next/server";
import { parseBet, readCompass } from "@/lib/vault";

export const dynamic = "force-dynamic";

export async function GET() {
  const raw = await readCompass();
  return NextResponse.json({
    raw,
    bet: parseBet(raw),
  });
}
