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

/**
 * Map a BMW lead to a sourced deal. BMW scores fit/signal/reachability 1–5;
 * we seed Lambo's Fit (0–50, "right buyer?") from fit+reachability and leave
 * Intent at 0 (uncontacted) — score/band are recomputed in normalizeDeal. The
 * note leads with BMW's buying-signal TEXT (the "why now" that makes a lead a
 * meeting, not just a name), then its source, scores, and city — so the card's
 * notes carry real context instead of bare numbers.
 */
function leadToDeal(l: Lead): Partial<Deal> {
  const fit5 = num(l.fit);
  const sig5 = num(l.signalScore);
  const reach5 = num(l.reachability);
  const fit = Math.max(0, Math.min(50, Math.round(((fit5 + reach5) / 2) * 10)));

  const noteBits: string[] = [];
  // Lead with the buying signal itself — what BMW actually found.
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
      intent: 0,
      score: 0, // recomputed
      band: "cold", // recomputed
      checklist: { budget: false, authority: Boolean(l.dmName), need: false, timeline: false },
      disqualified: false,
      reason: "",
    },
    channels: leadToChannels(l),
    notes: noteBits.join(" · "),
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
  const res = await addSourcedDeals("auctus", leads.map(leadToDeal));
  lastMtime = mt;
  lastResult = res;
  return res;
}
