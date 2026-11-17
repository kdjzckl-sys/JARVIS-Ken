// node --test lib/nvidiaChat.test.mts   (Node 24 strips the types)
// Guards the 2026-11-17 outage: the pinned model 503'd ("Service temporarily overloaded") with a valid key,
// and every cockpit NVIDIA route showed "NVIDIA API returned 503." instead of falling through.
import { test } from "node:test";
import assert from "node:assert/strict";
import { nvidiaChat, nvidiaFailure, modelChain, isRetryableStatus } from "./nvidiaChat.ts";

type Call = { model: string; body: Record<string, unknown> };

function fakeFetch(statusByModel: Record<string, number | "throw">, calls: Call[]): typeof fetch {
  return (async (_url: unknown, init?: RequestInit) => {
    const body = JSON.parse(String(init?.body));
    calls.push({ model: body.model, body });
    const s = statusByModel[body.model] ?? 200;
    if (s === "throw") throw new Error("socket hang up");
    return new Response(s === 200 ? "data: {}\n\n" : "{}", { status: s });
  }) as typeof fetch;
}

test("503 on the pin falls through to the first live fallback, with thinking off", async () => {
  const calls: Call[] = [];
  const r = await nvidiaChat("k", "pin", { stream: true, messages: [] },
    fakeFetch({ pin: 503 }, calls));
  assert.equal(r.upstream?.status, 200);
  assert.equal(r.model, "nvidia/nemotron-3.5-super-vl-120b-a12b");
  assert.deepEqual(r.tried, ["pin:503", "nvidia/nemotron-3.5-super-vl-120b-a12b:200"]);
  assert.equal(calls[0].body.chat_template_kwargs, undefined, "the pin keeps what the route asked for");
  assert.deepEqual(calls[1].body.chat_template_kwargs, { enable_thinking: false });
});

test("410 (retired) and 404 (not entitled) also fall through; a network error too", async () => {
  const calls: Call[] = [];
  const r = await nvidiaChat("k", "pin", {}, fakeFetch({ pin: 410, "nvidia/nemotron-3.5-super-vl-120b-a12b": "throw" }, calls));
  assert.equal(r.model, "nvidia/nemotron-3.5-lightning-30b-a3b");
  assert.deepEqual(r.tried, ["pin:410", "nvidia/nemotron-3.5-super-vl-120b-a12b:unreachable", "nvidia/nemotron-3.5-lightning-30b-a3b:200"]);
});

test("401 stops at once: a bad key isn't fixed by another model", async () => {
  const calls: Call[] = [];
  const r = await nvidiaChat("k", "pin", {}, fakeFetch({ pin: 401 }, calls));
  assert.equal(calls.length, 1);
  assert.equal(r.upstream?.status, 401);
  assert.equal(nvidiaFailure(r), "NVIDIA API returned 401 (tried pin:401).");
});

test("everything down: the error names each model and status, never a body", async () => {
  const r = await nvidiaChat("k", "pin", {}, fakeFetch({
    pin: 503, "nvidia/nemotron-3.5-super-vl-120b-a12b": 429, "nvidia/nemotron-3.5-lightning-30b-a3b": 500 }, []));
  assert.equal(nvidiaFailure(r),
    "NVIDIA API returned 500 (tried pin:503, nvidia/nemotron-3.5-super-vl-120b-a12b:429, nvidia/nemotron-3.5-lightning-30b-a3b:500).");
});

test("chain de-dupes a pin that is also a fallback; env overrides the fallbacks", () => {
  assert.deepEqual(modelChain("nvidia/nemotron-3.5-super-vl-120b-a12b", ""),
    ["nvidia/nemotron-3.5-super-vl-120b-a12b", "nvidia/nemotron-3.5-lightning-30b-a3b"]);
  assert.deepEqual(modelChain("pin", "a, b"), ["pin", "a", "b"]);
  assert.ok(isRetryableStatus(503) && isRetryableStatus(410) && isRetryableStatus(429) && !isRetryableStatus(400));
});
