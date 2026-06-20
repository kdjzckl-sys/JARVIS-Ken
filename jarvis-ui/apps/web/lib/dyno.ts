import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { readDeals } from "./deals";
import { PIPELINES, type PipelineKey } from "@/config/pipelines";
import { outboundWindowStages, leadsInOutboundWindow } from "./outbound-window.mjs";
import { buildOutboundSnapshot } from "./outbound-engine.mjs";

/**
 * Run Dyno, server-side. Reads the live pipeline (read-only on the lead store),
 * runs the SHARED outbound engine over the first-two-stage window, and writes
 * dyno's own artifact — `areas/<business>/bmw/outbound.json`. This is the same
 * snapshot the cron dry-run produces; the UI's "Run Dyno" button hits the route
 * that calls this so counts/cards refresh on demand. It never mutates leads or
 * stages — only dyno's routing output.
 */

const OUT_REL: Record<string, string> = {
  auctus: "areas/auctus/bmw/outbound.json",
};
const BIZ_PIPELINE: Record<string, PipelineKey> = {
  auctus: "auctus",
};

export async function runDyno(
  business: string,
): Promise<{ ok: boolean; verified: number; blocked: number; handedToLambo: number }> {
  const rel = OUT_REL[business];
  const pk = BIZ_PIPELINE[business];
  if (!rel || !pk) return { ok: false, verified: 0, blocked: 0, handedToLambo: 0 };

  const windowKeys = outboundWindowStages(PIPELINES[pk].stages);
  const { deals } = await readDeals(pk);
  const windowDeals = leadsInOutboundWindow(deals, windowKeys);
  const handedToLambo = deals.filter((d) => d.stage === "replied").length;

  const snapshot = {
    updated: new Date().toISOString(),
    ...buildOutboundSnapshot(windowDeals, windowKeys, handedToLambo),
  };
  await fs.writeFile(
    path.join(getVaultPath(), rel),
    JSON.stringify(snapshot, null, 2) + "\n",
    "utf8",
  );
  return { ok: true, verified: snapshot.verified, blocked: snapshot.blocked, handedToLambo };
}
