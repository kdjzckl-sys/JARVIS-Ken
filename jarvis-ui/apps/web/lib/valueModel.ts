import type { Deal } from "@/config/pipelines";
import type { Lead } from "@/lib/leads";

/**
 * Quantified Auctus value estimate for one lead — the "here's what we can do for
 * you" number the cold outreach leads with. DETERMINISTIC and grounded: it's a
 * transparent model over the lead's real vertical + headcount + buying signal,
 * NOT an LLM guess. The message generator is told to use these numbers verbatim
 * and to present the range as an estimate with the stated basis — so the email
 * quantifies with a defensible figure instead of a fabricated one.
 *
 * Auctus sells AI-ops: it automates the repetitive front/back-office work a
 * small real-estate/title/mortgage shop drowns in. The value has two legs:
 *   1. TIME  — automatable admin hours/week -> $/mo at a loaded admin rate.
 *   2. UPSIDE — for lead-response verticals, faster/every-lead follow-up converts
 *      deals that currently leak. Stated separately (it's upside, not savings).
 * Every assumption is returned so the copy can say "based on ~N staff and X".
 */

export interface ValueEstimate {
  workflow: string; // the specific thing Auctus would automate first
  hoursPerWeek: [number, number]; // automatable admin hours reclaimed
  dollarsPerMonth: [number, number]; // time savings in $/mo (loaded admin rate)
  upside?: string; // revenue-upside line for lead-response verticals (optional)
  staffBasis: number; // headcount the estimate is built on
  assumptions: string[]; // stated, so nothing reads as fabricated precision
  confidence: "estimate" | "rough"; // "rough" when headcount was unknown/guessed
}

/** Loaded cost of an hour of front-office admin time (salary + overhead), the
 * rate the $/mo conversion uses. Conservative NJ/NY small-business figure. */
const ADMIN_HOURLY = 32;
const WEEKS_PER_MONTH = 4.33;

/** Pull a representative staff count from BMW's free-text headcount ("5 staff",
 * "10-20", "~12 employees"). Returns null when nothing numeric is present. */
function parseHeadcount(raw: string): number | null {
  if (!raw) return null;
  const nums = (raw.match(/\d+/g) || []).map(Number).filter((n) => n > 0 && n < 100000);
  if (!nums.length) return null;
  // A range ("10-20") -> midpoint; a single number -> itself.
  if (nums.length >= 2) return Math.round((nums[0] + nums[1]) / 2);
  return nums[0];
}

/** Vertical profile: which workflow Auctus targets first, how many automatable
 * admin hours/week PER staff member that vertical carries, and whether it's a
 * lead-response business (gets the revenue-upside line). Matched on BMW's
 * industry string + the deal title as a fallback. */
interface Vertical {
  match: RegExp;
  workflow: string;
  hoursPerStaff: number; // automatable admin hours/week per person
  leadResponse: boolean;
}
const VERTICALS: Vertical[] = [
  {
    match: /broker|realt|real estate|agency|homes/i,
    workflow: "lead intake, follow-up sequencing, and listing/transaction admin",
    hoursPerStaff: 3.5,
    leadResponse: true,
  },
  {
    match: /property manage|\bpm\b|landlord|rental/i,
    workflow: "tenant/owner comms, maintenance intake, and rent-reg compliance paperwork",
    hoursPerStaff: 4,
    leadResponse: false,
  },
  {
    match: /title|abstract|settlement|escrow/i,
    workflow: "order intake, title/settlement document prep, and status-update emails",
    hoursPerStaff: 4.5,
    leadResponse: false,
  },
  {
    match: /mortgage|loan|lend|finance/i,
    workflow: "borrower intake, document collection chase, and application status updates",
    hoursPerStaff: 4,
    leadResponse: true,
  },
];
const DEFAULT_VERTICAL: Vertical = {
  match: /.^/,
  workflow: "repetitive front-office admin, intake, and follow-up",
  hoursPerStaff: 3,
  leadResponse: false,
};

function round(n: number, step: number): number {
  return Math.round(n / step) * step;
}

/**
 * Build the quantified estimate for a deal from its BMW record. Falls back to a
 * conservative small-shop assumption (owner + ~2) when headcount is unknown, and
 * flags that as `rough`. Only the automatable FRACTION of each seat's admin is
 * counted (not their whole week), so the number stays credible on a cold email.
 */
export function estimateValue(deal: Deal, lead: Lead | null): ValueEstimate {
  const industry = `${lead?.industry ?? ""} ${deal.title}`;
  const vert = VERTICALS.find((v) => v.match.test(industry)) ?? DEFAULT_VERTICAL;

  const parsed = parseHeadcount(lead?.headcount ?? "");
  const staff = parsed ?? 3; // conservative owner-operator default
  const confidence: ValueEstimate["confidence"] = parsed ? "estimate" : "rough";

  // Automatable hours/week: per-staff rate, but with diminishing scale — a bigger
  // shop doesn't automate perfectly linearly. Cap the multiplier so the number
  // stays defensible for a larger office.
  const effectiveStaff = Math.min(staff, 20) + Math.max(0, staff - 20) * 0.3;
  const midHours = vert.hoursPerStaff * effectiveStaff;
  const hoursLo = round(midHours * 0.7, 1);
  const hoursHi = round(midHours * 1.15, 1);

  const dollarsLo = round(hoursLo * WEEKS_PER_MONTH * ADMIN_HOURLY, 50);
  const dollarsHi = round(hoursHi * WEEKS_PER_MONTH * ADMIN_HOURLY, 50);

  const assumptions = [
    parsed ? `~${staff} staff (from the lead record)` : "an owner-operator + ~2 (headcount wasn't listed — conservative)",
    `only the automatable slice of front-office admin (~${vert.hoursPerStaff} hrs/person/wk)`,
    `time valued at $${ADMIN_HOURLY}/hr loaded`,
  ];

  const upside = vert.leadResponse
    ? "plus revenue upside from every inbound lead getting an instant, personal follow-up instead of leaking to the first agent who calls back"
    : undefined;

  return {
    workflow: vert.workflow,
    hoursPerWeek: [hoursLo, hoursHi],
    dollarsPerMonth: [dollarsLo, dollarsHi],
    upside,
    staffBasis: staff,
    assumptions,
    confidence,
  };
}

/** One-line, copy-ready phrasing of the estimate for the outreach prompt (fed to
 * the model as a grounded fact to state, not invent). */
export function valueLine(v: ValueEstimate): string {
  const hrs = v.hoursPerWeek[0] === v.hoursPerWeek[1]
    ? `${v.hoursPerWeek[0]}`
    : `${v.hoursPerWeek[0]}-${v.hoursPerWeek[1]}`;
  const usd = `$${v.dollarsPerMonth[0].toLocaleString()}-${v.dollarsPerMonth[1].toLocaleString()}`;
  return (
    `Automating ${v.workflow} would reclaim ~${hrs} hrs/week ` +
    `(~${usd}/mo at $${ADMIN_HOURLY}/hr loaded)${v.upside ? `, ${v.upside}` : ""}. ` +
    `Basis (${v.confidence}): ${v.assumptions.join("; ")}.`
  );
}
