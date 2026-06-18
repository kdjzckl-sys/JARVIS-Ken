import { NextResponse } from "next/server";
import { getOutbound, getOutboundWindow } from "@/lib/outbound";
import { getDeliverability } from "@/lib/deliverability";

export const dynamic = "force-dynamic";

/**
 * The Outbound panel's data: dyno's routing snapshot (`report`), the live
 * first-two-stage window straight from the kanban (`window`), and cruise's
 * deliverability sub-readout (`deliverability`). `?business=auctus` scopes it.
 * Any of the three is null when its source file is absent — the panel then shows
 * the matching honest empty/pending state. Polled by the dashboard client.
 */
export async function GET(req: Request) {
  const business = new URL(req.url).searchParams.get("business") || "";
  const [report, deliverability, window] = await Promise.all([
    getOutbound(business),
    getDeliverability(business),
    getOutboundWindow(business),
  ]);
  return NextResponse.json({ ok: true, report, deliverability, window });
}
