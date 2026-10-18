import { NextResponse } from "next/server";
import { readWorkbookMeta } from "@/lib/st-workbook";

export const dynamic = "force-dynamic";

/**
 * GET /api/network/workbook/meta — when the S&T workbook was built, whether Excel
 * holds it open, and how many RECONCILE.md lines are still open.
 *
 * Read-only, unguarded, two stats and one small read. No side effect.
 */
export async function GET() {
  try {
    return NextResponse.json({ ok: true, meta: await readWorkbookMeta() });
  } catch (e) {
    return NextResponse.json(
      { ok: false, error: e instanceof Error ? e.message : String(e) },
      { status: 500 },
    );
  }
}
