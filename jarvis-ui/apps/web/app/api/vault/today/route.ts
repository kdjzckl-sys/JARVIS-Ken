import { NextResponse } from "next/server";
import { readToday } from "@/lib/vault";

export const dynamic = "force-dynamic";

export async function GET() {
  const raw = await readToday();
  return NextResponse.json({ raw });
}
