import type { ContactView, NetworkSnapshot } from "@/lib/network";
import type { AlumniRow, Draft } from "@/lib/network-parse.mjs";
import { nameKey, priorityRank } from "./lane";

/**
 * THE WORKLIST — the board's one ordered answer to "who do I contact right now".
 *
 * The old board asked this question across three competing panels (Both desks
 * live / Due now / Awaiting decision), so a contact who was overdue AND had a
 * draft waiting appeared twice, in two different visual languages, with no
 * statement of which one to act on. Here every contact resolves to at most one
 * row, and the row IS the action:
 *
 *   - has an undecided draft  -> one row per draft. The action is a verdict.
 *   - due with no draft       -> one row. The action is that extro owes a draft,
 *                                or Kenneth writes one himself.
 *
 * A contact that is neither is not work and does not appear. That is the whole
 * filter, and it is why this list can be worked to zero.
 */

export type WorkKind = "draft" | "due";

export interface WorkItem {
  /** Stable across polls: `<slug>:<index>` for a draft, `<slug>:-` for a due row. */
  id: string;
  kind: WorkKind;
  contact: ContactView;
  /** Present only on `kind: "draft"`. */
  draft: Draft | null;
  draftIndex: number;
  /** Days until the touch date. Negative = late. Null when no date is set. */
  days: number | null;
  /** Late, or past the lane ceiling with nothing ever logged. */
  late: boolean;
  /** The pirate fund ask is drafted or sent AND the 1:1 touch is close. */
  collision: AlumniRow | null;
}

/** Inside this window a 1:1 touch is close enough to collide with a fund ask. */
export const COLLISION_WINDOW_DAYS = 21;

/**
 * Ordering. Lateness first, because a passed touch date is the only thing on
 * this board that gets worse by being ignored. Then priority, then name so the
 * list does not reshuffle under Kenneth between polls.
 */
function rank(a: WorkItem, b: WorkItem): number {
  const aLate = a.days !== null && a.days < 0 ? -a.days : a.late ? 1 : 0;
  const bLate = b.days !== null && b.days < 0 ? -b.days : b.late ? 1 : 0;
  if (aLate !== bLate) return bLate - aLate;
  const aDue = a.days ?? 9999;
  const bDue = b.days ?? 9999;
  if (aDue !== bDue) return aDue - bDue;
  const p = priorityRank(a.contact.priority) - priorityRank(b.contact.priority);
  if (p !== 0) return p;
  return a.contact.name.localeCompare(b.contact.name);
}

export function buildWorklist(snapshot: NetworkSnapshot): WorkItem[] {
  const alumniByName = new Map(snapshot.alumni.map((a) => [nameKey(a.name), a]));
  const items: WorkItem[] = [];

  // Both lanes. A fund invitation awaiting a verdict is the same kind of work as
  // a contact draft, and it is gated by the same `researchRefusal` — so it
  // belongs in the same queue rather than in a second list with its own rules.
  for (const c of [...snapshot.contacts, ...snapshot.fundTargets]) {
    const days = c.due.target ? c.due.daysToTarget : null;

    // CRM-SPEC constraint 6: one person, two asks. A collision is only real when
    // the fund ask is ARMED (drafted or sent) and the 1:1 touch is close — those
    // are the two that go out together by accident. Anything looser would flag
    // four people permanently and the flag would stop meaning anything.
    let collision: AlumniRow | null = null;
    if (c.pirateOverlap) {
      const row = alumniByName.get(nameKey(c.name));
      const armed = row ? row.status === "drafted" || row.status === "sent" : false;
      if (row && armed && days !== null && days <= COLLISION_WINDOW_DAYS) collision = row;
    }

    const base = { contact: c, days, late: c.due.due, collision };

    if (c.undecidedDrafts.length > 0) {
      for (const idx of c.undecidedDrafts) {
        const draft = c.drafts.find((d) => d.index === idx) ?? null;
        if (!draft) continue;
        items.push({ ...base, id: `${c.slug}:${idx}`, kind: "draft", draft, draftIndex: idx });
      }
      continue;
    }
    if (c.due.due) {
      items.push({ ...base, id: `${c.slug}:-`, kind: "due", draft: null, draftIndex: -1 });
    }
  }

  return items.sort(rank);
}

/** Counts for the desk switch and the worklist head. Derived, never stored. */
export function worklistCounts(items: WorkItem[]) {
  return {
    total: items.length,
    late: items.filter((i) => i.days !== null && i.days < 0).length,
    // Drafts extro must rewrite before they can go out at all.
    blocked: items.filter((i) => i.draft !== null && !i.draft.quality.ok).length,
    ready: items.filter((i) => i.draft !== null && i.draft.quality.ok && i.contact.canApprove)
      .length,
    collisions: items.filter((i) => i.collision !== null).length,
  };
}
