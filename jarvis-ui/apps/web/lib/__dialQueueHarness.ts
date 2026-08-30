/**
 * Scenario harness for the buildQueue gate tests (lib/dialQueue.test.mjs).
 *
 * buildQueue is pure TypeScript, and the test runner is plain node. Rather than
 * shell-quoting TS snippets, every scenario runs here and the results go out as
 * one JSON blob the .mjs test asserts against.
 */
import { buildQueue, isTollFree } from "./dialer";
import type { Deal } from "@/config/pipelines";

const deal = (id: string, phone: string, over: Partial<Deal> = {}): Deal =>
  ({
    id,
    title: id,
    stage: "sourced",
    channels: { phone },
    qual: {},
    notes: "",
    next_action: "",
    ...over,
  }) as unknown as Deal;

const TODAY = "2026-08-29";
const NONE = new Map<string, number>();

const badFlagged = deal("bad", "2015550199", {
  channels: { phone: "2015550199", phone_verified: false },
} as Partial<Deal>);
const verifiedTrue = deal("a", "2015550111", {
  channels: { phone: "2015550111", phone_verified: true },
} as Partial<Deal>);

const shared = (id: string) => deal(id, "2018686300");

const out = {
  badExcluded: buildQueue([deal("ok", "2015550123"), badFlagged], TODAY, NONE).map((t) => t.id),
  verifiedKept: buildQueue([verifiedTrue, deal("b", "2015550122")], TODAY, NONE)
    .map((t) => t.id)
    .sort(),
  collapse: (() => {
    const q = buildQueue([shared("a"), shared("b"), shared("c")], TODAY, NONE);
    return { rows: q.length, shared: q[0]?.sharesNumberWith.length ?? -1 };
  })(),
  distinctKept: buildQueue([deal("a", "2015550101"), deal("b", "2015550102")], TODAY, NONE).length,
  optOut: buildQueue([shared("a"), shared("b")], TODAY, NONE, { dedupeByPhone: false }).length,
  limitIsCalls: (() => {
    const q = buildQueue(
      [
        deal("a", "2015550101"),
        deal("b", "2015550101"),
        deal("c", "2015550102"),
        deal("d", "2015550102"),
      ],
      TODAY,
      NONE,
      { limit: 2 },
    );
    return { n: q.length, phones: new Set(q.map((t) => t.phone)).size };
  })(),
  tollFreeYes: ["8003401993", "8886276485", "8445459251", "8339360696"].map(isTollFree),
  tollFreeNo: ["2015550123", "2126667777", "9735551212"].map(isTollFree),
  tollFreeFlagged: buildQueue([deal("tf", "8003401993")], TODAY, NONE)[0]?.tollFree,
};

console.log(JSON.stringify(out));
