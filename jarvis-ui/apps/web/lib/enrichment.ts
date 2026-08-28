import fs from "node:fs/promises";
import path from "node:path";
import { getVaultPath } from "@/lib/vault";

/**
 * Read side of the bosch enrichment sidecar (`areas/auctus/enrich/channels.json`).
 *
 * Enrichment deliberately never writes `deals.json` — that store is lambo's, and
 * writing a derived contact back into it freezes bmw's own enrichment on the next
 * pass. The cost of that decision is that SOMETHING has to join the two at read
 * time, and this is it. Without this module a harvested phone number sits in a
 * file nothing reads, which is the exact shape of the enricher-never-fired bug
 * this pipeline has hit before.
 */

export type Confidence = "verified" | "main-line" | "pattern-matched" | "guessed";

export interface EnrichedChannel {
  value: string;
  confidence: Confidence;
  method?: string;
  sources?: string[];
}

export interface EnrichedLead {
  phone?: EnrichedChannel;
  email?: EnrichedChannel;
  linkedin?: EnrichedChannel;
  referral?: EnrichedChannel;
}

/**
 * Acceptance differs by channel, and the difference is the whole point.
 *
 *   phone — `verified` (a DM direct dial) or `main-line` (the firm's published
 *           number) are both dialable. A human answers and you ask for the DM.
 *   email — `verified` ONLY. A pattern-matched address bounces, and bounces
 *           degrade the sending reputation for every real lead behind it.
 *   social/referral — `verified` only; a namesake match sends apex at a stranger.
 */
const ACCEPTED: Record<keyof EnrichedLead, Set<Confidence>> = {
  phone: new Set<Confidence>(["verified", "main-line"]),
  email: new Set<Confidence>(["verified"]),
  linkedin: new Set<Confidence>(["verified"]),
  referral: new Set<Confidence>(["verified"]),
};

function usable(ch: unknown, kind: keyof EnrichedLead): EnrichedChannel | undefined {
  if (!ch || typeof ch !== "object") return undefined;
  const c = ch as Partial<EnrichedChannel>;
  const value = typeof c.value === "string" ? c.value.trim() : "";
  if (!value) return undefined;
  const conf = c.confidence as Confidence;
  if (!ACCEPTED[kind].has(conf)) return undefined;
  return { value, confidence: conf, method: c.method, sources: c.sources };
}

/**
 * Returns lead id -> accepted channels. Never throws: a missing or malformed
 * sidecar means "nothing enriched yet", which must degrade to the un-enriched
 * pipeline rather than taking the board down.
 */
export async function readEnrichment(): Promise<Map<string, EnrichedLead>> {
  const out = new Map<string, EnrichedLead>();
  const abs = path.join(getVaultPath(), "areas/auctus/enrich/channels.json");
  let raw: string;
  try {
    raw = await fs.readFile(abs, "utf8");
  } catch {
    return out;
  }
  let doc: { leads?: Record<string, { channels?: Record<string, unknown> }> };
  try {
    // Tolerate a BOM: this pipeline has had PowerShell-written JSON break a
    // parse and silently empty a store.
    doc = JSON.parse(raw.replace(/^﻿/, ""));
  } catch {
    return out;
  }
  for (const [id, rec] of Object.entries(doc.leads || {})) {
    const ch = rec?.channels || {};
    const lead: EnrichedLead = {};
    const phone = usable(ch.phone, "phone");
    const email = usable(ch.email, "email");
    const linkedin = usable(ch.linkedin, "linkedin");
    const referral = usable(ch.referral, "referral");
    if (phone) lead.phone = phone;
    if (email) lead.email = email;
    if (linkedin) lead.linkedin = linkedin;
    if (referral) lead.referral = referral;
    if (Object.keys(lead).length) out.set(id, lead);
  }
  return out;
}
