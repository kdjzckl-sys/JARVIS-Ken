/**
 * Scenario harness for the buildQueue gate tests (lib/dialQueue.test.mjs).
 *
 * buildQueue is pure TypeScript, and the test runner is plain node. Rather than
 * shell-quoting TS snippets, every scenario runs here and the results go out as
 * one JSON blob the .mjs test asserts against.
 */
import { buildQueue, isTollFree, normalizePhone, phoneExtension } from "./dialer";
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

/**
 * Extensions. Six real leads carried "845-564-2800 ext. 116" and were dropped
 * from the queue entirely, because normalizePhone stripped to 13 digits and
 * returned "". They read as covered in deals.json and were invisible here.
 */
const EXT_FORMS = [
  "845-564-2800 ext. 116",
  "908-810-1811 ext 103",
  "609.309.9307 x700",
  "(732) 589-7250 x101",
  "(973) 921-0990 extension 240",
  "315.472.9127 #220",
  "2015550123,55",
];

const out = {
  extNormalizes: EXT_FORMS.map((f) => normalizePhone(f)),
  extParsed: EXT_FORMS.map((f) => phoneExtension(f)),
  // A plain number has no extension, and a number we cannot dial never reports one.
  extAbsent: [phoneExtension("2015550123"), phoneExtension("253-3346 x12")],
  extQueued: buildQueue([deal("withext", "845-564-2800 ext. 116")], TODAY, NONE).map((t) => ({
    phone: t.phone,
    ext: t.phoneExt,
    display: t.phoneDisplay,
  })),
  // Two people behind one main line are two calls; two bare copies are one.
  extNotCollapsed: buildQueue(
    [deal("a", "2018686300 x101"), deal("b", "2018686300 x102"), deal("c", "2018686300")],
    TODAY,
    NONE,
  ).length,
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

  /*
   * THE CHIP INVARIANT. A stage chip's count must equal the rows tapping it
   * opens. It broke when `stage` filtered during the BUILD: a number shared
   * across two stages collapsed to one row in the combined view but survived
   * in the single-stage view, which had nothing to lose to. The live symptom
   * was a chip reading 452 opening 457 rows, and 6 leads existing in a stage
   * view that were absent from the work order the chip claimed to subset.
   */
  stageIsAViewFilter: (() => {
    const crossStage = [
      deal("src-shares", "2015557000"),
      deal("con-shares", "2015557000", { stage: "contacted" } as Partial<Deal>),
      deal("src-own", "2015557001"),
    ];
    const all = buildQueue(crossStage, TODAY, NONE, { stageScope: "all" });
    const sourcedView = buildQueue(crossStage, TODAY, NONE, {
      stageScope: "all",
      stage: "sourced",
    });
    const contactedView = buildQueue(crossStage, TODAY, NONE, {
      stageScope: "all",
      stage: "contacted",
    });
    const counts = new Map<string, number>();
    for (const t of all) counts.set(t.stage, (counts.get(t.stage) ?? 0) + 1);
    return {
      total: all.length,
      chipSourced: counts.get("sourced") ?? 0,
      chipContacted: counts.get("contacted") ?? 0,
      rowsSourced: sourcedView.length,
      rowsContacted: contactedView.length,
      // Every id in a stage view must exist in the combined roster.
      viewIdsAreSubset: [...sourcedView, ...contactedView].every((t) =>
        all.some((r) => r.id === t.id),
      ),
    };
  })(),

  /*
   * GROUPING. The list is the board read column by column, so every row of a
   * stage sits in one contiguous block, in the pipeline's own column order.
   */
  grouping: (() => {
    // Interleaving needs the RANKING to cross the stage boundary, which is
    // exactly what manual flags do in the real book — a green Sourced lead
    // outranks an unflagged Contacted one, a red Contacted lead falls below
    // every unflagged Sourced one. Alternating titles alone is not enough:
    // `autoPriorityScore` gives Contacted a higher stage urgency, so equal
    // leads already separate by stage and the ungrouped case would look
    // grouped by accident — a test passing for the wrong reason.
    const mixed = [
      deal("a-src-green", "2015558001", { priority: "green" } as Partial<Deal>),
      deal("b-con", "2015558002", { stage: "contacted" } as Partial<Deal>),
      deal("c-src", "2015558003"),
      deal("d-con-red", "2015558004", {
        stage: "contacted",
        priority: "red",
      } as Partial<Deal>),
    ];
    const stages = buildQueue(mixed, TODAY, NONE, { stageScope: "all" }).map((t) => t.stage);
    const blocks = stages.filter((st, i) => i === 0 || stages[i - 1] !== st);
    const interleaved = buildQueue(mixed, TODAY, NONE, {
      stageScope: "all",
      groupByStage: false,
    }).map((t) => t.stage);
    return { stages, blocks, interleavedBlocks: interleaved.filter((st, i) => i === 0 || interleaved[i - 1] !== st).length };
  })(),
};

console.log(JSON.stringify(out));
