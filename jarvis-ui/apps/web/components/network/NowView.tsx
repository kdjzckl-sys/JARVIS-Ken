"use client";

import type { NetworkSnapshot } from "@/lib/network";
import type { DecisionValue } from "@/lib/network-parse.mjs";
import { AwaitingPanel } from "./AwaitingPanel";
import { DueNowPanel } from "./DueNowPanel";
import { OverlapPanel } from "./OverlapPanel";
import { EmptyState, Panel } from "./Primitives";

/**
 * THE NOW DESK — everything actionable today, from both lanes, in the order it
 * has to be handled.
 *
 * The overlap panel sits first when it has anything to say, because it is a
 * constraint on what Kenneth is allowed to do next: reading it after approving a
 * draft is reading it too late. Then what is due, because a touch date that has
 * passed is the only thing on this board that gets worse by being ignored. Then
 * what needs a verdict — queued work, not late work.
 */
export function NowView({
  snapshot,
  onOpen,
  onDecide,
  pending,
}: {
  snapshot: NetworkSnapshot;
  onOpen: (slug: string) => void;
  onDecide: (slug: string, draftIndex: number, decision: DecisionValue, note: string) => void;
  pending: string | null;
}) {
  const quiet = snapshot.dueNow.length === 0 && snapshot.awaiting.length === 0;

  return (
    <div className="space-y-3">
      {quiet && (
        <Panel
          title="Clear"
          rule={`nothing is due and nothing is waiting on a verdict · ${snapshot.today}`}
        >
          <EmptyState headline="Both lanes are inside their cadence ceilings and every parsed draft has a decision. Work the desks instead — extro for who is drifting toward a ceiling, pirate for the event date blocking the fund pipeline." />
        </Panel>
      )}

      <OverlapPanel
        contacts={snapshot.contacts}
        alumni={snapshot.alumni}
        today={snapshot.today}
        onOpen={onOpen}
      />

      <DueNowPanel contacts={snapshot.dueNow} today={snapshot.today} onOpen={onOpen} />
      <AwaitingPanel items={snapshot.awaiting} onDecide={onDecide} pending={pending} />
    </div>
  );
}
