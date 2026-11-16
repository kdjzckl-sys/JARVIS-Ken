/**
 * The lead facts — ONE definition, rendered by both dial surfaces.
 *
 * WHY THIS FILE EXISTS
 * --------------------
 * /dial (desk) and /dial/phone (handset) are deliberately different SHAPES: the
 * desk is a one-at-a-time console driven by the keyboard, the phone is a
 * scrollable list driven by a thumb. That difference is a feature.
 *
 * What was NOT a feature: the two screens had independently hand-written field
 * lists, so they showed different FACTS about the same lead. The desk showed
 * rank, stage, band and last-contacted; the phone showed none of the four but
 * did show next-action, which the desk dropped. Both read the identical API
 * payload — every field was already on the wire, each screen just rendered a
 * different subset of it. So the phone quietly answered "who am I calling"
 * differently from the desk, and neither was wrong on its own terms.
 *
 * The fix is not to copy the missing JSX into the other file — that is the same
 * bug with a longer half-life, and the next field added to `CallTarget` lands on
 * one screen again. `leadFacts()` is the single list. Both surfaces map over it.
 * Add a field here and it appears in both places or in neither.
 *
 * Layout stays per-surface. FACTS do not.
 */
import type { CallTarget, PhoneConfidence } from "@/lib/dialer";
import { ET, windowFor } from "@/lib/market.mjs";

export const CONF_STYLE: Record<string, string> = {
  direct: "bg-emerald-500/15 text-emerald-300 border-emerald-500/30",
  "main-line": "bg-amber-500/15 text-amber-300 border-amber-500/30",
  guessed: "bg-rose-500/15 text-rose-300 border-rose-500/30",
  unverified: "bg-slate-500/15 text-slate-300 border-slate-500/30",
};

/**
 * What the confidence chip MEANS. A four-word label is not self-explanatory at
 * 21:00 on the 40th dial, and the hint changes how the call opens — a main line
 * means you are about to meet a gatekeeper.
 */
export const CONF_HINT: Record<PhoneConfidence, string> = {
  direct: "Verified direct line — expect the DM.",
  "main-line": "Firm main line — plan for a gatekeeper.",
  guessed: "Number is a guess. Verify who answers before pitching.",
  unverified: "Unverified number — confirm you have the right person.",
};

export function confHint(c: string): string {
  return CONF_HINT[c as PhoneConfidence] ?? CONF_HINT.unverified;
}

export interface Fact {
  key: string;
  label: string;
  value: string;
  /** Long prose (notes, next action) — surfaces render these in a block, not a cell. */
  long?: boolean;
  /** Worth flagging visually: a harvested number, a guessed one, a stale lead. */
  tone?: "warn" | "good";
}

/**
 * Every fact both screens show about a lead, in reading order.
 *
 * Ordered by what a caller needs BEFORE the line connects: who they are, how
 * much to trust the number, where the lead already stands, then history.
 */
