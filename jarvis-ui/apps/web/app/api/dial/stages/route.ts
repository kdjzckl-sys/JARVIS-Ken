/**
 * GET /api/dial/stages — per-stage dialable counts, plus a change token.
 *
 * WHY THIS IS ITS OWN ROUTE AND NOT A FLAG ON /queue
 * -------------------------------------------------
 * The phone holds the WHOLE book so its search can cover every lead, which is
 * ~270 KB of JSON. Polling that every few seconds to keep stage counts live
 * would push a quarter-megabyte over the tailnet on a cellular connection,
 * repeatedly, to learn that nothing changed. This returns a few hundred bytes
 * with the same information density for that question.
 *
 * The pattern is: poll this cheaply, and re-fetch the expensive queue ONLY when
 * `revision` moves. That makes the phone track the desk in near real time
 * without either side holding a socket open — which matters because the phone
 * sleeps, walks out of range, and comes back, and a poll recovers from all
 * three by itself where a dropped stream needs reconnect logic.
 *
 * COUNTS ARE BUILT FROM THE SAME PREDICATE THE LIST RENDERS.
 * `buildQueue` is called here exactly as the queue route calls it, then grouped.
 * The alternative — counting deals.json by `stage` directly — is how you end up
 * with a chip reading 754 that opens onto 612 rows, because the count skipped
 * the DNC/disqualified/enterprise/corporate/no-phone exclusions the list
 * applies. Slower and correct beats fast and lying.
 */
import { readDealsWithActivity, callAttemptsById, etToday, todayCallTally } from "@/lib/deals";
import { PIPELINES } from "@/config/pipelines";
import { pipelineStats, stageTotals } from "@/lib/pipelineStats.mjs";
import { STAGE_VIEWS, buildQueue, callingWindow, pipelineKeyOrDefault } from "@/lib/dialer";
import { readEnrichment } from "@/lib/enrichment";
import { getVaultPath } from "@/lib/vault";
import { promises as fs } from "fs";
import path from "path";

export const dynamic = "force-dynamic";

/**
 * A token that changes whenever anything the queue is built from changes.
 *
 * Size AND mtime, because a same-size in-place rewrite is entirely normal for
 * these stores (a stage flipped from `sourced` to `contacted` is the same byte
 * count), and mtime alone has one-second granularity on some filesystems — two
 * writes inside the same second would otherwise read as no change at all.
 * A missing file contributes "0", so a store that has not been created yet is a
 * stable state rather than a token that flaps on every poll.
 */
async function revision(rels: string[]): Promise<string> {
  const parts: string[] = [];
  for (const rel of rels) {
    try {
      const st = await fs.stat(path.join(getVaultPath(), rel));
      parts.push(`${Math.round(st.mtimeMs)}:${st.size}`);
    } catch {
      parts.push("0");
    }
  }
  return parts.join("|");
}

export async function GET(req: Request) {
  const url = new URL(req.url);
  const key = pipelineKeyOrDefault(url.searchParams.get("pipeline"));
  const includeCorporate = url.searchParams.get("includeCorporate") === "1";

  try {
    const file = await readDealsWithActivity(key);
    const attempts = await callAttemptsById(key, file.deals);
    const enriched = await readEnrichment();
    const phones = new Map(
      [...enriched].flatMap(([id, e]) =>
        e.phone ? [[id, { value: e.phone.value, confidence: e.phone.confidence }] as const] : [],
      ),
    );

    // One build across every stage, then grouped — rather than one build per
    // stage, which would re-read and re-rank the whole store seven times.
    //
    // THE INVARIANT: a chip's count must equal the rows tapping it opens. That
    // holds only because `stage` is a VIEW filter inside buildQueue, applied
    // after the switchboard collapse — so `?stage=sourced` is literally this
    // same roster filtered, not an independently rebuilt list. When the filter
    // ran during the build instead, the collapse saw a different population per
    // view and the chip read 452 against 457 rendered rows. Do not "optimize"
    // this into a per-stage build.
    const roster = buildQueue(
      file.deals,
      etToday(),
      attempts,
      { includeCorporate, stageScope: "all" },
      phones,
    );

    const counts = new Map<string, number>();
    for (const t of roster) counts.set(t.stage, (counts.get(t.stage) ?? 0) + 1);

    // Today's tally, from the log rather than from either page's own counter,
    // so the desk and the handset quote the same number for the same day.
    const today = await todayCallTally(key);

    // The BOARD's headline metrics, computed by the same function /pipeline
    // uses (lib/pipelineStats.mjs). Served here so the handset can answer
    // "where does the pipeline stand" without a second definition of "open"
    // and without pulling the full 1,000-deal payload over the tailnet.
    //
    // These count the WHOLE BOOK; `dialable` below counts what can be called
    // right now. Both are true, they answer different questions, and every
    // consumer has to label them apart — board.md reports 754 sourced against
    // a dial view that opens 451 precisely because it does not.
    const stats = pipelineStats(file, PIPELINES[key], etToday());

    /**
     * TWO numbers per stage, never one.
     *
     *   total = the board's column count — the pipeline
     *   count = how many of those can actually be dialed right now
     *
     * They differ by 334 today and 302 of that is leads with no phone number
     * at all (bosch's queue). Serving only one of them is what made the two
     * screens look like they disagreed: the board said Sourced 775, the phone
     * chip said 452, and both were right about different questions.
     *
     * `count` stays the number the chip OPENS — the chip-equals-rows invariant
     * is what makes tapping trustworthy, so `total` is shown beside it, never
     * in place of it.
     */
    const totals = stageTotals(file.deals, PIPELINES[key], { includeCorporate });
    const stages = STAGE_VIEWS.map((s) => ({
      key: s.key,
      label: s.label,
      cold: s.cold,
      count: counts.get(s.key) ?? 0,
      total: totals[s.key] ?? 0,
    }));

    return Response.json({
      ok: true,
      pipeline: key,
      window: callingWindow(),
      stages,
      // The cold work order (sourced + contacted) — the "687" every other
      // surface quotes. Kept distinct from `total` so the phone can show both
      // without either being mistaken for the other.
      dialable: stages.filter((s) => s.cold).reduce((n, s) => n + s.count, 0),
      /** The board's own count for the same two cold columns — the work order's
       *  pipeline-side number, shown next to `dialable` rather than instead. */
      coldTotal: stages.filter((s) => s.cold).reduce((n, s) => n + s.total, 0),
      total: roster.length,
      today,
      stats,
      revision: await revision([
        "areas/auctus/lambo/deals.json",
        "areas/auctus/lambo/log.csv",
        "areas/auctus/enrich/channels.json",
      ]),
    });
  } catch (err) {
    return Response.json(
      { ok: false, error: err instanceof Error ? err.message : String(err) },
      { status: 500 },
    );
  }
}
