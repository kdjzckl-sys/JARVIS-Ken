"use client";

import type { NetworkSnapshot } from "@/lib/network";
import { AlumniPanel } from "./AlumniPanel";
import { EventsPanel } from "./EventsPanel";
import { FunnelPanel } from "./FunnelPanel";

/**
 * THE PIRATE DESK — the Hall Street Fund's institutional ask.
 *
 * Ordered by what is actually blocking, not by what is largest. The event roster
 * comes first because it is the constraint every row below inherits: an
 * invitation with no date to invite anyone to is a worse ask no matter how good
 * the roster is. Then where the pipeline is dammed. Then the roster itself.
 *
 * Deliberately NOT a mirror of the extro desk. extro runs many relationships on
 * many clocks and gets a time rail; pirate runs one ask through a funnel gated
 * on conditions, and gets a funnel. Same board, different instruments, because
 * the two desks are different shapes of problem.
 */
export function PirateView({ snapshot }: { snapshot: NetworkSnapshot }) {
  return (
    <div className="space-y-3">
      <EventsPanel events={snapshot.events} />
      <FunnelPanel alumni={snapshot.alumni} />
      <AlumniPanel alumni={snapshot.alumni} unverified={snapshot.unverified} />
    </div>
  );
}
