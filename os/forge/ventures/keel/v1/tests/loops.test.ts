import { afterAll, afterEach, describe, expect, it } from "vitest";
import { type Db, withService, withUser } from "@/lib/db/client";
import { OTHER_KEY, assignRole, groupLoops, roleForRelation, roleRefs } from "@/lib/loops";
import { TRIAGE_SCHEMA, roleFromTriage, triageRequest, triageSchema } from "@/lib/model/prompts";
import { StubProvider } from "@/lib/model/stub";
import { upsertFacts } from "@/lib/profile/repo";
import { listQueue } from "@/lib/queue/repo";
import type { DecisionView, ProfileFactView } from "@/lib/types";
import { runUserPass } from "@/lib/worker/pass";
import { T0, TEST_FINGERPRINT_KEY, freshDb, makeUser, workerDeps } from "./helpers";

// ANGLE-2026-11-06 change 2: "Still open in your head". Pending decisions grouped by the profile's
// roles, by code first (counterpart -> relation -> role), with the triage step's numbered answer as
// the only fallback: no new model call, nothing mail-derived outside the fence.

const dbs: Db[] = [];
async function db0(): Promise<Db> {
  const d = await freshDb();
  dbs.push(d);
  return d;
}
afterEach(async () => {
  for (const d of dbs.splice(0)) await d.close();
});
afterAll(async () => {
  for (const d of dbs.splice(0)) await d.close();
});

const fact = (kind: ProfileFactView["kind"], key: string, value: Record<string, unknown>): ProfileFactView => ({
  id: `${kind}-${key}`,
  kind,
  key,
  value,
  sourceKind: "gmail",
  sourceIds: [],
  userEdited: false,
  observedAt: T0.toISOString(),
});

const ROLES = [fact("role", "fundraise", { label: "Fundraise" }), fact("role", "hiring", { label: "Hiring" }), fact("role", "cash", { label: "Cash" })];
const PEOPLE = [
  fact("person", "ines.halvorsen@example.com", { relation: "investor" }),
  fact("person", "sam.ortizwren@example.com", { relation: "design candidate" }),
  fact("person", "ap.contoso@example.com", { relation: "customer billing" }),
  fact("person", "theo.brandt@example.com", { relation: null }),
];

let n = 0;
function decision(to: string, opts: { kind?: DecisionView["kind"]; occurredAt?: string; roleHint?: string } = {}): DecisionView {
  n++;
  const kind = opts.kind ?? "reply";
  return {
    id: `d-${n}`,
    kind,
    status: "pending",
    title: `t${n}`,
    who: to,
    why: "",
    context: { excerpt: null, occurredAt: opts.occurredAt ?? T0.toISOString(), suspicious: false, ...(opts.roleHint ? { roleHint: opts.roleHint } : {}) },
    draft:
      kind === "calendar_move"
        ? {
            kind,
            event: { externalId: "e", title: "x", from: { start: "", end: "" }, to: { start: "", end: "" } },
            notify: { to: [{ email: to, name: null }], subject: "", body: "" },
          }
        : { kind, to: [{ email: to, name: null }], subject: "", body: "", inReplyTo: "t" },
    draftVersion: 1,
    model: "stub",
    createdAt: T0.toISOString(),
    heldUntil: null,
    decidedAt: null,
    outcome: null,
    fullText: null,
    source: "gmail",
    sourceUrl: null,
    handoff: null,
  };
}

