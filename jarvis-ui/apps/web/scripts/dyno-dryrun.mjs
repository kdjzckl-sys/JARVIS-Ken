// @ts-check
/**
 * dyno-dryrun.mjs — a REAL dyno pass over the live Auctus pipeline, dry-run.
 *
 * What it does:
 *   1. Reads the live kanban (areas/auctus/lambo/deals.json).
 *   2. Filters to the outbound window — the first two stages only — using the
 *      SAME canonical filter the UI and the dyno contract use (outbound-window.mjs).
 *   3. Verifies each in-window lead against what is actually in the record:
 *        - ICP fit      → qual.disqualified / qual.fit
 *        - DNC / unreachable → notes scan (compliance + reachability)
 *        - email/social/referral/phone/consent → deal.channels (BMW-enriched) first,
 *          then a text scan of subtitle + notes + next_action as fallback
 *      and routes each cleared cold channel (email→cruise, social[LinkedIn/X/IG]→apex,
 *      referral path→paddock, phone+consent→spark — spark only as a FOLLOW-UP, never a
 *      first touch, so it also needs another channel cleared). lambo is NOT a cold
 *      channel: it owns replies, counted as `handed_to_lambo` (deals at stage `replied`).
 *   4. Writes the real routing snapshot to areas/auctus/bmw/outbound.json.
 *
 * DRY-RUN means: it sends NOTHING and moves NO cards — it only reads the board and
 * writes dyno's routing snapshot (dyno's normal, non-destructive output). It does
 * NOT do real external verification (live deliverability, phone reachability,
 * LinkedIn identity match, consent provenance) — that needs enrichment (Exa/
 * Firecrawl + a verification provider) and is flagged, not faked. A lead with ICP
 * fit but no reachable channel in its record is reported as blocked: needs-enrichment.
 *
 * Run:  node scripts/dyno-dryrun.mjs            (writes outbound.json)
 *       node scripts/dyno-dryrun.mjs --no-write (print only, write nothing)
 */
import { fileURLToPath } from "node:url";
import { dirname, join, resolve } from "node:path";
import { readFileSync, writeFileSync } from "node:fs";
import {
  leadsInOutboundWindow,
  outboundWindowStages,
  OUTBOUND_CHANNELS,
} from "../lib/outbound-window.mjs";

const __dirname = dirname(fileURLToPath(import.meta.url));
// scripts/ -> apps/web -> apps -> jarvis-ui -> JARVIS (vault root). Honors the
// same override the server's getVaultPath() uses.
const VAULT = process.env.JARVIS_VAULT_PATH || resolve(__dirname, "..", "..", "..", "..");
const DEALS_PATH = join(VAULT, "areas/auctus/lambo/deals.json");
const OUT_PATH = join(VAULT, "areas/auctus/bmw/outbound.json");
const WRITE = !process.argv.includes("--no-write");

// First two stages of PIPELINES.auctus.stages (config/pipelines.ts). Kept as a
// literal mirror so this script has no TS import; run through the canonical
// function so the "first two" rule lives in one place.
const AUCTUS_STAGES = [{ key: "sourced" }, { key: "contacted" }];
const WINDOW_KEYS = outboundWindowStages(AUCTUS_STAGES);

const FIT_MIN = 20; // qual.fit (0–50) below this = too weak to work outbound yet

