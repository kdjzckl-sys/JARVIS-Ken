import { NextResponse } from "next/server";
import { setCrmOverride } from "@/lib/network";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * Assign a contact to one of the four CRMs (Entrepreneurship / S&T / Auctus /
 * Alt. Ego), hold it unclassified, or clear Kenneth's override.
 *
 * Body: `{ slug, crm: "st" | "auctus" | "altego" | "entrepreneurship" | "unclassified",
 *          secondary?: CrmId[], note?: string }`  or  `{ slug, clear: true }`.
 *
 * Writes exactly one file, `areas/network/crm-overrides.json`. It never touches
 * `contacts/*.md` (extro is their single writer), never touches decisions.json or
 * the draft queue, and sends nothing.
 */
export async function POST(req: Request) {
  // CSRF: mutates a UI-owned store. Guard first, before any parsing.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: Record<string, unknown>;
  try {
    const parsed: unknown = await req.json();
    if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) throw new Error("not an object");
    body = parsed as Record<string, unknown>;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const result = await setCrmOverride({
    slug: String(body.slug ?? ""),
    crm: body.crm,
    secondary: body.secondary,
    clear: body.clear,
    note: body.note,
  });
  if (!result.ok) {
    return NextResponse.json({ ok: false, error: result.error }, { status: result.status });
  }
  return NextResponse.json({ ok: true, snapshot: result.snapshot });
}
