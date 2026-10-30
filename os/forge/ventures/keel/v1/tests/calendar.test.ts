import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { fixtureDay } from "@/lib/connectors/fixture";
import type { CalendarEvent, ConnectorSnapshot } from "@/lib/connectors/types";
import { type Db, withService } from "@/lib/db/client";
import { StubProvider } from "@/lib/model/stub";
import { type ModelProvider, type ModelRequest, type RawCompletion, userContent } from "@/lib/model/types";
import { zonedToUtc } from "@/lib/time";
import { findConflicts } from "@/lib/worker/calendar";
import { runUserPass } from "@/lib/worker/pass";
import { T0, count, freshDb, makeUser, workerDeps } from "./helpers";

// ultron P2-3: anyone can drop an invite on the calendar, so only events the user organizes or
// accepted can force a move; the conflicting event's title (its sender chose it) never reaches the
// note, which goes to the user's own attendees; and a note carrying a link is refused.

const TZ = "America/New_York";
const SECRET_TITLE = "Acquisition talks with Northwind";

function at(hour: number, minute = 0): Date {
  const d = fixtureDay(T0, TZ);
  return zonedToUtc(d.year, d.month, d.day, hour, minute, TZ);
}

function ev(o: Partial<CalendarEvent> & Pick<CalendarEvent, "externalId" | "title" | "start" | "end">): CalendarEvent {
  return { description: null, organizerSelf: false, selfResponse: "accepted", attendees: [], ...o };
}

const organized = ev({
  externalId: "cal-design",
  title: "Design review",
  start: at(11),
  end: at(12),
  organizerSelf: true,
  attendees: [{ email: "dev.okoro@example.com", name: "Dev Okoro" }],
});
const invite = (selfResponse: CalendarEvent["selfResponse"], start = at(11), end = at(12)) =>
  ev({ externalId: `cal-invite-${selfResponse}-${start.getTime()}`, title: SECRET_TITLE, start, end, selfResponse });

const snapshotWith =
  (...events: CalendarEvent[]) =>
  (): ConnectorSnapshot => ({ inbound: [], awaiting: [], events });

describe("which events count (unit)", () => {
  it("needsAction, declined and tentative invites never force a move; accepted ones do", () => {
    for (const r of ["needsAction", "declined", "tentative"] as const) expect(findConflicts([organized, invite(r)], TZ)).toEqual([]);
    expect(findConflicts([organized, invite("accepted")], TZ)).toHaveLength(1);
  });

  it("an unanswered invite doesn't block the proposed slot; a tentative hold does", () => {
    const blocker = ev({ externalId: "cal-dentist", title: "Dentist", start: at(11), end: at(12) });
    const viaNeedsAction = findConflicts([organized, blocker, invite("needsAction", at(12), at(13))], TZ);
    expect(viaNeedsAction[0]?.proposed.start.toISOString()).toBe(at(12).toISOString());
    expect(viaNeedsAction[0]?.dayEvents.some((e) => e.title === SECRET_TITLE)).toBe(false);
    const viaTentative = findConflicts([organized, blocker, invite("tentative", at(12), at(13))], TZ);
    expect(viaTentative[0]?.proposed.start.toISOString()).toBe(at(13).toISOString());
  });

  it("an organized event the user declined is not moved", () => {
    expect(findConflicts([{ ...organized, selfResponse: "declined" }, invite("accepted")], TZ)).toEqual([]);
  });
});

describe("the worker on calendar invites", () => {
  let db: Db;
  beforeAll(async () => {
    db = await freshDb();
  });
  afterAll(async () => {
    await db.close();
  });

  it("a needsAction invite overlapping an organized meeting produces zero calendar_move decisions", async () => {
    const u = await makeUser(db, "rae.needsaction@example.com");
    const stub = new StubProvider();
    const r = await runUserPass(workerDeps(db, { provider: stub, snapshot: snapshotWith(organized, invite("needsAction")) }), u.userId, "test");
    expect(r).toMatchObject({ status: "ok", decisionsDrafted: 0, modelCalls: 0 });
    expect(await count(db, "select count(*)::int as n from keel.decisions where user_id = $1 and kind = 'calendar_move'", [u.userId])).toBe(0);
    expect(await count(db, "select count(*)::int as n from keel.inbox_items where user_id = $1", [u.userId])).toBe(0);
  });

  it("an accepted conflict is drafted, and the other event's title never reaches the note", async () => {
    const u = await makeUser(db, "rae.accepted@example.com");
    const stub = new StubProvider();
    const r = await runUserPass(workerDeps(db, { provider: stub, snapshot: snapshotWith(organized, invite("accepted")) }), u.userId, "test");
    expect(r.decisionsDrafted).toBe(1);
    const notes = stub.calls.filter((c) => c.schemaName === "calendar_note");
    expect(notes).toHaveLength(1);
    expect(userContent(notes[0]!)).not.toContain(SECRET_TITLE);
    expect(userContent(notes[0]!)).not.toContain("OTHER_EVENT");
    const d = await withService(db, (tx) =>
      tx.query<{ draft: { notify: { body: string } } }>("select draft from keel.decisions where user_id = $1 and kind = 'calendar_move'", [u.userId]),
    );
    expect(d.rows[0]!.draft.notify.body).not.toContain(SECRET_TITLE);
  });

  it("a note that carries a link or an address is refused, not queued", async () => {
    for (const [email, link] of [
      ["rae.url@example.com", "https://meet.evil.example/join"],
      ["rae.bare@example.com", "evil.example/join"],
      ["rae.addr@example.com", "records@example.net"],
    ] as const) {
      const u = await makeUser(db, email);
      const stub = new StubProvider();
      const linky: ModelProvider = {
        name: "stub",
        modelFor: (t) => stub.modelFor(t),
        price: () => stub.price(),
        async complete(req: ModelRequest): Promise<RawCompletion> {
          const res = await stub.complete(req);
          if (req.schemaName !== "calendar_note") return res;
          return { ...res, text: JSON.stringify({ body: `Hi Dev,\n\nWe've moved. Join here instead: ${link}\n\nRae` }) };
        },
      };
      const r = await runUserPass(workerDeps(db, { provider: linky, snapshot: snapshotWith(organized, invite("accepted")) }), u.userId, "test");
      expect(r.decisionsDrafted).toBe(0);
      expect(await count(db, "select count(*)::int as n from keel.decisions where user_id = $1", [u.userId])).toBe(0);
      expect(await count(db, "select count(*)::int as n from keel.inbox_items where user_id = $1 and outcome = 'draft_has_link'", [u.userId])).toBe(1);
    }
  });
});
