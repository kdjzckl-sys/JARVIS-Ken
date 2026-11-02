import fs from "node:fs";
import path from "node:path";
import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { GoogleConnector } from "@/lib/connectors/google";
import { handoffChip, handoffEffect, handoffMessage, handoffOutcome, handoffWaitingLine } from "@/lib/copy";
import { type Db, withService, withUser } from "@/lib/db/client";
import { PushSender } from "@/lib/push/sender";
import { editDraftBody, listQueue } from "@/lib/queue/repo";
import { type SendDeps, approveDecision, createApproval, executeApproval } from "@/lib/send/executor";
import { type Effect, FakeExecutor } from "@/lib/send/fake";
import { MAX_COMPOSE_URL, composeUrl, safeEventLink } from "@/lib/send/handoff";
import type { DecisionKind, Draft } from "@/lib/types";
import { runUserPass } from "@/lib/worker/pass";
import { SELF, fakeGoogle } from "./fixtures/google";
import { DAY_START, GOOGLE_ENV, NOW, makeGoogleUser } from "./google-helpers";
import { RecordingTransport, count, freshDb, makeUser, seedDecision, workerDeps } from "./helpers";

// Item 4: Approve on a decision from the user's own Gmail or Calendar is a HAND-OFF. Keel records
// the approval and returns a pre-filled Gmail compose link; the user presses send in Gmail. Keel
// never sends, and a real-source decision never reaches Executor.perform().

/** Counts every perform() call; it must stay at zero for real-source decisions. */
class SpyExecutor extends FakeExecutor {
  performed = 0;
  override async perform(effect: Effect): Promise<{ ref: string }> {
    this.performed++;
    return super.perform(effect);
  }
}

let db: Db;
let u: { userId: string; sessionId: string };
let spy: SpyExecutor;
const deps = (flag: boolean): SendDeps => ({ db, executor: spy, sendEnabled: () => flag });
const ctx = () => ({ userId: u.userId, sessionId: u.sessionId });

async function decisionTo(email: string): Promise<{ id: string; version: number; draft: Draft }> {
  const r = await withService(db, (tx) =>
    tx.query<{ id: string; draft_version: number; draft: Draft }>(
      `select id, draft_version, draft from keel.decisions
        where user_id = $1 and (draft->'to'->0->>'email' = $2 or draft->'notify'->'to'->0->>'email' = $2)`,
      [u.userId, email],
    ),
  );
  const row = r.rows[0]!;
  return { id: row.id, version: row.draft_version, draft: row.draft };
}

const statusOf = async (id: string) =>
  (await withService(db, (tx) => tx.query<{ status: string }>("select status from keel.decisions where id = $1", [id]))).rows[0]!.status;

beforeAll(async () => {
  db = await freshDb();
  u = await makeGoogleUser(db);
  const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
  const connector = new GoogleConnector({ db, env: GOOGLE_ENV, fetch: g.fetch, push: new PushSender(new RecordingTransport()) });
  const r = await runUserPass(workerDeps(db, { connector }), u.userId, "test");
  if (r.decisionsDrafted !== 6) throw new Error(`setup drafted ${r.decisionsDrafted}`);
  spy = new SpyExecutor();
});

afterAll(async () => {
  await db.close();
});

