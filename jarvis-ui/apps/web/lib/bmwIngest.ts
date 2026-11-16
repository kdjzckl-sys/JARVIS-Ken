import { getAllBmwLeads, bmwLeadsMtime, type Lead } from "./leads";
import { addSourcedDeals } from "./deals";
import { dealIdFromTitle, type Deal, type DealChannels } from "@/config/pipelines";

/**
 * BMW → Lambo intake (deterministic half). Reads every verified BMW lead and
 * enters net-new companies into the Auctus pipeline at `sourced`. Idempotent,
 * non-destructive (see `addSourcedDeals`). Cheap to call on every read: a
 * module-level mtime cache means it only re-parses the CSVs when BMW actually
 * shipped a new/updated file, so the dashboard/board polls don't re-scan ~570
 * rows every few seconds.
 *
 * The fuzzy half — promoting a sourced lead to contacted/replied/meeting from
 * signals in inbox.md / daily notes / calendar — is the Lambo agent's job on its
 * 15-min tick (see `.claude/agents/lambo.md`), not this module.
 */

let lastMtime = -1;
let lastResult = { added: 0, skipped: 0, total: 0 };

function num(v: string): number {
  const x = Number(v);
  return Number.isFinite(x) ? x : 0;
}

/**
 * Geographic footprint gate — Auctus sells only into New Jersey and New York
 * (Kenneth, 2026-07-10). A BMW lead positively resolved to any other US state is
 * blocked from the pipeline HERE, at the single CSV→Lambo intake chokepoint
 * (`addSourcedDeals` has no other caller), so an out-of-footprint CSV dropped in
 * the BMW folder — an OK / TX / FL property-management run, a national healthcare
 * export — can never reach the board.
 *
 * The rule is "drop CONFIRMED out-of-state", NOT "keep only explicit NJ/NY":
 * plenty of legitimate local leads carry a blank `hq_state` (the WOW NYC-automotive
 * rows, several NJ property managers) and one real NJ lead even mis-parses its
 * state column as "enterprise". Rejecting every blank/ambiguous row would wrongly
 * strip ~47 real NJ/NY shops. So a lead is KEPT when its state resolves to NJ, NY,
 * or nothing; it is DROPPED only when we can positively read a different US state
 * from the structured `hq_state` field (or a "City, ST" tag in the city cell).
 */
// CA added 2026-11-16 (Kenneth: "find more leads in CA to call"; CA is the
// focus market in lib/market.mjs). Safe to admit because the dialer's calling
// window is now per lead (the called party's clock), not a blanket ET.
const FOOTPRINT = new Set(["NJ", "NY", "CA"]);
const US_STATES = new Set([
  "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA", "HI", "ID", "IL",
  "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT",
  "NE", "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI",
  "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY", "DC",
]);

/** The last real-US-state token in a "…, ST" blob, uppercased; "" if none. */
function stateTagIn(text: string): string {
  const matches = [...(text || "").matchAll(/,\s*([A-Za-z]{2})\b/g)];
  for (let i = matches.length - 1; i >= 0; i--) {
    const st = matches[i][1].toUpperCase();
    if (US_STATES.has(st)) return st;
  }
  return "";
}

/**
 * Resolve a lead's US state: the structured `hq_state` when it's a valid state
 * code, else a "City, ST" tag parsed from the city cell. Returns "" when no state
 * can be positively read (that lead is kept — see the FOOTPRINT note). Free-text
 * `notes` is deliberately NOT scanned — a stray "…vs Austin, TX market" line would
 * mis-drop an NJ lead, and every real out-of-state row carries a clean `hq_state`.
 */
function resolveState(l: Lead): string {
  const hq = (l.hqState || "").trim().toUpperCase();
  if (US_STATES.has(hq)) return hq;
  return stateTagIn(l.hqCity);
}

/** True unless the lead is positively resolved to a non-NJ/NY US state. */
function inFootprint(l: Lead): boolean {
  const st = resolveState(l);
  return st === "" || FOOTPRINT.has(st);
}

/**
 * Build the outbound channel block dyno routes on from a BMW lead. Each handle
 * is additive — present only when BMW actually found it — so a sparse lead just
 * drops the channels it lacks. Phone is captured for lambo's warm calls, not as
 * a cold channel. Returns undefined when BMW shipped no reachable handle at all.
 */
