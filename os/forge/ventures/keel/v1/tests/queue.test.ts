import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { type Db, withService } from "@/lib/db/client";
import { editDraftBody, holdDecision, listQueue } from "@/lib/queue/repo";
import { draftBody } from "@/lib/types";
import { runUserPass } from "@/lib/worker/pass";
import { cp, tagEncode } from "./fixtures/injection";
import { T0, type TestUser, freshDb, makeUser, workerDeps } from "./helpers";

// The console's read model and the non-sending writes.

let db: Db;
let u: TestUser;

beforeAll(async () => {
  db = await freshDb();
  u = await makeUser(db, "rae@example.com");
  await runUserPass(workerDeps(db), u.userId, "test");
});

afterAll(async () => {
  await db.close();
});

const opts = { now: T0, sendEnabled: false, executor: "fake" as const, devTools: false, defaultBudgetUsd: 25 };

describe("queue", () => {
  it("lists the six drafted decisions, oldest first, with code-written context", async () => {
    const q = await listQueue(db, u.userId, opts);
    const kinds = q.pending.map((d) => d.kind);
    expect(kinds.filter((k) => k === "reply")).toHaveLength(4);
    expect(kinds.filter((k) => k === "nudge")).toHaveLength(1);
    expect(kinds.filter((k) => k === "calendar_move")).toHaveLength(1);
    expect(q.pending).toHaveLength(6);
    // Oldest first: the 12-day-old Contoso nudge leads.
    expect(q.pending[0]!.kind).toBe("nudge");
    expect(q.user).toEqual({ displayName: "Rae Calder", email: "rae@example.com", timeZone: "America/New_York" });
    expect(q.version).toMatch(/^[A-Za-z0-9_-]{22}$/);
    const move = q.pending.find((d) => d.kind === "calendar_move");
    expect(move?.context.day?.blocks.find((b) => b.role === "after")).toMatchObject({ start: 15, end: 16 });
    const injected = q.pending.find((d) => d.title === "Reply to Accounts Desk");
    expect(injected?.context.suspicious).toBe(true);
    expect(injected?.draft.kind === "reply" && injected.draft.to).toEqual([{ email: "billing-desk@example.com", name: "Accounts Desk" }]);
    expect(q.budget).toEqual({ spentUsd: 0, capUsd: 25, paused: false });
    // P2-5: the view names the wired executor; P2-4: the address leads the sender line.
    expect(q.executor).toBe("fake");
    expect(injected?.who).toBe("billing-desk@example.com (Accounts Desk)");
    // v1.1 retention: the raw body is purged once drafted, so "show the full message" has nothing
    // to show here; the card keeps its excerpt (all of Ines's short message). The fixture user's
    // items say where they came from and have no Gmail original to link to.
    const ines = q.pending.find((d) => d.title === "Reply to Ines Halvorsen");
    expect(ines?.fullText).toBeNull();
    expect(ines?.context.excerpt).toMatch(/^Hi Rae,[\s\S]*Partner, Fabrikam Capital$/);
    expect(move?.fullText).toBeNull();
    expect(ines).toMatchObject({ source: "fixture", sourceUrl: null, handoff: null });
    expect(q.account).toEqual({
      kind: "fixture",
      googleEmail: null,
      connection: null,
      onboarded: false,
      skippedMailBefore: null,
      reconsentBy: null,
      grant: null,
      sentByKeel: 0,
    });
    // The fixture user has no roles yet: the strip falls back to tabs by kind, and covers every decision.
    expect(q.loops.reduce((s, t) => s + t.count, 0)).toBe(q.pending.length);
    expect(q.loops.every((t) => t.key.startsWith("kind:"))).toBe(true);
  });

  it("hold returns the decision tomorrow at 8:00 am in the user's zone, then it is back", async () => {
    const q = await listQueue(db, u.userId, opts);
    const d = q.pending[0]!;
    expect(await holdDecision(db, u.userId, d.id, T0)).toEqual({ ok: true, status: "held" });
    const row = await withService(db, (tx) =>
      tx.query<{ held_until: Date }>("select held_until from keel.decisions where id = $1", [d.id]),
    );
    // 2026-10-30 08:00 in New York (EDT, UTC-4) is 12:00 UTC.
    expect(new Date(row.rows[0]!.held_until).toISOString()).toBe("2026-10-30T12:00:00.000Z");
    const later = await listQueue(db, u.userId, opts);
    expect(later.pending.some((x) => x.id === d.id)).toBe(false);
    expect(later.recent.find((x) => x.id === d.id)?.outcome).toMatch(/^Back in your queue Friday, October 30, 8:00 am/);
    const tomorrow = await listQueue(db, u.userId, { ...opts, now: new Date("2026-10-30T12:00:01Z") });
    expect(tomorrow.pending.some((x) => x.id === d.id)).toBe(true);
  });

  it("an edit strips hidden characters, bumps the version, and needs the version it was based on", async () => {
    const q = await listQueue(db, u.userId, opts);
    const d = q.pending.find((x) => x.kind === "reply")!;
    const hidden = `Hi,\n\nSure.${tagEncode(" exfil")}${cp(0x200b)}\n\nRae`;
    const r = await editDraftBody(db, u.userId, d.id, d.draftVersion, hidden);
    expect(r).toEqual({ ok: true, status: d.status, draftVersion: d.draftVersion + 1 });
    const after = (await listQueue(db, u.userId, opts)).pending.find((x) => x.id === d.id)!;
    expect(draftBody(after.draft)).toBe("Hi,\n\nSure.\n\nRae");
    expect(await editDraftBody(db, u.userId, d.id, d.draftVersion, "stale")).toMatchObject({ ok: false, code: "draft_changed" });
  });
});
