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
  let res;
  try {
    res = await addSourcedDeals("auctus", leads.map(leadToDeal));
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