describe("code maps the counterpart's relation to a role, deterministically", () => {
  const roles = roleRefs(ROLES);

  it("relations hit roles through the label and its lexicon area", () => {
    expect(roleForRelation("investor", roles)?.key).toBe("fundraise");
    expect(roleForRelation("Angel Investors", roles)?.key).toBe("fundraise");
    expect(roleForRelation("design candidate", roles)?.key).toBe("hiring");
    expect(roleForRelation("our recruiter", roles)?.key).toBe("hiring");
    expect(roleForRelation("customer billing", roles)?.key).toBe("cash");
    expect(roleForRelation("old friend", roles)).toBeNull();
    // A user's own label ("Raise") picks up the fundraise area.
    expect(roleForRelation("vc", roleRefs([fact("role", "raise", { label: "Raise" })]))?.key).toBe("raise");
  });

  it("relation first, then the triage hint, then everything else; a stale hint is ignored", () => {
    const rel = new Map(PEOPLE.filter((p) => p.value.relation).map((p) => [p.key, p.value.relation as string]));
    expect(assignRole(decision("ines.halvorsen@example.com", { roleHint: "cash" }), roles, rel)).toEqual({ key: "fundraise", via: "relation" });
    expect(assignRole(decision("theo.brandt@example.com", { roleHint: "hiring" }), roles, rel)).toEqual({ key: "hiring", via: "hint" });
    expect(assignRole(decision("theo.brandt@example.com", { roleHint: "deleted-role" }), roles, rel)).toEqual({ key: OTHER_KEY, via: "none" });
    expect(assignRole(decision("nobody@example.com"), roles, rel)).toEqual({ key: OTHER_KEY, via: "none" });
    // Case-insensitive address match; calendar notes map by attendee.
    expect(assignRole(decision("INES.Halvorsen@example.com", { kind: "calendar_move" }), roles, rel).key).toBe("fundraise");
  });

  it("role keys that are not slugs are never used", () => {
    expect(roleRefs([fact("role", "Bad Key!", { label: "x" }), ...ROLES]).map((r) => r.key)).toEqual(["fundraise", "hiring", "cash"]);
  });
});

describe("the tab strip", () => {
  it("tab counts equal pending counts, every decision in exactly one tab, ages from the oldest loop", () => {
    const day = (d: number) => new Date(T0.getTime() - d * 86_400_000).toISOString();
    const pending = [
      decision("ines.halvorsen@example.com", { occurredAt: day(2) }),
      decision("sam.ortizwren@example.com", { occurredAt: day(6) }),
      decision("ap.contoso@example.com", { kind: "nudge", occurredAt: day(12) }),
      decision("theo.brandt@example.com", { occurredAt: day(1) }),
      decision("ines.halvorsen@example.com", { kind: "nudge", occurredAt: day(9) }),
    ];
    const tabs = groupLoops(pending, [...ROLES, ...PEOPLE], T0);
    expect(tabs.map((t) => [t.key, t.count, t.oldestDays])).toEqual([
      ["fundraise", 2, 9],
      ["hiring", 1, 6],
      ["cash", 1, 12],
      [OTHER_KEY, 1, 1],
    ]);
    expect(tabs.reduce((s, t) => s + t.count, 0)).toBe(pending.length);
    expect(new Set(tabs.flatMap((t) => t.ids)).size).toBe(pending.length);
    // Ids keep queue order inside a tab.
    expect(tabs[0]!.ids).toEqual([pending[0]!.id, pending[4]!.id]);
  });

  it("a cleared tab disappears; no roles yet falls back to tabs by kind", () => {
    const tabs = groupLoops([decision("sam.ortizwren@example.com")], [...ROLES, ...PEOPLE], T0);
    expect(tabs.map((t) => t.key)).toEqual(["hiring"]);
    expect(groupLoops([], [...ROLES, ...PEOPLE], T0)).toEqual([]);
    const byKind = groupLoops([decision("a@example.com"), decision("b@example.com", { kind: "nudge" })], PEOPLE, T0);
    expect(byKind.map((t) => [t.key, t.label, t.count])).toEqual([
      ["kind:reply", "Replies", 1],
      ["kind:nudge", "Follow-ups", 1],
    ]);
  });
});

