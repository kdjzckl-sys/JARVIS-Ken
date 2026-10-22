import { loginOptions } from "@/lib/passkey";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function GET() {
  return loginOptions();
}
