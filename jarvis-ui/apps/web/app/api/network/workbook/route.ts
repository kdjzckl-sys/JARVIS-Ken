import { NextResponse } from "next/server";
import { readWorkbookFile } from "@/lib/st-workbook";

export const dynamic = "force-dynamic";

/**
 * GET /api/network/workbook — download OUTCRY's S&T recruiting workbook.
 *
 * Read-only and unguarded, like /api/dial/vcard: it serves contacts the /network
 * page already renders, and changes nothing. The path is a fixed constant in
 * lib/st-workbook.ts (no request input reaches it). It serves the newer of the
 * main workbook and the `.NEW.xlsx` copy the build writes when Excel holds the
 * main file open. This route never runs the build and never writes the file.
 */
export async function GET() {
  const r = await readWorkbookFile();
  if (!r.ok) return NextResponse.json({ ok: false, error: r.error }, { status: r.status });
  return new Response(new Uint8Array(r.body), {
    status: 200,
    headers: {
      "content-type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
      // The download is always named as the main workbook so it opens over the
      // same file name in Downloads; the .NEW origin is reported by /meta.
      "content-disposition": 'attachment; filename="ST-Recruiting-Workbook.xlsx"',
      "content-length": String(r.body.length),
      "last-modified": r.mtime.toUTCString(),
      "cache-control": "no-store",
      "x-content-type-options": "nosniff",
    },
  });
}