export function leadFacts(lead: CallTarget): Fact[] {
  const facts: Fact[] = [];
  /**
   * The called party's clock, whenever it is not plain ET (lib/market.mjs). A California lead at the
   * top of the list is a different call at 11 AM ET (8 AM there) than at 7 PM ET (4 PM there).
   */
  if (lead.focus || (lead.zones?.length && lead.zones.some((z) => z !== ET))) {
    const w = windowFor(lead.zones?.length ? lead.zones : [ET]);
    facts.push({
      key: "local",
      label: lead.focus ? `${lead.state || "Focus"} · local time` : "Local time",
      value: `${w.local}${w.callable ? (w.polite ? "" : " · outside business hours") : " · not callable now"}`,
      tone: w.callable && w.polite ? "good" : undefined,
    });
  }
  /**
   * A callback his own note asked for. First, because it changes what to say when the line connects
   * ("you asked me to call back at four") and, at its time, it is the best DM signal on the list.
   */
  if (lead.callback) {
    const s = lead.callback.status;
    facts.push({
      key: "callback",
      label: s === "due-now" ? "Callback, due NOW" : s === "overdue" ? "Callback, overdue" : "Callback",
      value: `${lead.callback.label}${lead.callback.from ? ` · "${lead.callback.from}"` : ""}`,
      tone: s === "due-now" || s === "overdue" ? "good" : undefined,
    });
  }
  /**
   * DM reach (lib/dmReach.mjs). "x% when answered" is the number Kenneth asked for; the per-dial
   * figure is what the DM-first view sorts on. The basis and n are printed because most of this is
   * still prior: 3 live DM conversations on a 105-call tape (2026-11-16).
   */
  if (lead.dmReach) {
    const r = lead.dmReach;
    facts.push({
      key: "dmReach",
      label: "DM reach",
      value: `${Math.round(r.pDm * 100)}% when answered · ${Math.round(r.pReach * 100)}% per dial · ${r.basis}${r.n ? `, n=${r.n}` : ""}`,
      tone: r.pDm >= 0.5 ? "good" : r.pDm < 0.2 ? "warn" : undefined,
    });
    facts.push({ key: "dmWhy", label: "Why", value: r.why.join(" · "), long: true });
  }
  facts.push(
    { key: "stage", label: "Stage", value: lead.stage || "—" },
    { key: "rank", label: "Work rank", value: String(lead.rank) },
    { key: "band", label: "Band", value: lead.band || "cold" },
    {
      key: "attempts",
      label: "Prior call attempts",
      value: String(lead.attemptsLogged),
      tone: lead.attemptsLogged >= 4 ? "warn" : undefined,
    },
    {
      key: "lastContacted",
      label: "Last contacted",
      value: lead.lastContacted || "never",
    },
    {
      key: "phoneSource",
      label: "Number from",
      // Neither screen showed this, and it is the one fact that says whether a
      // human verified the digits. A bosch-harvested number reaching the dialer
      // through the sidecar should never look like one bmw confirmed by hand.
      value: lead.phoneSource === "enrichment" ? "enrichment (bosch)" : "pipeline (bmw)",
      tone: lead.phoneSource === "enrichment" ? "warn" : undefined,
    },
  );

  /**
   * Kenneth's manual R/Y/G. Shown because it now DECIDES the position of this
   * row — the shared comparator ranks it above every computed signal. An input
   * that reorders the list while staying invisible on the list is one you stop
   * trusting; a red row that sorts high should say why on its face.
   */
  if (lead.priority) {
    facts.push({
      key: "priority",
      label: "Your flag",
      value:
        lead.priority === "green"
          ? "green — you pushed this up"
          : lead.priority === "red"
            ? "red — you pushed this down"
            : "yellow",
      tone: lead.priority === "red" ? "warn" : undefined,
    });
  }

  if (lead.tollFree) {
    facts.push({
      key: "tollFree",
      label: "Line type",
      value: "toll-free — expect an IVR, not the DM",
      tone: "warn",
    });
  }
  if (lead.sharesNumberWith.length > 0) {
    facts.push({
      key: "shared",
      label: `Same line as ${lead.sharesNumberWith.length} other`,
      // The other names ARE the value: one dial covers all of them, and the
      // person answering can be asked for any.
      value: lead.sharesNumberWith.join(" · "),
      long: true,
    });
  }

  if (lead.nextAction) {
    facts.push({ key: "nextAction", label: "Next action", value: lead.nextAction, long: true });
  }
  if (lead.notes) {
    facts.push({ key: "notes", label: "BMW notes", value: lead.notes, long: true });
  }
  return facts;
}

/** The short facts — the ones that fit a two-column grid or a chip row. */
export function shortFacts(lead: CallTarget): Fact[] {
  return leadFacts(lead).filter((f) => !f.long);
}

/** The prose facts — next action and notes. */
export function longFacts(lead: CallTarget): Fact[] {
  return leadFacts(lead).filter((f) => f.long);
}
