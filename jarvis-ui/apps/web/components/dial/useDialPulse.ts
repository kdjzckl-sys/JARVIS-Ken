"use client";

/**
 * The shared heartbeat for both dial surfaces.
 *
 * `/api/dial/stages` is a few hundred bytes carrying everything both screens
 * need to stay current: per-stage counts, the calling window, today's logged
 * tally, and a `revision` token that moves only when deals.json / log.csv / the
 * enrichment sidecar actually change.
 *
 * Before this hook the two screens polled DIFFERENT things on DIFFERENT clocks —
 * the desk re-checked only the calling window once a minute, the phone polled
 * stages every five seconds. So for up to a minute the desk could believe it was
 * still inside the calling window after the phone had already blocked dialing,
 * and the desk never saw stage counts at all. Same endpoint, same interval, same
 * answer on both screens.
 *
 * Polling rather than a stream on purpose: the phone sleeps in a pocket, loses
 * the tailnet in an elevator, and comes back. A poll recovers from all of that
 * by itself; a dropped EventSource needs reconnect logic to do the same job.
 */
import { useEffect, useRef, useState } from "react";

export interface WindowState {
  hour: number;
  minute: number;
  callable: boolean;
  polite: boolean;
  reason: string;
}

export interface StageCount {
  key: string;
  label: string;
  /** False from `replied` on: reachable and worth calling back, but not cold. */
  cold: boolean;
  /** How many can be DIALED — and exactly what tapping this chip opens. */
  count: number;
  /** The board's column count for the same stage — the pipeline number. */
  total: number;
}

/** Today's calls, counted from the append-only log — identical on every device. */
export interface CallTally {
  dials: number;
  connects: number;
  meetings: number;
  byDisposition: Record<string, number>;
  date: string;
}

/**
 * The pipeline's own headline metrics, computed server-side by the same
 * function `/pipeline` uses (lib/pipelineStats.mjs).
 *
 * These describe the WHOLE BOOK — `open` counts leads with no phone, leads at
 * every stage, leads the dial queue excludes on purpose. `dialable` below is
 * the work order. Anything rendering both must label them apart.
 */
export interface PipelineStats {
  open: number;
  hot: number;
  warm: number;
  overdue: number;
  dueToday: number;
  flagged: number;
  pipelineAcv: number;
  total: number;
}

export interface DialPulse {
  stages: StageCount[];
  window: WindowState | null;
  today: CallTally | null;
  stats: PipelineStats | null;
  /** Cold work order, dialable now. */
  dialable: number;
  /** Cold work order as the BOARD counts it — the pipeline-side number. */
  coldTotal: number;
  total: number;
}

const EMPTY: DialPulse = {
  stages: [],
  window: null,
  today: null,
  stats: null,
  dialable: 0,
  coldTotal: 0,
  total: 0,
};

/**
 * @param onRevisionChange fired when the underlying stores actually change, so
 *   the caller can re-fetch its own expensive queue. Never fired on the first
 *   tick — the initial load already holds current data, and refetching there
 *   would double every page open.
 */
export function useDialPulse(onRevisionChange?: () => void) {
  const [pulse, setPulse] = useState<DialPulse>(EMPTY);
  const revisionRef = useRef<string>("");
  // Held in a ref so a changing callback identity never tears down the timer and
  // restarts the poll clock from zero.
  const cbRef = useRef(onRevisionChange);
  cbRef.current = onRevisionChange;

  useEffect(() => {
    let alive = true;
    const tick = async () => {
      try {
        const res = await fetch("/api/dial/stages", { cache: "no-store" });
        const data = await res.json();
        if (!alive || !data.ok) return;
        setPulse({
          stages: (data.stages ?? []) as StageCount[],
          window: (data.window ?? null) as WindowState | null,
          today: (data.today ?? null) as CallTally | null,
          stats: (data.stats ?? null) as PipelineStats | null,
          dialable: Number(data.dialable ?? 0),
          coldTotal: Number(data.coldTotal ?? 0),
          total: Number(data.total ?? 0),
        });
        const rev = String(data.revision || "");
        if (revisionRef.current && rev !== revisionRef.current) cbRef.current?.();
        revisionRef.current = rev;
      } catch {
        /* a dropped poll leaves the last known values on screen */
      }
    };
    void tick();
    const t = setInterval(tick, 5_000);
    return () => {
      alive = false;
      clearInterval(t);
    };
  }, []);

  return pulse;
}
