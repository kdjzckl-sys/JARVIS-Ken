/**
 * Lane identity for the /network board.
 *
 * The colour encodes CADENCE TEMPERATURE, not decoration: the faster a lane's
 * ceiling allows Kenneth to touch someone, the hotter its colour runs. Auctus
 * (2-4 weeks) is the coral; alt-ego (6-12 weeks) is the cold steel. So scanning
 * the board by colour is scanning it by how fast each relationship may be worked
 * — which is the governing rule from `contacts/README.md`, made visible.
 *
 * Every value is an existing Command Bridge token. No new palette is introduced;
 * this route has to read as the same cockpit as /pipeline.
 */
export interface LaneMeta {
  label: string;
  color: string;
  /** The lane's game, from the CRM README. */
  game: string;
}

export const LANE_META: Record<string, LaneMeta> = {
  "s-and-t": {
    label: "S&T",
    color: "var(--accent)",
    game: "Be remembered when they hire",
  },
  auctus: {
    label: "Auctus",
    color: "var(--urgent)",
    game: "Earn the meeting",
  },
  "alt-ego": {
    label: "Alt. Ego",
    color: "var(--accent-2)",
    game: "Genuine peer network, not pitches",
  },
  college: {
    label: "College",
    color: "var(--ok)",
    game: "Relational base for the decade",
  },
  work: {
    label: "Work",
    color: "var(--accent-dim)",
    game: "Be the one they vouch for",
  },
  faculty: {
    label: "Faculty",
    color: "var(--accent-deep)",
    game: "They write the recommendation",
  },
  personal: {
    label: "Personal",
    color: "var(--text-dim)",
    game: "Surfaced, never scheduled",
  },
  unassigned: {
    label: "Unassigned",
    color: "var(--text-faint)",
    game: "Lane not set in frontmatter",
  },
};

export function laneMeta(lane: string): LaneMeta {
  return LANE_META[lane] ?? LANE_META.unassigned;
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

/** Priority → the status ramp. High is the signal colour, low recedes. */
export function priorityColor(priority: string): string {
  if (priority === "high") return "var(--accent)";
  if (priority === "medium") return "var(--accent-2)";
  return "var(--text-faint)";
}

/**
 * Channel label for a draft. `unspecified` is rendered as exactly that — the
 * file didn't say, and inferring a channel would be the same class of mistake
 * as inventing an email address.
 */
export const CHANNEL_LABEL: Record<string, string> = {
  linkedin: "LinkedIn",
  email: "Email",
  x: "X DM",
  dm: "DM",
  text: "Text",
  phone: "Call",
  "in-person": "In person",
  unspecified: "channel unspecified",
};
