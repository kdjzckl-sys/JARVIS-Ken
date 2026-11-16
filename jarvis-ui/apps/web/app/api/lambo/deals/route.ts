import { createHash } from "node:crypto";
import { NextResponse } from "next/server";
import {
  callAttemptsById,
  readDealsWithActivity,
  readAllDeals,
  reconcileStagesFromLog,
  reconcilePhoneVerifiedFromLog,
  reconcileNotesFromLog,
} from "@/lib/deals";
import { ingestBmwLeads } from "@/lib/bmwIngest";
import { isPipelineKey, type Deal } from "@/config/pipelines";
import { readEnrichment } from "@/lib/enrichment";
import { readOpenToday } from "@/lib/openTodayServer";
import { stateOf, zoneOfState } from "@/lib/market.mjs";

export const dynamic = "force-dynamic";

/**
 * Lambo's live deal store for the interactive pipeline board. `?pipeline=auctus`
 * scopes to one funnel; omitted returns both. Polled by PipelineClient.
 *
 * Deterministic intake steps run before the read (all idempotent + mtime-cached,
 * so they no-op once in sync): (1) ingest new BMW leads into Auctus `sourced`;
 * then restore each deal's (2) stage, (3) phone_verified flag, and (4) notes from
 * the append-only log.csv — so the funnel, dyno's verifications, and every note
 * survive a re-source / rebuild instead of resetting.
 *
 * The reconciles run SEQUENTIALLY, not in parallel: each does a read-modify-write
 * of deals.json, so running them concurrently would let two writers clobber each
 * other (last-write-wins would drop a restore) — precisely in the post-rebuild
 * moment when all three need to apply at once. Serial keeps every restore.
 *
 * `enrichedPhones` rides ALONGSIDE the deals, never merged into them — bosch's
 * sidecar must not become a write to deals.json (see lib/enrichment.ts). The
 * board needs it because it decides card order partly on "does this lead have a
 * number," and without the join a lead whose only phone bosch harvested looked
 * phone-less and sank to the bottom of its tier — while the dial queue, which
 * DOES read the sidecar, ranked the same lead correctly. That single missing
 * join was the last thing making the board and the handset disagree.
 */
export async function GET(req: Request) {
  await ingestBmwLeads().catch(() => {}); // never let intake break the read
  for (const p of ["auctus", "internships"] as const) {
    await reconcileStagesFromLog(p).catch(() => {});
    await reconcilePhoneVerifiedFromLog(p).catch(() => {});
    await reconcileNotesFromLog(p).catch(() => {});
  }
  const pipeline = new URL(req.url).searchParams.get("pipeline");
  if (pipeline) {
    if (!isPipelineKey(pipeline)) {
      return NextResponse.json({ ok: false, error: `unknown pipeline "${pipeline}"` }, { status: 400 });
    }
    const file = await readDealsWithActivity(pipeline);
    return jsonWithEtag(req, {
      ok: true,
      pipelines: { [pipeline]: file },
      enrichedPhones: await enrichedPhoneMap(),
      callAttempts: await attemptsMap(pipeline, file.deals),
      openToday: pipeline === "auctus" ? await openTodayMap(file.deals) : {},
    });
  }
  const all = await readAllDeals();
  return jsonWithEtag(req, {
    ok: true,
    pipelines: all,
    enrichedPhones: await enrichedPhoneMap(),
    callAttempts: await attemptsMap("auctus", all.auctus?.deals ?? []),
    openToday: await openTodayMap(all.auctus?.deals ?? []),
  });
}

/**
 * lead id -> {s: live open-today status, b: badge text}, Auctus leads only.
 * Same reader as the dial queue (lib/openTodayServer.ts), so the board and the
 * handset put the same leads at the top. Inside the ETag'd body on purpose:
 * when a shop's hours tick it from "opens later" to "open now", the hash moves
 * and the board's next 6 s poll re-sorts.
 */
async function openTodayMap(
  deals: Deal[],
): Promise<Record<string, { s: string; b: string | null }>> {
  // Each shop's posted hours on its own clock (CA on Pacific), same as the dial queue.
  const byId = new Map(deals.map((d) => [d.id, d]));
  try {
    return Object.fromEntries(
      await readOpenToday(new Date(), (id) => {
        const d = byId.get(id);
        return d ? zoneOfState(stateOf(d)) : undefined;
      }),
    );
  } catch {
    return {}; // no ranking today; the board keeps its old order
  }
}

/**
 * JSON with a content-hash ETag. The board polls this every 6 s and the answer
 * is ~2 MB, almost always unchanged. A caller that sends back the ETag it was
 * given gets an empty 304 when nothing moved, and skips the download and the
 * parse. Hashing the body costs ~3 ms. Callers that send no If-None-Match
 * (curl, agents, the dial lane) get the same 200 they always did.
 */
function jsonWithEtag(req: Request, payload: unknown): Response {
  const body = JSON.stringify(payload);
  const etag = `"${createHash("sha1").update(body).digest("base64url")}"`;
  const headers = { ETag: etag, "Cache-Control": "no-store" };
  if (req.headers.get("if-none-match") === etag) {
    return new Response(null, { status: 304, headers });
  }
  return new Response(body, { status: 200, headers: { ...headers, "Content-Type": "application/json" } });
}

/**
 * lead id -> the number bosch harvested, for leads deals.json has none for.
 * Same acceptance rule as the dial queue (lib/enrichment.ts decides what is
 * good enough to route); this route only reshapes it for the wire.
 */
async function enrichedPhoneMap(): Promise<Record<string, { phone: string; confidence: string }>> {
  try {
    const enriched = await readEnrichment();
    const out: Record<string, { phone: string; confidence: string }> = {};
    for (const [id, e] of enriched) {
      if (e.phone) out[id] = { phone: e.phone.value, confidence: e.phone.confidence };
    }
    return out;
  } catch {
    return {}; // the board still works without it; it just ranks as it used to
  }
}

/**
 * lead id -> how many `call` rows the append-only log holds for it.
 *
 * The board never read this, and the dial queue always did — which left one
 * genuine difference between the two orders: a lead already dialed sinks within
 * its tier on the handset and did not here. It is also just true on the board:
 * a lead called yesterday with no answer should not sit at the top of the
 * column again today.
 */
async function attemptsMap(
  pipeline: "auctus" | "internships",
  deals: { id: string }[],
): Promise<Record<string, number>> {
  try {
    const m = await callAttemptsById(pipeline, deals as never);
    return Object.fromEntries(m);
  } catch {
    return {}; // falls back to the old all-zero behaviour, never breaks the read
  }
}
