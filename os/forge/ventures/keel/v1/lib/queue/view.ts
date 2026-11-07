import { devToolsEnabled, sendEnabled, userMonthlyBudgetUsd } from "../config";
import { getDb } from "../db";
import { wiredExecutorName } from "../runtime";
import type { QueueView } from "../types";
import { listQueue } from "./repo";

/**
 * The signed-in user's queue, exactly as GET /api/queue returns it. The console page renders it into
 * its first HTML response (so the phone paints the queue without a second round trip: KP-08), and the
 * API route serves the same object. Both answers are private, no-store; the service worker caches
 * neither (public/sw.js: navigations and /api/* are network only).
 */
export async function queueViewFor(userId: string, now: Date = new Date()): Promise<QueueView> {
  return listQueue(await getDb(), userId, {
    now,
    sendEnabled: sendEnabled(),
    executor: wiredExecutorName(),
    devTools: devToolsEnabled(),
    defaultBudgetUsd: userMonthlyBudgetUsd(),
  });
}
