import path from "node:path";
import { createSession } from "@/lib/auth/session";
import { FixtureConnector } from "@/lib/connectors/fixture";
import { fingerprintKey } from "@/lib/crypto/tokens";
import type { Connector, ConnectorSnapshot, ConnectorUser } from "@/lib/connectors/types";
import { type Db, openPglite, withService, withUser } from "@/lib/db/client";
import { migrate } from "@/lib/db/migrate";
import type { ModelProvider } from "@/lib/model/types";
import { StubProvider } from "@/lib/model/stub";
import { type PushTransport, PushSender, type StoredSubscription } from "@/lib/push/sender";
import type { WorkerDeps } from "@/lib/worker/pass";
import type { Draft } from "@/lib/types";

/** Thursday 2026-10-29, 07:40 in New York (EDT, UTC-4). Before 09:00 on a weekday, so the
 * calendar fixture lands on the same day. */
export const T0 = new Date("2026-10-29T11:40:00.000Z");

/** The profile fingerprint key every test pass runs under (key A); tests of key change derive their own. */
export const TEST_FINGERPRINT_KEY = fingerprintKey("t".repeat(64));

export async function freshDb(): Promise<Db> {
  const db = await openPglite();
  await migrate(db, path.join(process.cwd(), "supabase", "migrations"));
  return db;
}

export interface TestUser {
  userId: string;
  sessionId: string;
  token: string;
}

export async function makeUser(db: Db, email: string, displayName = "Rae Calder"): Promise<TestUser> {
  const r = await withService(db, (tx) =>
    tx.query<{ id: string }>("insert into keel.users (email, display_name, timezone) values ($1, $2, 'America/New_York') returning id", [
      email,
      displayName,
    ]),
  );
  const userId = r.rows[0]!.id;
  const s = await createSession(db, userId, "vitest");
  return { userId, sessionId: s.sessionId, token: s.token };
}

export async function newSession(db: Db, userId: string): Promise<string> {
  return (await createSession(db, userId, "vitest-2")).sessionId;
}

let seq = 0;

/**
 * Insert one inbox item + one pending reply decision for the user, directly (no worker).
 * `source` is the inbox item's provenance (default 'fixture', the only one the fake executor may run).
 */
export async function seedDecision(
  db: Db,
  userId: string,
  body = "Hi Ines,\n\nHere is the data room.\n\nRae",
  opts: { source?: "fixture" | "gmail" | "gcal" } = {},
): Promise<string> {
  seq++;
  const draft: Draft = {
    kind: "reply",
    to: [{ email: "ines.halvorsen@example.com", name: "Ines Halvorsen" }],
    subject: "Re: Next steps",
    body,
    inReplyTo: `thr-${seq}`,
  };
  return withUser(db, userId, async (tx) => {
    const item = await tx.query<{ id: string }>(
      `insert into keel.inbox_items (user_id, source, external_id, kind, occurred_at, counterpart_addr, subject, body_text)
       values ($1, $3, $2, 'email_in', now(), 'ines.halvorsen@example.com', 'Next steps', 'Can you send the data room?') returning id`,
      [userId, `seed-${seq}`, opts.source ?? "fixture"],
    );
    const d = await tx.query<{ id: string }>(
      `insert into keel.decisions (user_id, inbox_item_id, kind, title, who, why, context, draft, model)
       values ($1, $2, 'reply', 'Reply to Ines', 'Ines Halvorsen', 'She asked.', '{"excerpt":null,"occurredAt":"2026-10-29T11:40:00.000Z","suspicious":false}'::jsonb, $3::jsonb, 'stub:stub-draft-1')
       returning id`,
      [userId, item.rows[0]!.id, JSON.stringify(draft)],
    );
    return d.rows[0]!.id;
  });
}

export class RecordingTransport implements PushTransport {
  readonly sent: Array<{ endpoint: string; payload: string }> = [];
  async send(sub: StoredSubscription, payload: string): Promise<number> {
    this.sent.push({ endpoint: sub.endpoint, payload });
    return 201;
  }
}

export const TEST_PUSH_ENDPOINT = "https://fcm.googleapis.com/fcm/send/test-endpoint-1";

export async function subscribePush(db: Db, userId: string, endpoint = TEST_PUSH_ENDPOINT): Promise<void> {
  await withUser(db, userId, (tx) =>
    tx.query("insert into keel.push_subscriptions (user_id, endpoint, p256dh, auth) values ($1, $2, $3, $4)", [
      userId,
      endpoint,
      "B".repeat(87),
      "A".repeat(22),
    ]),
  );
}

export function workerDeps(
  db: Db,
  opts: {
    provider?: ModelProvider;
    snapshot?: (user: ConnectorUser, now: Date) => ConnectorSnapshot;
    now?: () => Date;
    budgetUsd?: number;
    transport?: PushTransport;
    connector?: Connector;
  } = {},
): WorkerDeps & { transport: PushTransport } {
  const transport = opts.transport ?? new RecordingTransport();
  const connector = opts.connector ?? new FixtureConnector(opts.snapshot);
  return {
    db,
    provider: opts.provider ?? new StubProvider(),
    connectorFor: async () => connector,
    push: new PushSender(transport),
    fingerprintKey: TEST_FINGERPRINT_KEY,
    now: opts.now ?? (() => T0),
    defaultBudgetUsd: opts.budgetUsd ?? 25,
    transport,
  };
}

export async function count(db: Db, sql: string, params: unknown[] = []): Promise<number> {
  const r = await withService(db, (tx) => tx.query<{ n: number }>(sql, params));
  return Number(r.rows[0]?.n ?? 0);
}
