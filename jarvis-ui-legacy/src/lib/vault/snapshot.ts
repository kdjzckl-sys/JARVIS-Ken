import "server-only";
import {
  listAreas,
  parseCadence,
  parseCompass,
  parseToday,
  vaultSyncStatus,
} from "./parse";
import { computeDrift, countInboxItems } from "./drift";
import { deriveTodayBlocks } from "./today-blocks";
import type { VaultSnapshot } from "./types";

/**
 * One read-path used by the dashboard. Parallelizes file reads.
 * Cache for the lifetime of a single request (Next 15 + RSC handles this
 * automatically via the React `cache` semantics for the request).
 */
export async function getVaultSnapshot(): Promise<VaultSnapshot> {
  const [syncStatus, compass, today, cadence, areas, drift, inboxCount] =
    await Promise.all([
      vaultSyncStatus(),
      parseCompass(),
      parseToday(),
      parseCadence(),
      listAreas(),
      computeDrift(7),
      countInboxItems(),
    ]);
  const todayBlocks = await deriveTodayBlocks(cadence);
  return {
    syncStatus,
    compass,
    today,
    cadence,
    todayBlocks,
    areas,
    drift,
    inboxCount,
  };
}
