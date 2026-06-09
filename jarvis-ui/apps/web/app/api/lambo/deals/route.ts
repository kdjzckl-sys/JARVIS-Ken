import { NextResponse } from "next/server";
import { readDeals, readAllDeals } from "@/lib/deals";
import { isPipelineKey } from "@/config/pipelines";

export const dynamic = "force-dynamic";

/**
 * Lambo's live deal store for the interactive pipeline board. `?pipeline=auctus`
 * scopes to one funnel; omitted returns both. Polled by PipelineClient.
 */
export async function GET(req: Request) {
  const pipeline = new URL(req.url).searchParams.get("pipeline");
  if (pipeline) {
    if (!isPipelineKey(pipeline)) {
      return NextResponse.json({ ok: false, error: `unknown pipeline "${pipeline}"` }, { status: 400 });
    }
    return NextResponse.json({ ok: true, pipelines: { [pipeline]: await readDeals(pipeline) } });
  }
  return NextResponse.json({ ok: true, pipelines: await readAllDeals() });
}
