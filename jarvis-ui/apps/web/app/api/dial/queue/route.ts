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
 *   scope=all           BROWSE every stage, not just the cold work order
 *   stage=<key>         one stage only (implies scope=all)
 *   diagnostic=<tier>   Cycle Diagnostic volume tier: actionable|PASS|LIKELY|
 *                       UNKNOWN|FAIL. `actionable` is PASS+LIKELY. Implies
 *                       ordering by tier.
 *
 * UNKNOWN is a first-class view on purpose. It is 433 of 488 real-estate firms
 * and it is a CALL QUEUE, not a reject pile: one discovery question settles each
 * record, and recording that answer is the only thing that drains the tier.
 *
 * `scope`/`stage` exist so the phone can answer "show me everyone at Meeting"
 * and return a call. They do NOT widen the cold list: the default is unchanged,
 * and every other exclusion (DNC, disqualified, enterprise, corporate, no
 * phone) applies identically in both scopes — so a stage count is always
 * exactly the rows that stage renders.
 */
import { readDealsWithActivity, callAttemptsById, etToday } from "@/lib/deals";
import { STAGE_VIEWS, buildQueue, callingWindow, pipelineKeyOrDefault } from "@/lib/dialer";
import { readEnrichment } from "@/lib/enrichment";
import { readDiagnosticFit } from "@/lib/diagnostic";
import { readOpenToday } from "@/lib/openTodayServer";
import { readLiveCallbacks } from "@/lib/noteActionsServer";
import { readDmModel, scoreRows } from "@/lib/dmReachServer";
import { DM_TIER_LABEL, dmTier, orderDmFirst } from "@/lib/dmReach.mjs";
import { stateOf, zoneOfState } from "@/lib/market.mjs";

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
  // An unknown stage key would silently fall through to "no filter" and hand
  // back the whole book under a label the caller thinks is narrow. Validate it
  // against the pipeline's own stage list and 400 instead.
  const stageParam = url.searchParams.get("stage") || "";
  if (stageParam && !STAGE_VIEWS.some((s) => s.key === stageParam)) {
    return Response.json(
      { ok: false, error: `unknown stage "${stageParam}"`, stages: STAGE_VIEWS.map((s) => s.key) },
      { status: 400 },
    );
  }
  const DIAG_TIERS = ["actionable", "PASS", "LIKELY", "UNKNOWN", "FAIL"] as const;
  const diagParam = url.searchParams.get("diagnostic") || "";
  // An unknown tier would fall through to "no filter" and hand back the whole
  // book under a label the caller believes is narrow. Same failure the stage
  // param above is validated against; same 400.
  if (diagParam && !DIAG_TIERS.includes(diagParam as (typeof DIAG_TIERS)[number])) {
    return Response.json(
      { ok: false, error: `unknown diagnostic tier "${diagParam}"`, tiers: DIAG_TIERS },
      { status: 400 },
    );
  }
  const diagnosticTier = (diagParam || undefined) as
    | (typeof DIAG_TIERS)[number]
    | undefined;

  const stageScope: "cold" | "all" =
    stageParam || url.searchParams.get("scope") === "all" ? "all" : "cold";
  // order=dm (Kenneth 2026-11-16): "the leads ... that are open right now and have the highest rate
  // of getting to a DM instead of an assistant or a gatekeeper". A VIEW, like diagnostic ordering:
  // the standing work order (and the board, which shares its comparator) is untouched.
  const dmOrder = url.searchParams.get("order") === "dm";

  try {
    const file = await readDealsWithActivity(key);
    const attempts = await callAttemptsById(key, file.deals);
    // Join the bosch sidecar so a harvested number actually reaches the console.
    // Enrichment never writes deals.json, so this read is the ONLY path from a
    // recovered phone to a dialable lead.
    const enriched = await readEnrichment();
    // The Cycle Diagnostic gate never writes deals.json either, so this read is
    // the ONLY path from a computed volume tier to the console.
    const diagnostic = await readDiagnosticFit();
    // Open today (Kenneth 11-14): leads whose business is open now sort to the
    // top. Today's file only, statuses re-derived against the ET clock.
    // Each lead's posted hours on its own clock (lib/market.mjs): CA shops on Pacific time.
    const dealById = new Map(file.deals.map((d) => [d.id, d]));
    const openToday = await readOpenToday(new Date(), (id) => {
      const d = dealById.get(id);
      return d ? zoneOfState(stateOf(d)) : undefined;
    });
    const phones = new Map(
      [...enriched].flatMap(([id, e]) =>
        e.phone ? [[id, { value: e.phone.value, confidence: e.phone.confidence }] as const] : [],
      ),
    );
    const built = buildQueue(file.deals, todayISO(), attempts, {
      freshOnly: filter === "fresh",
      callbacksOnly: filter === "callbacks",
      includeCorporate,
      stageScope,
      stage: stageParam || undefined,
      diagnosticTier,
      diagnosticOrder: Boolean(diagnosticTier),
      // DM-first re-sorts the WHOLE scoped list, then cuts: limiting first would rank only the top
      // of the work order.
      limit: dmOrder ? undefined : limit,
    }, phones, diagnostic, openToday);

    // Callbacks his notes asked for (today's, with live status) and the DM-reach score, on every row,
    // so both dial screens can show "DM 64% when answered" and "call at 4pm" whatever the order.
    const callbacks = await readLiveCallbacks();
    for (const t of built) {
      const cb = callbacks.get(t.id);
      if (cb) t.callback = cb;
    }
    const model = await readDmModel(file.deals);
    const scored = scoreRows(built, model);
    const queue = dmOrder ? orderDmFirst(scored).slice(0, limit) : scored;

    // The unfiltered total matters on screen: if the queue is 12 long, the answer
    // to "more calls per hour" is a bigger list, not a faster console.
    // Unfiltered totals for the CURRENT scope. Two numbers, both real and easy
    // to conflate: `totalEligible` is the cold work order (687), `totalInScope`
    // is however many the active stage view can reach. Reported separately so
    // neither ever stands in for the other on screen.
    const all = buildQueue(file.deals, todayISO(), attempts, { includeCorporate },
                           phones, diagnostic, openToday);
    const totalEligible = all.length;
    const fromEnrichment = all.filter((t) => t.phoneSource === "enrichment").length;
    const totalInScope =
      stageScope === "cold" && !stageParam
        ? totalEligible
        : buildQueue(
            file.deals,
            todayISO(),
            attempts,
            { includeCorporate, stageScope, stage: stageParam || undefined,
              diagnosticTier },
            phones,
            diagnostic,
            openToday,
          ).length;

    return Response.json({
      ok: true,
      pipeline: key,
      window: callingWindow(),
      queue,
      returned: queue.length,
      totalEligible,
      totalInScope,
      scope: stageScope,
      stage: stageParam || null,
      fromEnrichment,
      diagnostic: diagnosticTier || null,
      order: dmOrder ? "dm" : "work",
      // How the DM-first tiers fill right now, over what was returned.
      dmTiers: dmOrder
        ? queue.reduce<Record<string, number>>((acc, t) => {
            const k = DM_TIER_LABEL[dmTier(t)];
            acc[k] = (acc[k] || 0) + 1;
            return acc;
          }, {})
        : null,
      callbacksDue: [...callbacks.values()].filter((c) => c.status === "due-now" || c.status === "today" || c.status === "overdue").length,
      tapeRows: model.rows,
      // Open-today counts over the cold work order. All zero = no ranking today
      // (no file yet, or yesterday's), and the queue is in its old order.
      openTodayCounts: all.reduce<Record<string, number>>((acc, t) => {
        const s = t.openToday?.s || "unknown";
        acc[s] = (acc[s] || 0) + 1;
        return acc;
      }, {}),
      // Tier counts over the COLD work order, so the console can show what the
      // book actually holds without a second round trip. Computed off `all`,
      // which is the same build the totals above come from.
      diagnosticCounts: all.reduce<Record<string, number>>((acc, t) => {
        const tier = t.diagnostic?.tier || "unscored";
        acc[tier] = (acc[tier] || 0) + 1;
        return acc;
      }, {}),
    });
  } catch (err) {
    return Response.json(
      { ok: false, error: `Could not build the call queue: ${(err as Error).message}` },
      { status: 500 },
    );
  }
}
