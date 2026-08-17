import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { slugFromFilename } from "./network-parse.mjs";
import {
  boardSplit,
  coverageGaps,
  parseApplyQueue,
  parseHunterRun,
  parseRole,
  referralIndex,
  type ApplyQueue,
  type ContactHaystack,
  type CoverageGap,
  type HunterRun,
  type ReferralHit,
  type Role,
} from "./career-parse.mjs";

/**
 * Server-side reader for hunter's career board (`areas/career/`).
 *
 * READ-ONLY, WITHOUT EXCEPTION — and unlike `network.ts`, which owns two files,
 * this module owns none. hunter rewrites `roles/*.md`, `apply-queue.md` and
 * `hunter/state.md` on every pass; there is no decision this surface records and
 * no queue it appends to, so there is nothing here to write.
 *
 * That asymmetry is deliberate rather than unfinished. The one action a career
 * board could offer is "submit" — and ROLE-SPEC's first hard rule is that
 * nothing is ever submitted by an agent, because an application is a claim made
 * under Kenneth's name. A write path here would be a path toward the one thing
 * the spec forbids, so the module does not have one.
 */

const REL = {
  rolesDir: "areas/career/roles",
  applyQueue: "areas/career/apply-queue.md",
  hunterState: "areas/career/hunter/state.md",
} as const;

function abs(rel: string): string {
  return path.join(getVaultPath(), rel);
}

async function readTextOrEmpty(rel: string): Promise<string> {
  try {
    return await fs.readFile(abs(rel), "utf8");
  } catch {
    return "";
  }
}

export interface CareerView {
  /** Every role file, newest-sourced first within status order. */
  roles: Role[];
  /** `open` + `unverified` — what Kenneth could act on today. */
  live: Role[];
  /** Counts by status, from the files. */
  split: Record<string, number>;
  queue: ApplyQueue;
  run: HunterRun;
  /** Contact slug → the roles hunter named them on. The extro desk reads this. */
  referrals: Record<string, ReferralHit[]>;
  /** Live packet-eligible employers with no door into them. */
  gaps: CoverageGap[];
  /** True when at least one live role has a real (unbarred) referral path. */
  anyLivePath: boolean;
  /** Hard errors. Surfaced, never swallowed. */
  errors: string[];
}

export function emptyCareer(): CareerView {
  return {
    roles: [],
    live: [],
    split: {},
    queue: {
      owner: "",
      updated: "",
      cap: 5,
      items: [],
      reportedLiveItems: null,
      mismatch: false,
      overCap: false,
    },
    run: {
      lastRun: null,
      lastEntryDate: "",
      packetsToday: 0,
      reportedPacketCount: null,
      ranToday: false,
    },
    referrals: {},
    gaps: [],
    anyLivePath: false,
    errors: [],
  };
}

/** Status order for the board: what needs attention, then what is parked. */
const STATUS_RANK: Record<string, number> = {
  open: 0,
  unverified: 1,
  interviewing: 2,
  applied: 3,
  watch: 4,
  closed: 5,
  killed: 6,
};

function statusRank(s: string): number {
  return STATUS_RANK[s] ?? 4;
}

async function readRoles(today: string): Promise<{ roles: Role[]; errors: string[] }> {
  const dir = abs(REL.rolesDir);
  const errors: string[] = [];
  let names: string[];
  try {
    names = await fs.readdir(dir);
  } catch {
    // An absent directory is an absent board, not an error. hunter creates it on
    // its first pass.
    return { roles: [], errors };
  }
  const roles: Role[] = [];
  for (const name of names.sort()) {
    if (!name.toLowerCase().endsWith(".md")) continue;
    const slug = slugFromFilename(name);
    if (!slug) continue;
    let text: string;
    try {
      text = await fs.readFile(path.join(dir, name), "utf8");
    } catch {
      errors.push(`could not read areas/career/roles/${name}`);
      continue;
    }
    roles.push(parseRole(slug, text, today));
  }
  return { roles, errors };
}

/**
 * Build the career read model.
 *
 * `haystacks` is the raw text of every contact file — passed in rather than
 * re-read, because `readNetwork` has already read all 85 of them and the board
 * polls every 20 seconds. It is the same input hunter greps, deliberately: if
 * the board answered "do I know anyone at Quadrillion?" from parsed fields while
 * the brief answered it from full file text, the two would eventually disagree
 * and Kenneth would have no way to tell which was right.
 */
export async function readCareer(
  today: string,
  haystacks: ContactHaystack[],
): Promise<CareerView> {
  const [{ roles, errors }, queueText, stateText] = await Promise.all([
    readRoles(today),
    readTextOrEmpty(REL.applyQueue),
    readTextOrEmpty(REL.hunterState),
  ]);

  roles.sort((a, b) => {
    const s = statusRank(a.status) - statusRank(b.status);
    if (s !== 0) return s;
    // Within a status: clocked before rolling, soonest first, then score.
    const ad = a.daysToClose ?? 9999;
    const bd = b.daysToClose ?? 9999;
    if (ad !== bd) return ad - bd;
    return (b.score ?? 0) - (a.score ?? 0);
  });

  const live = roles.filter((r) => r.live);

  return {
    roles,
    live,
    split: boardSplit(roles),
    queue: parseApplyQueue(queueText, today),
    run: parseHunterRun(stateText, today),
    referrals: referralIndex(roles),
    gaps: coverageGaps(roles, haystacks, today),
    anyLivePath: live.some((r) => r.referralContacts.some((c) => !c.barred)),
    errors,
  };
}
