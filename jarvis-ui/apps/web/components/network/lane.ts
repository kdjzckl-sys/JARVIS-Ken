/**
 * Lane identity for the /network board.
 *
 * DELIBERATELY NO COLOUR PER LANE (changed 2026-08-10). The previous version
 * assigned each of the seven lanes its own hue and called it "cadence
 * temperature". In practice it meant every row on the board arrived pre-lit in a
 * different colour, so nothing stood out and colour stopped carrying meaning —
 * the board had a rainbow where it needed a signal. On this board colour means
 * exactly three things (selected, late, cleared) and a lane is a word.
 *
 * What a lane still carries is its RULE: the ceiling that governs how fast
 * Kenneth may touch someone in it, and the game he is playing there. Those come
 * from `areas/network/contacts/README.md` and they are the reason the lane is
 * shown at all.
 */
export interface LaneMeta {
  label: string;
  /** The lane's game, from the CRM README. */
  game: string;
  /** True for lanes with no elapsed-time cadence — they never "go quiet". */
  standing: boolean;
}

export const LANE_META: Record<string, LaneMeta> = {
  "s-and-t": { label: "S&T", game: "Be remembered when they hire", standing: false },
  auctus: { label: "Auctus", game: "Earn the meeting", standing: false },
  "alt-ego": { label: "Alt. Ego", game: "Genuine peer network, not pitches", standing: false },
  college: { label: "College", game: "Relational base for the decade", standing: false },
  faculty: { label: "Faculty", game: "They write the recommendation", standing: false },
  work: { label: "Work", game: "Be the one they vouch for", standing: true },
  personal: { label: "Personal", game: "Surfaced, never scheduled", standing: true },
  // Not a member of LANES — fund invitees come from alumni/pipeline.md, not
  // contacts/*.md, and never appear in the extro roster. They reach the board
  // through the worklist, gated identically to a contact draft.
  fund: { label: "Fund", game: "One institutional ask, on the fund's platform", standing: true },
  unassigned: { label: "Unassigned", game: "Lane not set in frontmatter", standing: true },
};

export function laneMeta(lane: string): LaneMeta {
  return LANE_META[lane] ?? LANE_META.unassigned;
}

/**
 * Career lanes first, then the standing lanes. The roster reads in this order
 * because the career lanes are the ones with a clock — a `work` contact is never
 * late, so putting it above an overdue S&T contact would be a lie about
 * priority.
 */
export const LANE_ORDER = [
  "s-and-t",
  "auctus",
  "alt-ego",
  "college",
  "faculty",
  "work",
  "personal",
  "unassigned",
];

export function laneRank(lane: string): number {
  const i = LANE_ORDER.indexOf(lane);
  return i === -1 ? LANE_ORDER.length : i;
}

/**
 * Normalized name key for joining an extro contact to a pirate pipeline row.
 *
 * The two CRMs are separate files with no shared id, so the only join available
 * is the name — lowercased, parentheticals dropped ("Emily Wood (SHU '19)"),
 * punctuation stripped. Deliberately conservative: a miss renders as "not in the
 * fund pipeline", which is recoverable, while a loose match would assert that two
 * different people are the same person and put the wrong ask in front of one.
 */
export function nameKey(s: string): string {
  return s
    .toLowerCase()
    .replace(/\([^)]*\)/g, " ")
    .replace(/[^a-z\s]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

/** high → 0. Used for ordering only; priority is never colour-coded. */
export function priorityRank(priority: string): number {
  if (priority === "high") return 0;
  if (priority === "medium") return 1;
  return 2;
}

/**
 * Channel label for a draft. `unspecified` is rendered as exactly that — the
 * file didn't say, and inferring a channel would be the same class of mistake
 * as inventing an email address. A draft with an unspecified channel is also
 * blocked from the queue (CRM-SPEC "Draft quality"), so this label is a warning,
 * not a shrug.
 */
export const CHANNEL_LABEL: Record<string, string> = {
  linkedin: "LinkedIn",
  email: "Email",
  x: "X DM",
  dm: "DM",
  text: "Text",
  phone: "Call",
  "in-person": "In person",
  unspecified: "channel not stated",
};

/**
 * hunter's six role lanes, from `areas/career/ROLE-SPEC.md`.
 *
 * A separate vocabulary from `LANE_META` on purpose: extro's lanes are networks
 * Kenneth belongs to, hunter's are role families he applies into. `s-and-t`
 * appears in both and means different things — a person in the S&T network
 * versus a seat on a trading desk — so merging the two maps would silently
 * collapse a relationship lane and a job lane into one word.
 */
export const ROLE_LANE_LABEL: Record<string, string> = {
  ai: "AI",
  "pe-vc": "PE / VC",
  "s-and-t": "S&T",
  sales: "Sales",
  "corp-dev": "Corp dev",
  "founder-edge": "Founder edge",
  "fit-other": "Fit — other",
};

export function roleLaneLabel(lane: string): string {
  return ROLE_LANE_LABEL[lane] ?? (lane || "lane not set");
}

/** Relative day count, in the board's voice. Never a raw negative number. */
export function whenLabel(days: number | null): string {
  if (days === null) return "no date";
  if (days === 0) return "today";
  if (days < 0) return `${-days}d late`;
  return `in ${days}d`;
}
