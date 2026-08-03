import React, { useEffect, useState } from "react";
import { buildFleetSystem } from "./data/agents";
import { fetchFeed, startPolling } from "./jarvis/feed";
import { useFleetStore } from "./jarvis/fleetStore";
import { Floor } from "./ui/Floor";
import { RosterRail } from "./ui/RosterRail";
import { Inspector } from "./ui/Inspector";
import { TopBar } from "./ui/TopBar";
import { EventLog } from "./ui/EventLog";

/**
 * Boot order matters and is not negotiable:
 *
 *   1. fetch the roster            — who exists
 *   2. buildFleetSystem(roster)    — assign character indices, once
 *   3. mount the floor             — GPU buffers size themselves from (2)
 *   4. start polling               — state only, forever after
 *
 * Mounting before the roster lands would build an empty office and then have to
 * renumber every character to fill it — exactly the desync that fixed index
 * assignment exists to prevent.
 */
const App: React.FC = () => {
  const [phase, setPhase] = useState<"loading" | "ready" | "failed">("loading");
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let stopPolling: (() => void) | null = null;
    let cancelled = false;

    (async () => {
      try {
        const feed = await fetchFeed();
        if (cancelled) return;
        if (feed.agents.length === 0) {
          throw new Error("the feed returned an empty roster — is .claude/agents readable?");
        }
        buildFleetSystem(feed.agents);
        useFleetStore.getState().apply(feed);
        setPhase("ready");
        stopPolling = startPolling();
      } catch (err) {
        if (cancelled) return;
        setError(String((err as Error).message || err));
        setPhase("failed");
      }
    })();

    return () => {
      cancelled = true;
      stopPolling?.();
    };
  }, []);

  if (phase !== "ready") {
    return (
      <div className="flex h-full w-full items-center justify-center bg-zinc-950 px-6 text-center">
        {phase === "loading" ? (
          <p className="text-[13px] text-zinc-500">Reading the fleet…</p>
        ) : (
          <div className="max-w-md space-y-2">
            <p className="text-[13px] text-rose-300">Can't reach the feed.</p>
            <p className="text-[11px] leading-relaxed text-zinc-500">{error}</p>
            <p className="text-[11px] text-zinc-600">
              Start it with <code className="text-zinc-400">npm run feed</code> in{" "}
              <code className="text-zinc-400">jarvis-office/</code>.
            </p>
          </div>
        )}
      </div>
    );
  }

  return (
    <div className="flex h-full w-full flex-col overflow-hidden bg-zinc-950 font-sans text-zinc-200">
      <TopBar />
      <div className="flex min-h-0 flex-1">
        <RosterRail />
        <div className="flex min-h-0 min-w-0 flex-1 flex-col">
          <Floor />
          <EventLog />
        </div>
        <Inspector />
      </div>
    </div>
  );
};

export default App;
