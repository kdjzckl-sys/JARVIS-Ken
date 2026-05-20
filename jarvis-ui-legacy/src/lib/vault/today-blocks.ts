import "server-only";
import { readMd } from "./md";
import { FILES } from "./paths";
import type { Cadence, TodayBlock } from "./types";

/**
 * Derive today's scheduled blocks by:
 *   1) Reading the cadence (block name + "When" string).
 *   2) Treating *every* cadence block as a candidate "today" block.
 *   3) Reading today's journal note for `### HH:MM — <name>` entries to
 *      decorate matched blocks with intent/outcome state.
 *
 * The cadence "When" field is free-form text right now (e.g. "Mon/Wed 9–12").
 * We don't parse it into weekday-aware filtering yet — keeping it free-form
 * means a user with messy cadence text still sees something useful.
 * Filtering by weekday can be a v2 once people standardize the format.
 */
export async function deriveTodayBlocks(cadence: Cadence | null): Promise<TodayBlock[]> {
  if (!cadence) return [];

  const today = new Date().toISOString().slice(0, 10);
  const { raw, exists } = await readMd(FILES.journalDaily(today));
  const blockEntries = exists ? parseDailyBlockEntries(raw) : new Map();

  return cadence.blocks.map((b) => {
    const decorated = blockEntries.get(normalize(b.name));
    return {
      name: b.name,
      when: b.when,
      status: decorated?.status ?? "planned",
      outcome: decorated?.outcome,
      worthIt: decorated?.worthIt,
      notDoing: decorated?.notDoing,
    };
  });
}

function normalize(s: string): string {
  return s.toLowerCase().replace(/[\s_-]+/g, "");
}

/**
 * Parse journal daily note `### HH:MM — <name>` entries.
 *   - Outcome: <text>
 *   - Worth-it: <text>
 *   - Not doing: <text>
 *   - Hit: y|n|partial
 *   - What happened: <text>
 */
function parseDailyBlockEntries(md: string): Map<string, {
  status: TodayBlock["status"];
  outcome?: string;
  worthIt?: string;
  notDoing?: string;
}> {
  const out = new Map<
    string,
    {
      status: TodayBlock["status"];
      outcome?: string;
      worthIt?: string;
      notDoing?: string;
    }
  >();
  const chunks = md.split(/^###\s+/m).slice(1);
  for (const chunk of chunks) {
    const firstLine = chunk.split(/\r?\n/, 1)[0];
    const nameMatch = firstLine.match(/^\d{1,2}:\d{2}\s*[—-]\s*(.+)$/);
    if (!nameMatch) continue;
    const name = nameMatch[1].trim();
    const get = (key: string) => {
      const re = new RegExp(`^-\\s*${key}:\\s*(.+)$`, "mi");
      const m = chunk.match(re);
      return m ? m[1].trim() : undefined;
    };
    const outcome = get("Outcome");
    const worthIt = get("Worth-it");
    const notDoing = get("Not doing");
    const hit = get("Hit");
    let status: TodayBlock["status"] = "in-progress";
    if (hit === "y") status = "hit";
    else if (hit === "n") status = "missed";
    else if (hit === "partial") status = "partial";
    out.set(normalize(name), { status, outcome, worthIt, notDoing });
  }
  return out;
}
