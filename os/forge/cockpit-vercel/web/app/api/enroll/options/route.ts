import type { NextRequest } from "next/server";
import { enrollOptions } from "@/lib/passkey";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function GET(req: NextRequest) {
  return enrollOptions(req);
}
