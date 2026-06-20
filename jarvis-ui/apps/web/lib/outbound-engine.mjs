// @ts-check
/**
 * The dyno outbound engine — the single, framework-free source of truth for the
 * verification gate and channel routing. No imports, no I/O: pure functions over
 * a typed `Evidence` object, so the UI, the API route, and the cron dry-run all
 * decide identically, and the rules can be unit-tested in isolation.
 *
 * THE RULES (from the build spec):
 *  - Five dyno checks: icp, email, phone, social, compliance. Each is
 *    "pass" | "fail" | "pending". Anything not positively confirmed counts as a
 *    FAIL for the gate — ambiguity is never a maybe.
 *  - A lead is VERIFIED iff ICP passes AND compliance passes AND it is reachable
 *    on at least one COLD channel (email OR social OR a real referral path).
 *  - Cold channels: email→cruise, social→apex, referral→paddock. A verified lead
 *    routes to EVERY cold channel it clears.
 *  - spark (text) is a consented FOLLOW-UP flag, never a cold first touch: set it
 *    when phone is valid AND consent is on file AND a cold channel already opened
 *    the thread. It is never a routing destination on its own.
 *  - A phone number alone NEVER makes a lead routable (phone is for lambo's warm
 *    calls on reply, not cold outreach).
 */

/** The five verification checks dyno evaluates, in display order. */
export const DYNO_CHECKS = /** @type {const} */ (["icp", "email", "phone", "social", "compliance"]);

/** Cold channels dyno can route a verified lead to (spark is a follow-up flag). */
export const COLD_CHANNELS = /** @type {const} */ (["cruise", "apex", "paddock"]);

const FIT_MIN = 20; // qual.fit (0–50) below this = too weak to work outbound yet

