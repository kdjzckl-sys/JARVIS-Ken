/**
 * GET /api/dial/queue — the ranked call order for the speed-dial console.
 *
 * Read-only and deterministic: no model, no key, no cost. Same deals in, same
 * order out. Unguarded like the board's other read routes; it changes nothing.
 *
 * Query params:
 *   limit=40            how many to hand the console (it prefetches ahead)
 *   filter=fresh        never-dialed only
 *   filter=callbacks    previously dialed only
 *   includeCorporate=1  override the company-owned-office exclusion
 */
import { readDealsWithActivity, callAttemptsById, etToday } from "@/lib/deals";
import { buildQueue, callingWindow, pipelineKeyOrDefault } from "@/lib/dialer";
import { readEnrichment } from "@/lib/enrichment";

export const dynamic = "force-dynamic";

// ET, not UTC — this date drives the overdue/staleness half of the work-rank.
// On UTC it flipped to tomorrow at 20:00 ET, i.e. during the calling window,
// so a follow-up due today read as overdue mid-session. Same clock as the
// calling window and as the log's `t=HH:MM` stamp. See `etToday` in lib/deals.
const todayISO = etToday;

export async function GET(req: Request) {
  const url = new URL(req.url);
  const key = pipelineKeyOrDefault(url.searchParams.get("pipeline"));
  // Cap raised from 200 so /dial/phone can hold the WHOLE book: it is a
  // searchable list, and a search that silently only covers the first 200 of
  // 687 leads is worse than no search — it returns "no match" for a firm that
  // is right there. buildQueue is deterministic arithmetic (no model, no key),
  // so a full-length build costs nothing but a few ms.
  const limit = Math.min(2000, Math.max(1, Number(url.searchParams.get("limit")) || 40));
  const filter = url.searchParams.get("filter") || "";
  const includeCorporate = url.searchParams.get("includeCorporate") === "1";

  try {
    const file = await readDealsWithActivity(key);
    const attempts = await callAttemptsById(key, file.deals);
    // Join the bosch sidecar so a harvested number actually reaches the console.
    // Enrichment never writes deals.json, so this read is the ONLY path from a
    // recovered phone to a dialable lead.
    const enriched = await readEnrichment();
    const phones = new Map(
      [...enriched].flatMap(([id, e]) =>
        e.phone ? [[id, { value: e.phone.value, confidence: e.phone.confidence }] as const] : [],
      ),
    );
    const queue = buildQueue(file.deals, todayISO(), attempts, {
      freshOnly: filter === "fresh",
      callbacksOnly: filter === "callbacks",
      includeCorporate,
      limit,
    }, phones);

    // The unfiltered total matters on screen: if the queue is 12 long, the answer
    // to "more calls per hour" is a bigger list, not a faster console.
    const all = buildQueue(file.deals, todayISO(), attempts, { includeCorporate }, phones);
    const totalEligible = all.length;
    const fromEnrichment = all.filter((t) => t.phoneSource === "enrichment").length;

    return Response.json({
      ok: true,
      pipeline: key,
      window: callingWindow(),
      queue,
      returned: queue.length,
      totalEligible,
      fromEnrichment,
    });
  } catch (err) {
    return Response.json(
      { ok: false, error: `Could not build the call queue: ${(err as Error).message}` },
      { status: 500 },
    );
  }
}