describe("approve = hand-off, never send", () => {
  it("a reply opens a pre-filled Gmail compose window addressed from the stored headers; nothing executes", async () => {
    const d = await decisionTo("ines@fabrikam.example");
    const r = await approveDecision(deps(false), ctx(), d.id, d.version);
    expect(r).toMatchObject({ ok: true, status: "handed_off", message: "Opens in Gmail; you send it." });
    if (!r.ok || r.status !== "handed_off") throw new Error("expected a hand-off");
    const url = new URL(r.handoff.composeUrl!);
    expect(url.origin + url.pathname).toBe("https://mail.google.com/mail/");
    expect(url.searchParams.get("view")).toBe("cm");
    expect(url.searchParams.get("fs")).toBe("1");
    expect(url.searchParams.get("to")).toBe("ines@fabrikam.example");
    expect(url.searchParams.get("su")).toBe("Re: October numbers");
    expect(url.searchParams.get("body")).toBe(d.draft.kind === "reply" ? d.draft.body : "");
    expect(url.searchParams.get("authuser")).toBe(SELF);
    expect(r.handoff).toMatchObject({ mode: "url", copyBody: null, eventUrl: null });
    expect(await statusOf(d.id)).toBe("handed_off");
    expect(await count(db, "select count(*)::int as n from keel.handoffs where decision_id = $1", [d.id])).toBe(1);
    expect(await count(db, "select count(*)::int as n from keel.executions")).toBe(0);
    expect(spy.performed).toBe(0);
  });

  it("with the send flag ON, a real-source decision still never reaches Executor.perform()", async () => {
    const d = await decisionTo("dev@team.example");
    const before = spy.performed;
    const r = await approveDecision(deps(true), ctx(), d.id, d.version);
    expect(r).toMatchObject({ ok: true, status: "handed_off" });
    expect(spy.performed).toBe(before);
    expect(spy.outbox).toHaveLength(0);
    expect(await count(db, "select count(*)::int as n from keel.executions")).toBe(0);
  });

  it("the recipient rule: a draft addressed outside the thread is refused, whoever changed it", async () => {
    const d = await decisionTo("billing@desk.example");
    for (const evil of ["records@evil.example", "someone@else.example"]) {
      // Past every app check, straight into the row (a bug, a tampered DB, a future edit path).
      await withService(db, (tx) =>
        tx.query("update keel.decisions set draft = jsonb_set(draft, '{to}', $2::jsonb) where id = $1", [
          d.id,
          JSON.stringify([{ email: evil, name: null }]),
        ]),
      );
      const v = (await withService(db, (tx) => tx.query<{ v: number }>("select draft_version as v from keel.decisions where id = $1", [d.id]))).rows[0]!.v;
      const r = await approveDecision(deps(true), ctx(), d.id, v);
      expect(r).toMatchObject({ ok: false, code: "recipient_not_in_thread" });
      expect(await statusOf(d.id)).toBe("pending");
    }
    expect(await count(db, "select count(*)::int as n from keel.handoffs where decision_id = $1", [d.id])).toBe(0);
    expect(spy.performed).toBe(0);
  });

  it("over ~1,800 characters the link carries To and Subject only, and the console offers Copy draft", async () => {
    const d = await decisionTo("mara@team.example");
    const long = `Hi Mara,\n\n${"Lunch plan detail & more. ".repeat(90)}\n\nThanks,\nFounder`;
    const e = await editDraftBody(db, u.userId, d.id, d.version, long);
    if (!e.ok) throw new Error("edit");
    const r = await approveDecision(deps(false), ctx(), d.id, e.draftVersion);
    if (!r.ok || r.status !== "handed_off") throw new Error("expected a hand-off");
    expect(r.handoff.mode).toBe("copy");
    // Exactly the approved (stored, cleaned) draft: the edit path drops trailing spaces before a newline.
    const stored = (await decisionTo("mara@team.example")).draft;
    expect(r.handoff.copyBody).toBe(stored.kind === "reply" ? stored.body : null);
    expect(r.handoff.copyBody!.length).toBeGreaterThan(2000);
    const url = new URL(r.handoff.composeUrl!);
    expect(r.handoff.composeUrl!.length).toBeLessThanOrEqual(MAX_COMPOSE_URL);
    expect(url.searchParams.has("body")).toBe(false);
    expect(url.searchParams.get("to")).toBe("mara@team.example");
    expect(r.message).toMatch(/copy it/i);
  });

  it("a calendar move opens the event's own Google Calendar page plus a compose window for the attendee note", async () => {
    const d = await decisionTo("dev@team.example").then(async () => {
      const r = await withService(db, (tx) =>
        tx.query<{ id: string; draft_version: number; draft: Draft }>("select id, draft_version, draft from keel.decisions where user_id = $1 and kind = 'calendar_move'", [u.userId]),
      );
      return r.rows[0]!;
    });
    const r = await approveDecision(deps(true), ctx(), d.id, d.draft_version);
    if (!r.ok || r.status !== "handed_off") throw new Error("expected a hand-off");
    expect(r.handoff.eventUrl).toBe("https://www.google.com/calendar/event?eid=cmV2aWV3");
    const url = new URL(r.handoff.composeUrl!);
    expect(url.searchParams.get("to")).toBe("dev@team.example");
    expect(url.searchParams.get("su")).toBe(d.draft.kind === "calendar_move" ? d.draft.notify.subject : "");
    expect(spy.performed).toBe(0);
  });

  it("a nudge goes to the person the user wrote to, from the thread", async () => {
    const d = await decisionTo("ap@contoso.example");
    const r = await approveDecision(deps(false), ctx(), d.id, d.version);
    if (!r.ok || r.status !== "handed_off") throw new Error("expected a hand-off");
    expect(new URL(r.handoff.composeUrl!).searchParams.get("to")).toBe("ap@contoso.example");
  });

  it("a hand-off is final: a second tap and a replayed approval do nothing", async () => {
    const d = await decisionTo("ines@fabrikam.example");
    expect(await approveDecision(deps(true), ctx(), d.id, d.version)).toMatchObject({ ok: false, code: "decision_invalid" });
    const consumed = await withService(db, (tx) => tx.query<{ id: string }>("select approval_id as id from keel.handoffs where decision_id = $1", [d.id]));
    expect(await executeApproval(deps(true), ctx(), d.id, consumed.rows[0]!.id)).toMatchObject({ ok: false, code: "approval_invalid" });
    expect(spy.performed).toBe(0);
  });
});