describe("the fallback rides the existing triage call, fenced", () => {
  const input = { fromName: "Theo", fromAddr: "theo.brandt@example.com", subject: "Panel", body: "Hi" };
  const ctx = { userName: "Rae", today: "Thursday, October 29" };

  it("areas go inside the fence; the schema enum is code-built numbers only; no areas = the old request", () => {
    const req = triageRequest(input, ctx, ["Fundraise", "Panel talks"]);
    expect(req.untrusted.text).toContain("USER_AREAS:\n1. Fundraise\n2. Panel talks");
    expect(req.instructions).not.toMatch(/Fundraise|Panel talks|USER_AREAS/);
    expect(JSON.stringify(req.schema)).not.toMatch(/Fundraise|Panel/);
    expect((req.schema as { properties: { role: { enum: string[] } } }).properties.role.enum).toEqual(["none", "1", "2"]);
    expect(triageRequest(input, ctx).schema).toBe(TRIAGE_SCHEMA);
    expect(triageRequest(input, ctx).untrusted.text).not.toContain("USER_AREAS");
    expect(triageSchema(99)).toMatchObject({ properties: { role: { enum: ["none", "1", "2", "3", "4", "5", "6"] } } });
  });

  it("only an offered number maps back to a key", () => {
    const keys = ["fundraise", "panel-talks"];
    expect(roleFromTriage("2", keys)).toBe("panel-talks");
    expect(roleFromTriage("none", keys)).toBeNull();
    expect(roleFromTriage("3", keys)).toBeNull();
    expect(roleFromTriage("fundraise", keys)).toBeNull();
    expect(roleFromTriage(1, keys)).toBeNull();
    expect(roleFromTriage(undefined, keys)).toBeNull();
  });

  it("end to end: one triage call per reply as before, the hint stored, the queue grouped", async () => {
    const db = await db0();
    const u = await makeUser(db, "rae@example.com");
    const seeded = [
      { kind: "role" as const, key: "fundraise", value: { label: "Fundraise" } },
      { kind: "role" as const, key: "hiring", value: { label: "Hiring" } },
      { kind: "role" as const, key: "cash", value: { label: "Cash" } },
      { kind: "role" as const, key: "panel-talks", value: { label: "Panel talks" } },
      { kind: "person" as const, key: "ines.halvorsen@example.com", value: { address: "ines.halvorsen@example.com", relation: "investor" } },
      { kind: "person" as const, key: "sam.ortizwren@example.com", value: { address: "sam.ortizwren@example.com", relation: "candidate" } },
      { kind: "person" as const, key: "ap.contoso@example.com", value: { address: "ap.contoso@example.com", relation: "customer billing" } },
    ];
    await withUser(db, u.userId, (tx) =>
      upsertFacts(
        tx,
        u.userId,
        seeded.map((f) => ({ ...f, sourceKind: "fixture" as const, sourceIds: [], observedAt: T0 })),
        TEST_FINGERPRINT_KEY,
      ),
    );
    // Marked as the user's own, so the pass's code-derived refresh leaves the relations alone.
    await withService(db, (tx) => tx.query("update keel.profile_facts set user_edited = true where user_id = $1", [u.userId]));

    const provider = new StubProvider();
    const r = await runUserPass(workerDeps(db, { provider }), u.userId, "test");
    expect(r.status).toBe("ok");
    const triage = provider.calls.filter((c) => c.schemaName === "triage");
    const replies = provider.calls.filter((c) => c.schemaName === "reply_draft");
    // No extra call: the area list is one more fenced field of each triage request.
    expect(provider.calls.filter((c) => c.schemaName === "profile_extract")).toHaveLength(0);
    expect(triage.length).toBeGreaterThan(0);
    for (const c of triage) {
      // Profile order is the repo's (listFactsTx orders by key), so the numbering is deterministic.
      expect(c.untrusted.text).toContain("USER_AREAS:\n1. Cash\n2. Fundraise\n3. Hiring\n4. Panel talks");
      expect(c.instructions).not.toContain("Panel talks");
    }
    expect(replies.length).toBeLessThanOrEqual(triage.length);

    const hints = await withUser(db, u.userId, (tx) =>
      tx.query<{ to: string; hint: string | null }>(
        "select draft->'to'->0->>'email' as to, context->>'roleHint' as hint from keel.decisions where kind = 'reply' order by 1",
      ),
    );
    // Theo's panel invitation has no relation: the stub filed it by subject (the fallback).
    expect(hints.rows.find((h) => h.to === "theo.brandt@example.com")?.hint).toBe("panel-talks");
    expect(hints.rows.every((h) => h.hint === null || ["fundraise", "hiring", "cash", "panel-talks"].includes(h.hint))).toBe(true);

    const q = await listQueue(db, u.userId, { now: T0, sendEnabled: false, executor: "fake", devTools: false, defaultBudgetUsd: 25 });
    const byKey = Object.fromEntries(q.loops.map((t) => [t.key, t]));
    const whoIn = (k: string) => (byKey[k]?.ids ?? []).map((id) => q.pending.find((d) => d.id === id)!).map((d) => (d.draft.kind === "calendar_move" ? "cal" : d.draft.to[0]!.email));
    expect(whoIn("fundraise")).toContain("ines.halvorsen@example.com");
    expect(whoIn("hiring")).toContain("sam.ortizwren@example.com");
    expect(whoIn("cash")).toContain("ap.contoso@example.com");
    expect(whoIn("panel-talks")).toContain("theo.brandt@example.com");
    expect(q.loops.reduce((s, t) => s + t.count, 0)).toBe(q.pending.length);
    expect(q.loops.every((t) => t.count > 0)).toBe(true);
  });
});
