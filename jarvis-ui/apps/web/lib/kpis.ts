import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { readDealsWithActivity } from "./deals";
import { ingestBmwLeads } from "./bmwIngest";
import { PIPELINES, type PipelineKey, type DealsFile } from "@/config/pipelines";
import { cached } from "./cache";
import { etToday, etDaysAgo } from "./day.mjs";

/**
 * Reader for Lambo's KPI boards. Lambo owns the computation — it regenerates
 * `areas/<area>/lambo/board.md` on every run from the append-only `log.csv`.
 * The dashboard only *surfaces* that board; it never recomputes funnels itself,
 * so the UI can't diverge from Lambo's numbers.
 *
 * Two funnels exist today:
 *   - Auctus pipeline      → areas/auctus/lambo/board.md
 *   - Internship D2D field → areas/internships/lambo/board.md
 *
 * Boards on their template ("no data yet", all-zero funnel) surface honestly as
 * `hasData: false` — never fabricated.
 */

export interface FunnelStage {
  stage: string;
  count: number;
  conversion: string; // "—" until Lambo has data
}

export interface Kpi {
  label: string;
  value: string; // "—" / "12%" / "$4,500" — whatever Lambo rendered
}

export interface KpiBoard {
  key: string; // "auctus" | "internships"
  title: string;
  hasData: boolean;
  funnel: FunnelStage[];
  kpis: Kpi[];
  needsAction: string[];
}

const BOARDS: { key: string; rel: string; fallbackTitle: string }[] = [
  { key: "auctus", rel: "areas/auctus/lambo/board.md", fallbackTitle: "Auctus Pipeline" },
  {
    key: "internships",
    rel: "areas/internships/lambo/board.md",
    fallbackTitle: "Field Sales (D2D)",
  },
];

/**
 * `## ⚠ Needs Action` and `## Needs action` are the same section.
 *
 * `bin/lambo-board.py` prefixes that heading with a warning sign; Lambo the
 * agent does not. Matching the raw line meant the Auctus board's Needs-Action
 * list was invisible to the dashboard purely because of one emoji. Strip any
 * leading non-alphanumeric decoration before testing.
 */
