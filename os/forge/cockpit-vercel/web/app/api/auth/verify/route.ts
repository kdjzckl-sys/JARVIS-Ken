import type { NextRequest } from "next/server";
import { loginVerify } from "@/lib/passkey";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function GET(req: NextRequest) {
  return loginVerify(req);
}
