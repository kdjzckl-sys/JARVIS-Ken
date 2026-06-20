import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { readDeals } from "./deals";
import { PIPELINES, type PipelineKey } from "@/config/pipelines";
import {
  OUTBOUND_CHANNELS,
  outboundWindowStages,
  leadsInOutboundWindow,
  type OutboundChannel,
} from "./outbound-window.mjs";
import type { LeadVerdict } from "./outbound-engine.mjs";

/**
 * Reader for the Outbound panel's data sources. `dyno` (the router agent)
 * verifies each lead in the first two pipeline stages and fans the cleared ones
 * out to its cold channel agents (cruise/apex/paddock/spark), writing one routing
 * snapshot to `areas/<business>/bmw/outbound.json`. lambo is NOT a routed channel:
 * it owns every reply, so its number is `handed_to_lambo`, not a `routed` entry.
 * This module surfaces that snapshot — it never verifies, routes, or sends.
 * Absent file → `null`, and the panel shows an honest empty/pending state.
 *
 * Contract (`outbound.json`):
 *   {
 *     "updated": "<iso8601>",
 *     "window": { "stages": ["sourced","contacted"], "leads_in_window": 3 },
 *     "verified": 2,
 *     "blocked": 1,
 *     "handed_to_lambo": 1,
 *     "routed": {
 *       "cruise":  { "count": 2, "leads": ["acme-corp"] },
 *       "apex":    { "count": 1, "leads": [] },
 *       "paddock": { "count": 0, "leads": [] },
 *       "spark":   { "count": 0, "leads": [] }
 *     }
 *   }
 */

export type { OutboundChannel };

export interface ChannelRouting {
  count: number;
  leads: string[];
}

export type { LeadVerdict };

export interface OutboundReport {
  updated: string;
  window: { stages: string[]; leadsInWindow: number };
  verified: number;
  blocked: number;
  /** Leads that replied on any channel and were claimed by lambo (left the window). */
  handedToLambo: number;
  routed: Record<OutboundChannel, ChannelRouting>;
  /** Per-lead verdicts, keyed by lead_id — drives each card's dots/chips/reason. */
  perLead: Record<string, LeadVerdict>;
}

/** Live cross-check of the window, read straight from the kanban (deals.json). */
export interface OutboundWindow {
  stages: { key: string; label: string }[];
  count: number;
}

const REL: Record<string, string> = {
  auctus: "areas/auctus/bmw/outbound.json",
};

/** Which interactive pipeline a business dashboard maps to for the window read. */
const BIZ_PIPELINE: Record<string, PipelineKey> = {
  auctus: "auctus",
};

function num(v: unknown): number {
  const n = Number(v);
  return Number.isFinite(n) && n >= 0 ? n : 0;
}

function strs(v: unknown): string[] {
  return Array.isArray(v) ? v.map(String).filter(Boolean) : [];
}

export async function getOutbound(business: string): Promise<OutboundReport | null> {
  const rel = REL[business];
  if (!rel) return null;
  let raw: Record<string, unknown>;
  try {
    const text = await fs.readFile(path.join(getVaultPath(), rel), "utf8");
    raw = JSON.parse(text) as Record<string, unknown>;
  } catch {
    return null; // not routed yet, or unreadable — surface as "no data", never fake
  }

  const routedRaw =
    raw.routed && typeof raw.routed === "object" ? (raw.routed as Record<string, unknown>) : {};
  const routed = {} as Record<OutboundChannel, ChannelRouting>;
  for (const ch of OUTBOUND_CHANNELS) {
    const r =
      routedRaw[ch] && typeof routedRaw[ch] === "object"
        ? (routedRaw[ch] as Record<string, unknown>)
        : {};
    const leads = strs(r.leads);
    routed[ch] = { count: num(r.count) || leads.length, leads };
  }

  const win =
    raw.window && typeof raw.window === "object" ? (raw.window as Record<string, unknown>) : {};

  const perLead: Record<string, LeadVerdict> = {};
  if (Array.isArray(raw.per_lead)) {
    for (const entry of raw.per_lead as unknown[]) {
      if (entry && typeof entry === "object") {
        const v = entry as LeadVerdict;
        if (typeof v.lead_id === "string") perLead[v.lead_id] = v;
      }
    }
  }

  return {
    updated: typeof raw.updated === "string" ? raw.updated : "",
    window: { stages: strs(win.stages), leadsInWindow: num(win.leads_in_window) },
    verified: num(raw.verified),
    blocked: num(raw.blocked),
    handedToLambo: num(raw.handed_to_lambo),
    routed,
    perLead,
  };
}

/**
 * The live window straight from the kanban: how many leads currently sit in the
 * first two stages. Used for the header count + empty-state when `outbound.json`
 * is absent, and as a truth cross-check against dyno's snapshot. Reuses the same
 * `leadsInOutboundWindow` filter dyno's queue is contractually bound to.
 */
export async function getOutboundWindow(business: string): Promise<OutboundWindow | null> {
  const pk = BIZ_PIPELINE[business];
  if (!pk) return null;
  const cfg = PIPELINES[pk];
  const windowStages = cfg.stages.slice(0, 2);
  const windowKeys = outboundWindowStages(cfg.stages);
  const { deals } = await readDeals(pk);
  const inWindow = leadsInOutboundWindow(deals, windowKeys);
  return {
    stages: windowStages.map((s) => ({ key: s.key, label: s.label })),
    count: inWindow.length,
  };
}