const DNC_RE =
  /\b(?:do not (?:call|contact)|don'?t (?:call|contact)|dnc|unsubscribe|remove me|opt(?:ed)? ?out|no (?:further )?contact)\b/i;

/**
 * @typedef {"pass" | "fail" | "pending"} CheckStatus
 * @typedef {{ icp: CheckStatus, email: CheckStatus, phone: CheckStatus, social: CheckStatus, compliance: CheckStatus, referral: boolean, consent: boolean }} Evidence
 * @typedef {{ lead_id: string, checks: { icp: CheckStatus, email: CheckStatus, phone: CheckStatus, social: CheckStatus, compliance: CheckStatus }, verified: boolean, channels: string[], followup: boolean, blocked_reason: string | null }} LeadVerdict
 */

/** A check counts toward the gate only when it positively passed. pending/fail = no. */
export function passed(/** @type {CheckStatus} */ status) {
  return status === "pass";
}

/** Is a verified lead clear for one specific cold channel? spark is never cold. */
export function channelOK(/** @type {string} */ channel, /** @type {Evidence} */ ev) {
  switch (channel) {
    case "cruise":
      return passed(ev.email);
    case "apex":
      return passed(ev.social);
    case "paddock":
      return Boolean(ev.referral);
    default:
      return false; // spark + anything else: not a cold routing destination
  }
}

/** Reachable on at least one cold channel — email, social, or a real referral path. */
export function reachable(/** @type {Evidence} */ ev) {
  return passed(ev.email) || passed(ev.social) || Boolean(ev.referral);
}

/** VERIFIED iff ICP passes AND compliance passes AND reachable on a cold channel. */
export function verified(/** @type {Evidence} */ ev) {
  return passed(ev.icp) && passed(ev.compliance) && reachable(ev);
}

/** Why a lead is blocked — the first failing gate, for the card to surface. */
export function blockReason(/** @type {Evidence} */ ev) {
  if (!passed(ev.icp)) return "icp";
  if (!passed(ev.compliance)) return "compliance";
  if (!reachable(ev)) return "unreachable";
  return null;
}

/**
 * The routing decision for one lead's evidence.
 * @param {Evidence} ev
 * @returns {{ verified: boolean, channels: string[], followup: boolean, blocked_reason: string | null }}
 */
export function route(ev) {
  if (!verified(ev)) {
    return { verified: false, channels: [], followup: false, blocked_reason: blockReason(ev) };
  }
  const channels = COLD_CHANNELS.filter((c) => channelOK(c, ev));
  // spark: consented follow-up. Needs a valid phone, consent on file, AND a cold
  // channel to follow up on — so it can never be the first (cold) touch.
  const followup = passed(ev.phone) && ev.consent === true && channels.length > 0;
  return { verified: true, channels, followup, blocked_reason: null };
}

/**
 * Build a lead's Evidence from its pipeline deal (heuristic, no live enrichment).
 * Channel handles are authoritative; ICP comes from qual; compliance from a DNC
 * scan of the deal text. Absence of a handle = "fail" (per the ambiguity rule),
 * never "pending" — pending is a UI state for a lead dyno hasn't evaluated yet.
 * @param {any} deal
 * @returns {Evidence}
 */
export function evidenceFromDeal(deal) {
  const ch = (deal && deal.channels) || {};
  const q = (deal && deal.qual) || {};
  const text = `${deal?.subtitle || ""}  ${deal?.notes || ""}  ${deal?.next_action || ""}`;
  return {
    icp: q.disqualified ? "fail" : (q.fit ?? 0) >= FIT_MIN ? "pass" : "fail",
    email: ch.email ? "pass" : "fail",
    phone: ch.phone ? "pass" : "fail",
    social: ch.linkedin || ch.twitter || ch.instagram ? "pass" : "fail",
    compliance: DNC_RE.test(text) ? "fail" : "pass",
    referral: Boolean(ch.referral),
    consent: ch.sms_consent === true,
  };
}

/**
 * Evaluate one deal end to end into the per-lead verdict the panel renders.
 * @param {any} deal
 * @returns {LeadVerdict}
 */
export function evaluate(deal) {
  const ev = evidenceFromDeal(deal);
  const r = route(ev);
  return {
    lead_id: deal.id,
    checks: { icp: ev.icp, email: ev.email, phone: ev.phone, social: ev.social, compliance: ev.compliance },
    referral: ev.referral, // a real warm-intro path (paddock) — not one of the 5 dots
    verified: r.verified,
    channels: r.channels,
    followup: r.followup,
    blocked_reason: r.blocked_reason,
  };
}

/**
 * Build the full `outbound.json` snapshot from the outbound-window deals. Pure —
 * the caller stamps `updated` and writes the file. Shared by the cron dry-run and
 * the Run Dyno API so they produce byte-identical routing. `routed.spark` counts
 * the consented-follow-up flags (spark is not a cold channel, but the panel shows
 * its count). `handedToLambo` is supplied by the caller (deals that already
 * replied and left the window).
 * @param {any[]} windowDeals
 * @param {string[]} windowKeys
 * @param {number} handedToLambo
 */
export function buildOutboundSnapshot(windowDeals, windowKeys, handedToLambo) {
  const routed = {
    cruise: { count: 0, leads: /** @type {string[]} */ ([]) },
    apex: { count: 0, leads: /** @type {string[]} */ ([]) },
    paddock: { count: 0, leads: /** @type {string[]} */ ([]) },
    spark: { count: 0, leads: /** @type {string[]} */ ([]) },
  };
  const per_lead = /** @type {LeadVerdict[]} */ ([]);
  const blocked_reasons = /** @type {Record<string, number>} */ ({});
  let verifiedN = 0;
  let blockedN = 0;

  for (const deal of windowDeals) {
    const v = evaluate(deal);
    per_lead.push(v);
    if (v.verified) {
      verifiedN++;
      for (const c of v.channels) {
        routed[/** @type {"cruise"|"apex"|"paddock"} */ (c)].count++;
        routed[/** @type {"cruise"|"apex"|"paddock"} */ (c)].leads.push(v.lead_id);
      }
      if (v.followup) {
        routed.spark.count++;
        routed.spark.leads.push(v.lead_id);
      }
    } else {
      blockedN++;
      const r = v.blocked_reason || "blocked";
      blocked_reasons[r] = (blocked_reasons[r] || 0) + 1;
    }
  }
  // Cap the stored id lists so the file stays small; counts stay exact. per_lead
  // is kept whole — the board needs a verdict for every visible card.
  for (const c of /** @type {const} */ (["cruise", "apex", "paddock", "spark"])) {
    routed[c].leads = routed[c].leads.slice(0, 50);
  }

  return {
    window: { stages: windowKeys, leads_in_window: windowDeals.length },
    verified: verifiedN,
    blocked: blockedN,
    handed_to_lambo: handedToLambo,
    routed,
    per_lead,
    _engine: {
      mode: "heuristic-local",
      blocked_reasons,
      note:
        "Heuristic gate from deal channels/qual/notes — no live deliverability/" +
        "identity/consent verification (needs enrichment). Nothing was sent.",
    },
  };
}