function headingText(line: string): string {
  return line.trim().replace(/^##\s+/, "").replace(/^[^\p{L}\p{N}]+/u, "");
}

/** Pull the body lines of a `## Section` until the next `##` heading or EOF. */
function sectionLines(lines: string[], heading: RegExp): string[] {
  const start = lines.findIndex((l) => /^##\s/.test(l.trim()) && heading.test(headingText(l)));
  if (start === -1) return [];
  const out: string[] = [];
  for (let i = start + 1; i < lines.length; i++) {
    if (/^##\s/.test(lines[i])) break;
    out.push(lines[i]);
  }
  return out;
}

/** Split a markdown table row `| a | b | c |` into trimmed cells. */
function cells(row: string): string[] {
  return row
    .replace(/^\s*\|/, "")
    .replace(/\|\s*$/, "")
    .split("|")
    .map((c) => c.trim());
}

function parseBoard(key: string, fallbackTitle: string, text: string): KpiBoard {
  const lines = text.split(/\r?\n/);

  const h1 = lines.find((l) => /^#\s+/.test(l));
  const title = h1
    ? h1
        .replace(/^#\s+/, "")
        .split("·")[0] // strip the " · no data yet" suffix Lambo appends
        .replace(/^Lambo\s*[—-]\s*/i, "")
        .trim() || fallbackTitle
    : fallbackTitle;

  // Funnel table.
  // TWO generators write these boards, in two different shapes, and the parser
  // only ever knew one of them:
  //
  //   internships -> Lambo (the agent) emits a markdown TABLE
  //   auctus      -> bin/lambo-board.py emits BULLETS (`* **sourced**: 754`)
  //
  // When Auctus moved to the deterministic Python projection, this loop kept
  // requiring a leading `|`, so it matched nothing and `hasData` went false —
  // the dashboard card read "no data yet" while board.md carried a 927-lead
  // funnel. Silent, and indistinguishable on screen from an empty pipeline.
  // Both shapes are read now; neither generator has to change.
  const funnel: FunnelStage[] = [];
  for (const raw of sectionLines(lines, /^Funnel/i)) {
    const line = raw.trim();

    if (line.startsWith("|")) {
      if (/^\|\s*-{2,}/.test(line) || /^\|\s*Stage/i.test(line)) continue; // sep / header
      const c = cells(line);
      if (c.length < 2) continue;
      const count = Number(c[1].replace(/[^0-9.-]/g, ""));
      funnel.push({
        stage: c[0],
        count: Number.isFinite(count) ? count : 0,
        conversion: c[2] ?? "—",
      });
      continue;
    }

    // `* **sourced**: 754` / `- sourced: 754`. Anchored on the colon so the
    // section's prose line ("Active (workable): **172** · Sourced backlog...")
    // cannot be mistaken for a stage — it is not a list item.
    const bullet = /^[-*]\s+\*{0,2}([^*:]+?)\*{0,2}\s*:\s*\*{0,2}([\d,]+)/.exec(line);
    if (!bullet) continue;
    const count = Number(bullet[2].replace(/,/g, ""));
    if (!Number.isFinite(count)) continue;
    funnel.push({ stage: bullet[1].trim(), count, conversion: "—" });
  }

  // KPIs bullet list — "- Label (formula): value".
  const kpis: Kpi[] = [];
  for (const raw of sectionLines(lines, /^KPIs/i)) {
    const line = raw.trim();
    if (!line.startsWith("- ")) continue;
    const body = line.slice(2);
    const idx = body.lastIndexOf(":");
    if (idx === -1) {
      kpis.push({ label: body.trim(), value: "—" });
    } else {
      kpis.push({
        label: body.slice(0, idx).trim(),
        value: body.slice(idx + 1).trim() || "—",
      });
    }
  }

  const needsAction = sectionLines(lines, /^Needs action/i)
    .map((l) => l.trim().replace(/^[-*]\s*/, ""))
    .filter((l) => l.length > 0);

  const hasData = funnel.some((s) => s.count > 0);
  return { key, title, hasData, funnel, kpis, needsAction };
}

async function readBoard(
  key: string,
  rel: string,
  fallbackTitle: string,
): Promise<KpiBoard | null> {
  try {
    const text = await fs.readFile(path.join(getVaultPath(), rel), "utf8");
    return parseBoard(key, fallbackTitle, text);
  } catch {
    return null; // board file absent — Lambo never ran for this funnel
  }
}

/** All KPI boards that exist on disk, in declared order. */
export async function getKpiBoards(): Promise<KpiBoard[]> {
  return cached("kpiBoards", 3000, async () => {
    const boards = await Promise.all(
      BOARDS.map((b) => readBoard(b.key, b.rel, b.fallbackTitle)),
    );
    return boards.filter((b): b is KpiBoard => b !== null);
  });
}

/** Compact money: $4.5k / $12k / $850. */
function money(n: number): string {
  if (n >= 10000) return `$${Math.round(n / 1000)}k`;
  if (n >= 1000) return `$${(n / 1000).toFixed(1)}k`;
  return `$${n.toLocaleString()}`;
}

/**
 * YYYY-MM-DD for "today", ET.
 *
 * This said "(UTC) - overdue compare only, exactness not critical". The second
 * half is fair; the first half was the bug. On UTC the board rolls to tomorrow
 * at 20:00 ET, so a follow-up due today starts rendering as overdue during the
 * evening work block - the exact hours the pipeline is being worked.
 */
function todayStr(): string {
  return etToday();
}

/**
 * YYYY-MM-DD `days` ago, ET - for "gone quiet since contact" thresholds.
 *
 * Also stops subtracting milliseconds: `days * 86_400_000` is an hour off across
 * each DST boundary, which moves the cutoff date whenever the anchor sits near
 * midnight. `etDaysAgo` walks the calendar instead.
 */
function daysAgoStr(days: number): string {
  return etDaysAgo(days);
}

/** Days of silence after a contact before a lead is flagged "stale". */
const STALE_AFTER_DAYS = 7;

/**
 * Build a KpiBoard straight from Lambo's live per-deal store (`deals.json`) — the
 * same source the /pipeline board reads — so the dashboard funnel reflects deals
 * the moment BMW enters them or a card moves, instead of waiting for Lambo to
 * regenerate board.md. Stage counts and ACV sums come from current state; the
 * funnel drops the terminal "lost" column. Conversion % needs the historical
 * log, which this path doesn't read, so it shows "—" (the board.md panels on the
 * /dash index still carry Lambo's computed conversions).
 */
function liveBoardFromDeals(key: PipelineKey, file: DealsFile, title: string): KpiBoard {
  const cfg = PIPELINES[key];
  const counts: Record<string, number> = {};
  for (const s of cfg.stages) counts[s.key] = 0;

  let pipelineValue = 0;
  let wonValue = 0;
  let open = 0;
  let hot = 0;
  let acvUnset = 0;
  let overdue = 0;
  // Engagement (only meaningful when touches are logged per-deal — Auctus).
  let touched = 0; // open leads with ≥1 logged outreach touch
  let untouched = 0; // open leads never contacted (the working backlog)
  let stale = 0; // open, contacted, but silent > STALE_AFTER_DAYS
  const today = todayStr();
  const staleCutoff = daysAgoStr(STALE_AFTER_DAYS);

  for (const d of file.deals) {
    counts[d.stage] = (counts[d.stage] ?? 0) + 1;
    const st = cfg.stages.find((s) => s.key === d.stage);
    const acv = typeof d.acv === "number" ? d.acv : null;
    if (d.stage === "won") {
      if (acv !== null) wonValue += acv;
    } else if (!st?.terminal) {
      if (!d.qual.disqualified) {
        open++;
        if (d.qual.band === "hot") hot++;
        if (d.next_touch && d.next_touch < today) overdue++;
        const touches = d.touchpoints ?? 0;
        if (touches > 0) {
          touched++;
          if (d.last_contacted && d.last_contacted < staleCutoff) stale++;
        } else {
          untouched++;
        }
      }
      if (acv !== null) pipelineValue += acv;
      else acvUnset += 1;
    }
  }

  const funnel: FunnelStage[] = cfg.stages
    .filter((s) => s.key !== "lost")
    .map((s) => ({ stage: s.label, count: counts[s.key] ?? 0, conversion: "—" }));

  const kpis: Kpi[] = [
    {
      label: `Open ${cfg.valueLabel}`,
      value: pipelineValue > 0 ? money(pipelineValue) : acvUnset > 0 ? "— (unset)" : "—",
    },
    { label: "Won", value: wonValue > 0 ? money(wonValue) : "—" },
    { label: "Open deals", value: String(open) },
    { label: "Hot", value: String(hot) },
  ];
  // Lambo's engagement KPIs — only on funnels that log touches per deal (Auctus),
  // where "untouched" means a real unworked backlog. D2D logs touches in aggregate,
  // so showing per-deal touched/untouched there would read as all-untouched.
  if (cfg.logsToCsv) {
    kpis.push({ label: "Touched", value: String(touched) });
    kpis.push({ label: "Untouched", value: String(untouched) });
  }

  const needsAction: string[] = [];
  if (overdue > 0) needsAction.push(`${overdue} overdue follow-up${overdue === 1 ? "" : "s"}`);
  if (cfg.logsToCsv) {
    if (stale > 0)
      needsAction.push(`${stale} contacted, no touch in ${STALE_AFTER_DAYS}d`);
    if (untouched > 0)
      needsAction.push(`${untouched} sourced not yet contacted`);
  }

  return { key, title, hasData: file.deals.length > 0, funnel, kpis, needsAction };
}

/**
 * Boards for the Auctus business dashboard, built LIVE from `deals.json` (not
 * board.md) so the tab tracks the /pipeline board to the second. Surfaces both
 * funnels — Auctus B2B and D2D field sales — as non-interactive KpiPanels whose
 * titles link to the editable /pipeline board. Runs the BMW lead intake first so
 * freshly-sourced companies show up immediately, mirroring the old live card.
 */
export async function getKpiBoardsForBusiness(
  business: string,
): Promise<KpiBoard[]> {
  if (business !== "auctus") return [];
  await ingestBmwLeads().catch(() => {}); // pull in new BMW leads before aggregating
  const [auctus, internships] = await Promise.all([
    readDealsWithActivity("auctus"),
    readDealsWithActivity("internships"),
  ]);
  return [
    liveBoardFromDeals("auctus", auctus, "Auctus Pipeline"),
    liveBoardFromDeals("internships", internships, "Field Sales (D2D)"),
  ];
}