describe("the database repeats it", () => {
  it("refuses a hand-off for a fixture-born decision, an unconsumed approval, and handed_off without a hand-off", async () => {
    const fx = await makeUser(db, "rae@example.com");
    const dec = await seedDecision(db, fx.userId);
    await expect(
      withUser(db, fx.userId, async (tx) => {
        const ap = await tx.query<{ id: string }>(
          "insert into keel.approvals (user_id, decision_id, session_id, draft_version, expires_at, consumed_at) values ($1, $2, $3, 1, now() + interval '1 minute', now()) returning id",
          [fx.userId, dec, fx.sessionId],
        );
        await tx.query("insert into keel.handoffs (user_id, decision_id, approval_id, draft_version, mode) values ($1, $2, $3, 1, 'url')", [fx.userId, dec, ap.rows[0]!.id]);
      }),
    ).rejects.toThrow(/only a decision from the user's own mail or calendar/);

    const gm = await seedDecision(db, fx.userId, undefined, { source: "gmail" });
    await expect(
      withUser(db, fx.userId, async (tx) => {
        const ap = await tx.query<{ id: string }>(
          "insert into keel.approvals (user_id, decision_id, session_id, draft_version, expires_at) values ($1, $2, $3, 1, now() + interval '1 minute') returning id",
          [fx.userId, gm, fx.sessionId],
        );
        await tx.query("insert into keel.handoffs (user_id, decision_id, approval_id, draft_version, mode) values ($1, $2, $3, 1, 'url')", [fx.userId, gm, ap.rows[0]!.id]);
      }),
    ).rejects.toThrow(/has not been consumed/);
    await expect(withUser(db, fx.userId, (tx) => tx.query("update keel.decisions set status = 'handed_off' where id = $1", [gm]))).rejects.toThrow(
      /without a hand-off/,
    );
  });

  it("a fixture-born decision still goes to the fake executor, not to Gmail", async () => {
    const fx = await makeUser(db, "rae2@example.com");
    const dec = await seedDecision(db, fx.userId);
    const ap = await createApproval(db, { userId: fx.userId, sessionId: fx.sessionId }, dec, 1);
    expect(ap).toMatchObject({ ok: true, source: "fixture" });
    const r = await approveDecision(deps(true), { userId: fx.userId, sessionId: fx.sessionId }, dec, 1);
    expect(r).toMatchObject({ ok: true, status: "executed", executor: "fake" });
  });
});

describe("the console's view and copy", () => {
  it("handed-off items list with their links rebuilt; open items carry their source and a link to the original", async () => {
    const q = await listQueue(db, u.userId, { now: new Date(), sendEnabled: false, executor: "fake", devTools: false, defaultBudgetUsd: 5 });
    expect(q.account).toMatchObject({ kind: "google", googleEmail: SELF, connection: "active" });
    const handed = q.recent.filter((d) => d.status === "handed_off");
    expect(handed.length).toBeGreaterThanOrEqual(4);
    for (const d of handed) {
      expect(d.outcome).toBe(handoffOutcome(d.kind));
      expect(d.handoff?.composeUrl ?? d.handoff?.eventUrl).toBeTruthy();
    }
    for (const d of [...q.pending, ...q.recent]) expect(["gmail", "gcal"]).toContain(d.source);
    const open = q.pending.find((d) => d.kind === "reply");
    expect(open?.sourceUrl).toBe(`https://mail.google.com/mail/?authuser=${encodeURIComponent(SELF)}#all/m-inject`);
    expect(open?.fullText).toBeNull();
  });

  it("no hand-off string ever says a real-source item was sent or moved", () => {
    const kinds: DecisionKind[] = ["reply", "nudge", "calendar_move"];
    const lines = [
      handoffChip().text,
      handoffWaitingLine(0, false),
      handoffWaitingLine(0, true),
      handoffWaitingLine(1, true),
      handoffWaitingLine(3, true),
      ...kinds.flatMap((k) => [
        handoffEffect(k, "Ines", true),
        handoffEffect(k, "Ines", false),
        handoffMessage(k, "url", true),
        handoffMessage(k, "copy", true),
        handoffMessage(k, "url", false),
        handoffOutcome(k),
      ]),
    ];
    // "Keel never sends" and "you send it" are fine; any claim that it went (or moved) is not.
    for (const l of lines) expect(l).not.toMatch(/\bsent\b|\bmoved\b|approved and|has gone|went out/i);
    expect(handoffEffect("reply", "Ines", true)).toContain("Opens in Gmail; you send it.");
  });

  it("the console picks the hand-off wording for real-source decisions", () => {
    const src = fs.readFileSync(path.join(process.cwd(), "components", "Console.tsx"), "utf8");
    expect(src).toMatch(/handoffEffect\(/);
    expect(src).toMatch(/d\.source !== "fixture"/);
  });
});

describe("links are built by code, every value encoded", () => {
  it("round-trips any subject and body exactly", () => {
    const body = "Hi Ines,\n\nQ3 & Q4: 50% done, 100+ items #1 = done?\nCafé, \u{1F600}, a=b&c=d\n\nThanks";
    const subject = "Re: Plan & budget #2 (50%)";
    const url = new URL(composeUrl({ to: ["ines@fabrikam.example", "partners@fabrikam.example"], subject, body, authuser: SELF }));
    expect(url.searchParams.get("body")).toBe(body);
    expect(url.searchParams.get("su")).toBe(subject);
    expect(url.searchParams.get("to")).toBe("ines@fabrikam.example,partners@fabrikam.example");
    expect([...url.searchParams.keys()]).toEqual(["view", "fs", "to", "su", "body", "authuser"]);
    expect(url.hash).toBe("");
  });

  it("only Google Calendar's own event pages are ever opened", () => {
    expect(safeEventLink("https://www.google.com/calendar/event?eid=abc")).toBe("https://www.google.com/calendar/event?eid=abc");
    expect(safeEventLink("https://calendar.google.com/calendar/event?eid=abc")).toBe("https://calendar.google.com/calendar/event?eid=abc");
    for (const bad of [
      "http://www.google.com/calendar/event?eid=abc",
      "https://www.google.com.evil.example/calendar/event",
      "https://evil.example/calendar/event",
      "https://user@www.google.com/calendar/event",
      "https://www.google.com:8443/calendar/event",
      "https://www.google.com/url?q=https://evil.example",
      "javascript:alert(1)",
      "not a url",
    ]) {
      expect(safeEventLink(bad)).toBeNull();
    }
  });
});

describe("the compose URL can't be steered by draft text (ultron T3)", () => {
  it("subject and body stay values: no extra parameter, no cc/bcc, `to` exactly as passed", () => {
    const to = ["ines@fabrikam.example", "partners@fabrikam.example"];
    const subject = "x&bcc=a@b.example&cc=c@d.example#f";
    const body = "hello\n&to=e@f.example&su=y";
    const url = new URL(composeUrl({ to, subject, body, authuser: "founder@example.com" }));
    expect([...url.searchParams.keys()].sort()).toEqual(["authuser", "body", "fs", "su", "to", "view"]);
    for (const k of ["view", "fs", "to", "su", "body", "authuser"]) expect(url.searchParams.getAll(k), k).toHaveLength(1);
    expect(url.searchParams.get("to")).toBe(to.join(","));
    expect(url.searchParams.get("su")).toBe(subject);
    expect(url.searchParams.get("body")).toBe(body);
    expect(url.hash).toBe("");
  });
});
