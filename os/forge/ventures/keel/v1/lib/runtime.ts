import { monthlyBudgetUsd, sendEnabled, userMonthlyBudgetUsd } from "./config";
import { connectorForUser } from "./connectors/resolve";
import { fingerprintKeyFromEnv } from "./crypto/tokens";
import { getDb } from "./db";
import { providerFromEnv } from "./model";
import { PushSender, webPushTransportFromEnv } from "./push/sender";
import { getExecutor } from "./send/fake";
import type { SendDeps } from "./send/executor";
import type { ExecutorName } from "./types";
import type { WorkerDeps } from "./worker/pass";

// Production wiring from env. Tests build their own deps and never come through here.

export async function workerDepsFromEnv(opts: { deadlineAt?: number } = {}): Promise<WorkerDeps> {
  const db = await getDb();
  const push = new PushSender(await webPushTransportFromEnv());
  return {
    db,
    provider: providerFromEnv(),
    // Per user: an active Google connection reads their own Gmail + Calendar; the dev fixture user
    // reads the fixture; nobody else is read (lib/connectors/resolve.ts).
    connectorFor: (user) => connectorForUser({ db, env: process.env, fetch, push }, user),
    push,
    // Fails closed: no fingerprint secret, no worker (lib/crypto/tokens.ts). The cron route still
    // runs the purge-only sweep in that case (ultron R-2).
    fingerprintKey: fingerprintKeyFromEnv(process.env),
    now: () => new Date(),
    defaultBudgetUsd: userMonthlyBudgetUsd(),
    globalBudgetUsd: monthlyBudgetUsd(),
    ...(opts.deadlineAt !== undefined ? { deadlineAt: opts.deadlineAt } : {}),
  };
}

export async function sendDepsFromEnv(): Promise<SendDeps> {
  return { db: await getDb(), executor: getExecutor(), sendEnabled: () => sendEnabled() };
}

/** The name of the executor wired on this server, for the console's copy (ultron P2-5). */
export function wiredExecutorName(): ExecutorName {
  return getExecutor().name;
}
