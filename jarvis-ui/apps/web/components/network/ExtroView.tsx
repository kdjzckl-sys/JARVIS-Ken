"use client";

import { useMemo } from "react";
import type { NetworkSnapshot } from "@/lib/network";
import { CadenceRail, contactTracks } from "./CadenceRail";
import { LanesPanel } from "./LanesPanel";
import { Panel } from "./Primitives";

/**
 * THE EXTRO DESK — Kenneth's 1:1 relationship layer, read as sequencing first
 * and as a roster second.
 *
 * The rail leads because the governing rule of this desk is spacing, not count:
 * S&T every 4-8 weeks and never faster, Auctus every 2-4. A lane whose marks
 * bunch is a campaign Kenneth is about to burn; a lane that spreads is a network
 * he is actually building. The lane roster below answers the follow-up question —
 * who, specifically — once the rail has shown him where to look.
 */
export function ExtroView({
  snapshot,
  onOpen,
}: {
  snapshot: NetworkSnapshot;
  onOpen: (slug: string) => void;
}) {
  const tracks = useMemo(
    () => contactTracks(snapshot.contacts, snapshot.today),
    [snapshot.contacts, snapshot.today],
  );

  const dated = tracks.reduce((n, t) => n + t.marks.length, 0);
  const undated = snapshot.contacts.length - dated;

  return (
    <div className="space-y-3">
      <Panel
        title="Cadence"
        count={`${dated} dated`}
        rule="one track per lane · the ceiling is the rule, never touch faster than the lane allows"
        right={
          undated > 0 ? (
            <span className="text-[10px] text-[var(--text-faint)]">
              {undated} contact{undated > 1 ? "s" : ""} with no touch date — off the rail, in the
              lanes below
            </span>
          ) : null
        }
      >
        <CadenceRail
          tracks={tracks}
          onOpen={onOpen}
          emptyNote="No contact carries a next_touch or planned_first_touch date, so there is no sequence to plot yet. extro sets those on its next pass."
        />
      </Panel>

      <LanesPanel lanes={snapshot.lanes} alumni={snapshot.alumni} onOpen={onOpen} />
    </div>
  );
}
