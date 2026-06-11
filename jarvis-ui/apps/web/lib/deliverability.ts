import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";

/**
 * Reader for BMW's email-deliverability / sender-reputation report. Outreach
 * sending is BMW's domain (it owns lead-gen + outreach); this module only
 * *surfaces* what BMW writes — it never sends, scores, or fabricates. When the
 * report file is absent, callers get `null` and the dashboard shows an honest
 * "no data yet" state.
 *
 * BMW (or an export from the sending tool — Instantly / Apollo / Reply.io) is
 * expected to write one JSON file per business at:
 *
 *   areas/<business>/bmw/deliverability.json
 *
 * Contract (all counts are integers over the stated `window`; rates are derived
 * here, never trusted from the file):
 *
 *   {
 *     "updated": "2026-06-11",          // YYYY-MM-DD the report was generated
 *     "domain": "outreach.auctus.com",  // sending domain/subdomain
 *     "window": "last 30d",             // human label for the measurement window
 *     "sent": 420,
 *     "delivered": 410,
 *     "bounced": 10,
 *     "spamComplaints": 1,
 *     "unsubscribes": 4,
 *     "blacklisted": false,
 *     "blacklists": []                  // RBLs the domain/IP appears on, if any
 *   }
 */

export type Health = "good" | "warn" | "bad" | "unknown";

export interface DeliverabilityReport {
  updated: string;
  domain: string;
  window: string;
  sent: number;
  delivered: number;
  bounced: number;
  spamComplaints: number;
  unsubscribes: number;
  blacklisted: boolean;
  blacklists: string[];
  // Derived here, not read from the file:
  bounceRate: number; // bounced / sent (0–1)
  spamRate: number; // spamComplaints / delivered (0–1)
  unsubscribeRate: number; // unsubscribes / delivered (0–1)
  bounceHealth: Health;
  spamHealth: Health;
  blacklistHealth: Health;
  overall: Health;
}

const REL: Record<string, string> = {
  auctus: "areas/auctus/bmw/deliverability.json",
};

function num(v: unknown): number {
  const n = Number(v);
  return Number.isFinite(n) && n >= 0 ? n : 0;
}

function rate(part: number, whole: number): number {
  return whole > 0 ? part / whole : 0;
}

/** Bounce health: <2% good, 2–3% warn, >3% bad (the standard cold-email gate). */
function bounceBand(r: number, sent: number): Health {
  if (sent === 0) return "unknown";
  if (r > 0.03) return "bad";
  if (r >= 0.02) return "warn";
  return "good";
}

/** Spam-complaint health: <0.1% good, 0.1–0.3% warn, >0.3% bad. */
function spamBand(r: number, delivered: number): Health {
  if (delivered === 0) return "unknown";
  if (r > 0.003) return "bad";
  if (r >= 0.001) return "warn";
  return "good";
}

/** Worst-of the component verdicts wins — one red anywhere makes the domain bad. */
function worst(...bands: Health[]): Health {
  if (bands.includes("bad")) return "bad";
  if (bands.includes("warn")) return "warn";
  if (bands.every((b) => b === "unknown")) return "unknown";
  return "good";
}

export async function getDeliverability(
  business: string,
): Promise<DeliverabilityReport | null> {
  const rel = REL[business];
  if (!rel) return null;
  let raw: Record<string, unknown>;
  try {
    const text = await fs.readFile(path.join(getVaultPath(), rel), "utf8");
    raw = JSON.parse(text) as Record<string, unknown>;
  } catch {
    return null; // no report yet, or unreadable — surface as "no data", never fake
  }

  const sent = num(raw.sent);
  const delivered = num(raw.delivered) || Math.max(0, sent - num(raw.bounced));
  const bounced = num(raw.bounced);
  const spamComplaints = num(raw.spamComplaints);
  const unsubscribes = num(raw.unsubscribes);
  const blacklists = Array.isArray(raw.blacklists)
    ? (raw.blacklists as unknown[]).map(String).filter(Boolean)
    : [];
  const blacklisted = Boolean(raw.blacklisted) || blacklists.length > 0;

  const bounceRate = rate(bounced, sent);
  const spamRate = rate(spamComplaints, delivered);
  const unsubscribeRate = rate(unsubscribes, delivered);
  const bounceHealth = bounceBand(bounceRate, sent);
  const spamHealth = spamBand(spamRate, delivered);
  const blacklistHealth: Health = blacklisted ? "bad" : "good";

  return {
    updated: typeof raw.updated === "string" ? raw.updated : "",
    domain: typeof raw.domain === "string" ? raw.domain : "",
    window: typeof raw.window === "string" ? raw.window : "",
    sent,
    delivered,
    bounced,
    spamComplaints,
    unsubscribes,
    blacklisted,
    blacklists,
    bounceRate,
    spamRate,
    unsubscribeRate,
    bounceHealth,
    spamHealth,
    blacklistHealth,
    overall: worst(bounceHealth, spamHealth, blacklistHealth),
  };
}