function leadToChannels(l: Lead): DealChannels | undefined {
  const c: DealChannels = {};
  if (l.email) c.email = l.email;
  if (l.phone) c.phone = l.phone;
  // apex needs the DECISION-MAKER's profile, not the brokerage's page. Only a
  // personal `/in/` URL is a social-identity match; a `/company/` page is not a
  // person and must not clear apex — drop it so the lead falls to enrichment.
  if (l.linkedinUrl && /linkedin\.com\/in\//i.test(l.linkedinUrl)) c.linkedin = l.linkedinUrl;
  if (l.twitter) c.twitter = l.twitter;
  if (l.instagram) c.instagram = l.instagram;
  const referral = [l.referralIntroPath, l.referralMutuals].filter(Boolean).join("; ");
  if (referral) c.referral = referral;
  if (/^(y|yes|true|1)$/i.test(l.smsConsent.trim())) c.sms_consent = true;
  return Object.keys(c).length ? c : undefined;
}

// A signal whose text implies a "when" — feeds the BANT Timeline box.
const TIMELINE_RE =
  /\b(rfp|hiring|hired|posted|posting|job|funding|raised|series [a-d]|acquir|merger|launch|expand|expansion|new office|opening|deadline|q[1-4]\b|migrat|implement|onboard|mandate|compliance|eff\.?\s|effective|new law|act\b)\b/i;

/**
 * Map a BMW lead to a sourced deal. The note leads with BMW's per-lead ANALYST
 * note (the real intel — direct dials, DM background, the angle), then the buying
 * signal, source, scores, and city. Qualification is signal-aware: Fit (0–50,
 * "right buyer?") weights BMW's fit, reachability AND signal strength; the BANT
 * checklist is seeded from the data we actually have (Authority = a named DM with
 * a title; Need = a real buying signal; Timeline = the signal implies a when).
 * Intent stays 0 here (uncontacted) — the ingest sets it from the deal's stage.
 * score/band are recomputed in normalizeDeal.
 */
function leadToDeal(l: Lead): Partial<Deal> {
  const fit5 = num(l.fit);
  const sig5 = num(l.signalScore);
  const reach5 = num(l.reachability);
  // Signal strength now moves Fit — a strong-signal buyer outranks a bland one
  // that happens to share a fit score. Max (5/5/5) = 50.
  const fit = Math.max(0, Math.min(50, Math.round(fit5 * 6 + reach5 * 2 + sig5 * 2)));

  const noteBits: string[] = [];
  if (l.notes) noteBits.push(l.notes); // BMW's per-lead analyst note — the real context
  if (l.signal) {
    noteBits.push(l.signalDate ? `Signal: ${l.signal} (${l.signalDate})` : `Signal: ${l.signal}`);
  } else if (l.signalDate) {
    noteBits.push(`signal ${l.signalDate}`);
  }
  if (l.signalSource && l.signalSource.length <= 80) noteBits.push(`src: ${l.signalSource}`);
  if (fit5 || sig5 || reach5) noteBits.push(`BMW fit ${fit5} / signal ${sig5} / reach ${reach5}`);
  if (l.hqCity || l.hqState) noteBits.push([l.hqCity, l.hqState].filter(Boolean).join(", "));

  return {
    id: dealIdFromTitle(l.company),
    title: l.company,
    // Contact = the decision-maker's name AND their title, so the deal carries
    // the full human, not just a name ("Maria Delgado · Managing Broker").
    subtitle: [l.dmName, l.title].filter(Boolean).join(" · "),
    stage: "sourced",
    acv: null, // BMW doesn't price the deal — set on the board / by Lambo later
    next_action: "Work / contact",
    next_touch: "",
    source: `bmw:${l.source}`,
    priority: null,
    qual: {
      fit,
      intent: 0, // ingest sets this from the stage
      score: 0, // recomputed
      band: "cold", // recomputed
      checklist: {
        budget: false, // can't infer — Kenneth's to confirm
        authority: Boolean(l.dmName && l.title), // a named DM in a real seat
        need: Boolean(l.signal), // a real buying signal = a real need
        timeline: TIMELINE_RE.test(`${l.signal} ${l.notes}`),
      },
      disqualified: false,
      reason: "",
    },
    channels: leadToChannels(l),
    notes: noteBits.join(" · "),
    // Structured state for the focus tier + per-lead clock. Blank stays absent.
    ...(resolveState(l) ? { hq_state: resolveState(l) } : {}),
  };
}

/**
 * Ingest BMW leads into the Auctus pipeline. Returns the counts. Skips the
 * CSV re-parse + write when nothing changed since the last run. `force` bypasses
 * the cache (used by the explicit POST route).
 */
export async function ingestBmwLeads(
  force = false,
): Promise<{ added: number; skipped: number; total: number }> {
  let mt = 0;
  try {
    mt = await bmwLeadsMtime();
  } catch {
    return lastResult;
  }
  if (!force && mt === lastMtime) return lastResult;

  const leads = await getAllBmwLeads();
  // NJ/NY-only footprint: block confirmed out-of-state leads before they enter
  // the pipeline (see the FOOTPRINT note above).
  const eligible = leads.filter(inFootprint);
  const dropped = leads.length - eligible.length;
  if (dropped > 0) {
    console.warn(`[bmwIngest] geo gate dropped ${dropped} out-of-footprint lead(s) (not NJ/NY/CA)`);
  }
  let res;
  try {
    res = await addSourcedDeals("auctus", eligible.map(leadToDeal));
  } catch {
    // readDeals now THROWS on a present-but-unparseable store rather than
    // returning empty (which used to make this rebuild all leads at `sourced`
    // and flatten every stage). Swallow it: keep the last good result and leave
    // the mtime cache un-advanced so the next tick retries the ingest cleanly.
    return lastResult;
  }
  lastMtime = mt;
  lastResult = res;
  return res;
}
