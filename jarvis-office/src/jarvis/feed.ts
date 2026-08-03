/**
 * Polls the feed server. Two jobs, deliberately separate:
 *
 *   fetchRoster()  once, before the scene is built — the cast can't change
 *                  mid-session without renumbering GPU slots.
 *   startPolling() forever after — state only.
 */

import { useFleetStore } from "./fleetStore";
import type { OfficeFeed } from "./types";

const ENDPOINT = "/api/office";
/** Fast enough that a dispatch shows up while you're still looking at it. */
const POLL_MS = 3000;

export async function fetchFeed(signal?: AbortSignal): Promise<OfficeFeed> {
  const res = await fetch(ENDPOINT, { signal, cache: "no-store" });
  if (!res.ok) throw new Error(`feed responded ${res.status}`);
  return (await res.json()) as OfficeFeed;
}

/**
 * Poll until stopped. Failures are surfaced, not thrown — the feed server
 * restarting shouldn't tear down the scene, and the last known state staying
 * on screen (marked stale) beats an empty office.
 */
export function startPolling(): () => void {
  const controller = new AbortController();
  let timer: ReturnType<typeof setTimeout> | null = null;
  let stopped = false;

  const tick = async () => {
    try {
      useFleetStore.getState().apply(await fetchFeed(controller.signal));
    } catch (err) {
      if (!stopped) useFleetStore.getState().fail(String((err as Error).message || err));
    }
    if (!stopped) timer = setTimeout(tick, POLL_MS);
  };

  void tick();

  return () => {
    stopped = true;
    controller.abort();
    if (timer) clearTimeout(timer);
  };
}
