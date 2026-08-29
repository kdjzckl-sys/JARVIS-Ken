/**
 * /api/dial/session — the desk <-> phone handoff pointer.
 *
 * GET  read the current lead (unguarded: it reveals one lead the caller is
 *      already working, changes nothing, and the phone polls it every second).
 * POST publish the current lead. Guarded — it steers what the other screen
 *      dials, and a page that could drive it could point Kenneth at a number of
 *      its choosing mid-session.
 */
import { NextResponse } from "next/server";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import { readHandoff, writeHandoff, isFresh, HANDOFF_STALE_MS } from "@/lib/dialSession";
import { normalizePhone } from "@/lib/dialer";

export const dynamic = "force-dynamic";

export async function GET() {
  const handoff = await readHandoff();
  return Response.json({
    ok: true,
    handoff,
    fresh: isFresh(handoff),
    staleAfterMs: HANDOFF_STALE_MS,
  });
}

interface Body {
  id?: string;
  phone?: string;
  title?: string;
  cursor?: number;
  source?: string;
}

export async function POST(req: Request) {
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: Body;
  try {
    body = (await req.json()) as Body;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const cursor = Number(body.cursor);
  if (!Number.isFinite(cursor) || cursor < 0) {
    return NextResponse.json({ ok: false, error: "cursor is required" }, { status: 400 });
  }

  // An empty id is legal and meaningful: it is how a surface says "queue
  // exhausted", which the other screen must be able to show.
  const id = typeof body.id === "string" ? body.id.trim() : "";
  // Normalize here rather than trusting the caller — this value goes straight
  // into a tel: href on the phone, and the one thing that must never happen is
  // dialing digits that are not the lead's number.
  const phone = id ? normalizePhone(String(body.phone || "")) : "";
  if (id && !phone) {
    return NextResponse.json(
      { ok: false, error: "a lead handoff needs a valid 10-digit phone" },
      { status: 400 },
    );
  }

  await writeHandoff({
    id,
    phone,
    title: String(body.title || "").slice(0, 200),
    cursor: Math.floor(cursor),
    source: body.source === "phone" ? "phone" : "desk",
    ts: new Date().toISOString(),
  });

  return NextResponse.json({ ok: true });
}
