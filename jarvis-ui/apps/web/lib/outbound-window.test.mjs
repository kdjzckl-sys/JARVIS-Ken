// @ts-check
// Run: node --test lib/outbound-window.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  leadsInOutboundWindow,
  outboundWindowStages,
  OUTBOUND_CHANNELS,
} from "./outbound-window.mjs";

// Mirrors PIPELINES.auctus.stages order (config/pipelines.ts).
const AUCTUS_STAGES = [
  { key: "sourced" },
  { key: "contacted" },
  { key: "replied" },
  { key: "meeting" },
  { key: "proposal" },
  { key: "won" },
  { key: "lost" },
];

test("outboundWindowStages takes exactly the first two stage keys", () => {
  assert.deepEqual(outboundWindowStages(AUCTUS_STAGES), ["sourced", "contacted"]);
});

test("leadsInOutboundWindow keeps stage[0] and stage[1] leads", () => {
  const win = outboundWindowStages(AUCTUS_STAGES);
  const deals = [
    { id: "a", stage: "sourced" },
    { id: "b", stage: "contacted" },
  ];
  assert.deepEqual(
    leadsInOutboundWindow(deals, win).map((d) => d.id),
    ["a", "b"],
  );
});

test("leads in stage[2]+ are NEVER in the window (no double-touch)", () => {
  const win = outboundWindowStages(AUCTUS_STAGES);
  const deals = [
    { id: "a", stage: "sourced" },
    { id: "b", stage: "replied" },
    { id: "c", stage: "meeting" },
    { id: "d", stage: "proposal" },
    { id: "e", stage: "won" },
    { id: "f", stage: "lost" },
  ];
  const got = leadsInOutboundWindow(deals, win);
  assert.deepEqual(
    got.map((d) => d.id),
    ["a"],
  );
  for (const beyond of ["replied", "meeting", "proposal", "won", "lost"]) {
    assert.ok(
      !got.some((d) => d.stage === beyond),
      `stage '${beyond}' must be excluded from the outbound window`,
    );
  }
});

test("empty / missing inputs yield an empty window and never throw", () => {
  assert.deepEqual(leadsInOutboundWindow([], ["sourced", "contacted"]), []);
  assert.deepEqual(leadsInOutboundWindow(undefined, undefined), []);
  assert.deepEqual(outboundWindowStages(undefined), []);
});

test("the four cold channel agents are wired, in order", () => {
  assert.deepEqual([...OUTBOUND_CHANNELS], ["cruise", "apex", "paddock", "spark"]);
});

test("lambo is NOT a cold channel — it owns replies, never a routed target", () => {
  assert.ok(
    !OUTBOUND_CHANNELS.includes("lambo"),
    "lambo must not appear in OUTBOUND_CHANNELS — replies hand off to it, dyno never routes cold to it",
  );
});