const EMAIL_RE = /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/;
const PHONE_RE = /(?:\+?\d[\d\-.\s()]{8,}\d)/;
// Personal profile ONLY — apex needs the decision-maker, so a `/company/` page
// is not a social-identity match and must not clear the social channel.
const LINKEDIN_RE = /linkedin\.com\/in\//i;
const TWITTER_RE = /(?:twitter\.com\/|x\.com\/|(?:^|\s)@[A-Za-z0-9_]{2,15}\b)/i;
const INSTAGRAM_RE = /instagram\.com\/|(?:^|\s)ig[:\s]/i;
// A real warm-intro path or named mutual connection — paddock's only fuel.
const REFERRAL_RE = /\b(?:warm intro|intro(?:duction)? (?:via|from|through)|referr(?:al|ed)|mutual(?:s| connection)|introduced by|knows? (?:our|a)|via (?:a )?(?:client|mutual|connection))\b/i;
const CONSENT_RE = /\b(?:consent|opted[-\s]?in|opt[-\s]?in|sms ok|texting ok|agreed to (?:be )?text)\b/i;
const DNC_RE = /\b(?:do not (?:call|contact)|dnc|unsubscribe|remove me)\b/i;
const UNREACHABLE_RE = /\b(?:unreachable|couldn'?t (?:get|reach)|bad number|wrong (?:number|contact)|no (?:phone|email|contact) (?:found|on file))\b/i;

/** @param {any} deal */
function verify(deal) {
  const q = deal.qual || {};
  const text = `${deal.subtitle || ""}  ${deal.notes || ""}  ${deal.next_action || ""}`;

  if (q.disqualified) return { cleared: [], blocked: "disqualified" };
  if (DNC_RE.test(text)) return { cleared: [], blocked: "dnc/suppressed" };
  if ((q.fit ?? 0) < FIT_MIN) return { cleared: [], blocked: "low-fit" };

  // Structured handles BMW enriched (deal.channels) are authoritative; fall back
  // to a text scan of subtitle/notes for older or manually-entered deals.
  const ch = deal.channels && typeof deal.channels === "object" ? deal.channels : {};
  const hasEmail = Boolean(ch.email) || EMAIL_RE.test(text);
  const hasPhone = Boolean(ch.phone) || PHONE_RE.test(text);
  const hasSocial =
    Boolean(ch.linkedin || ch.twitter || ch.instagram) ||
    LINKEDIN_RE.test(text) ||
    TWITTER_RE.test(text) ||
    INSTAGRAM_RE.test(text);
  const hasReferral = Boolean(ch.referral) || REFERRAL_RE.test(text);
  const hasConsent = ch.sms_consent === true || CONSENT_RE.test(text);

  // Cold channels first — these can open a conversation.
  const cleared = [];
  if (hasEmail) cleared.push("cruise");
  if (hasSocial) cleared.push("apex");
  if (hasReferral) cleared.push("paddock");

  // spark is a FOLLOW-UP only, never a first touch: it needs phone + logged
  // consent AND at least one other channel already opening the thread.
  if (hasPhone && hasConsent && cleared.length > 0) cleared.push("spark");

  if (cleared.length === 0) {
    // ICP-fit, not suppressed, but no COLD channel sits in the record. A bare
    // phone is NOT a cold channel here — it's for lambo's warm calls on reply.
    return { cleared: [], blocked: UNREACHABLE_RE.test(text) ? "marked-unreachable" : "needs-enrichment" };
  }
  return { cleared, blocked: null };
}

function main() {
  let dealsFile;
  try {
    dealsFile = JSON.parse(readFileSync(DEALS_PATH, "utf8"));
  } catch (e) {
    console.error(`dyno dry-run: cannot read ${DEALS_PATH}: ${(e && e.message) || e}`);
    process.exit(1);
  }
  const deals = Array.isArray(dealsFile.deals) ? dealsFile.deals : [];
  const window = leadsInOutboundWindow(deals, WINDOW_KEYS);
  // lambo owns every reply: a lead that responded has moved to `replied` and out
  // of the outbound window. That count is the handoff, not a routed cold channel.
  const handedToLambo = deals.filter((d) => d && d.stage === "replied").length;

  const routed = {};
  for (const ch of OUTBOUND_CHANNELS) routed[ch] = { count: 0, leads: [] };
  const blockedReasons = {};
  let verified = 0;
  let blocked = 0;

  for (const lead of window) {
    const { cleared, blocked: reason } = verify(lead);
    if (cleared.length > 0) {
      verified++;
      for (const ch of cleared) {
        routed[ch].count++;
        routed[ch].leads.push(lead.id);
      }
    } else {
      blocked++;
      blockedReasons[reason] = (blockedReasons[reason] || 0) + 1;
    }
  }

  // Cap stored lead-id lists so outbound.json stays small; counts stay exact.
  for (const ch of OUTBOUND_CHANNELS) routed[ch].leads = routed[ch].leads.slice(0, 50);

  const snapshot = {
    updated: new Date().toISOString(),
    window: { stages: WINDOW_KEYS, leads_in_window: window.length },
    verified,
    blocked,
    handed_to_lambo: handedToLambo,
    routed,
    _dryrun: {
      mode: "heuristic-local",
      blocked_reasons: blockedReasons,
      note:
        "Dry-run: routed from contact data present in deals.json; NO real deliverability/" +
        "phone/identity/consent verification (needs enrichment). Nothing was sent.",
    },
  };

  // ── report ────────────────────────────────────────────────────────────────
  console.log(`\ndyno dry-run — Auctus outbound window (stages: ${WINDOW_KEYS.join(", ")})`);
  console.log(`  leads in window : ${window.length}  (of ${deals.length} total deals)`);
  console.log(`  verified (≥1 ch): ${verified}`);
  console.log(`  blocked         : ${blocked}`);
  console.log(`  → lambo (replied) : ${handedToLambo}`);
  console.log(`  routed →`);
  for (const ch of OUTBOUND_CHANNELS) console.log(`    ${ch.padEnd(7)}: ${routed[ch].count}`);
  console.log(`  blocked reasons →`);
  for (const [r, n] of Object.entries(blockedReasons).sort((a, b) => b[1] - a[1])) {
    console.log(`    ${String(r).padEnd(18)}: ${n}`);
  }

  if (WRITE) {
    // Change-detection: only rewrite when the routing actually changed. Ignoring
    // the `updated` timestamp keeps a 24/7 cron from churning the file (and the
    // auto-commit hook) every run when nothing moved on the board.
    const stable = (o) => {
      const { updated, ...rest } = o;
      void updated;
      return JSON.stringify(rest);
    };
    let changed = true;
    try {
      changed = stable(JSON.parse(readFileSync(OUT_PATH, "utf8"))) !== stable(snapshot);
    } catch {
      changed = true; // absent/unreadable — write it
    }
    if (changed || process.argv.includes("--force")) {
      writeFileSync(OUT_PATH, JSON.stringify(snapshot, null, 2) + "\n", "utf8");
      console.log(`\n  wrote ${OUT_PATH}`);
    } else {
      console.log(`\n  unchanged since last run — not rewritten (use --force to override).`);
    }
  } else {
    console.log(`\n  --no-write: nothing written.`);
  }
  console.log("");
}

main();
