import { type Db, withUser } from "../db/client";
import type { PushSender } from "../push/sender";
import { FIXTURE_USER, FixtureConnector, devAccountSnapshot } from "./fixture";
import { GoogleConnector } from "./google";
import type { Connector, ConnectorUser } from "./types";

// Which connector reads a user, decided per user and per pass:
//   * an ACTIVE Google connection        -> GoogleConnector (their own Gmail + Calendar, read-only)
//   * the dev fixture user (no Google)   -> FixtureConnector (an invented inbox on example.com)
//   * anyone else, including a connection that needs re-consent or is in error -> nobody reads them.
// A user is never read through someone else's connection, and a real account never gets fixture
// data: example.com is reserved (RFC 2606), so no Google account can be the fixture user.

export interface ResolverDeps {
  db: Db;
  env: NodeJS.ProcessEnv;
  fetch: typeof fetch;
  push: PushSender | null;
}

export async function connectorForUser(deps: ResolverDeps, user: ConnectorUser): Promise<Connector | null> {
  const r = await withUser(deps.db, user.id, async (tx) => {
    const conn = await tx.query<{ status: string }>("select status from keel.google_connections where user_id = $1", [user.id]);
    const u = await tx.query<{ email: string; google_sub: string | null }>("select email, google_sub from keel.users where id = $1", [user.id]);
    return { status: conn.rows[0]?.status ?? null, email: u.rows[0]?.email ?? null, googleSub: u.rows[0]?.google_sub ?? null };
  });
  if (r.status === "active") return new GoogleConnector({ db: deps.db, env: deps.env, fetch: deps.fetch, push: deps.push });
  if (r.status === null && r.googleSub === null && r.email === FIXTURE_USER.email) return new FixtureConnector(devAccountSnapshot);
  return null;
}
