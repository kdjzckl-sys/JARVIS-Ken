import { monthlyBudgetUsd, sendEnabled } from "./config";
import { FixtureConnector } from "./connectors/fixture";
import { getDb } from "./db";
import { providerFromEnv } from "./model";
import { PushSender, webPushTransportFromEnv } from "./push/sender";
import { getExecutor } from "./send/fake";
import type { SendDeps } from "./send/executor";
import type { ExecutorName } from "./types";
import type { WorkerDeps } from "./worker/pass";

// Production wiring from env. Tests build their own deps and never come through here.

export async function workerDepsFromEnv(opts: { deadlineAt?: number } = {}): Promise<WorkerDeps> {
  return {
    db: await getDb(),
    provider: providerFromEnv(),
    // Phase 1: the fixture is the only connector that exists.
    connector: new FixtureConnector(),
    push: new PushSender(await webPushTransportFromEnv()),
    now: () => new Date(),
    defaultBudgetUsd: monthlyBudgetUsd(),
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
