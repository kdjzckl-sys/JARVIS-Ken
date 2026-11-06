// node --test build/gate/gate.test.mjs   (built-in runner, no deps, no network: fetch is mocked)
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { EventEmitter } from "node:events";
import { DEFAULT_ROOT, SUBJECTIVE, MODEL, bannedHits, deterministic, gateSpec, applyResult, judge, parseJudge, loadKey, trigrams, jaccard } from "./gate.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const clone = (o) => JSON.parse(JSON.stringify(o));
const wc = (s) => s.trim().split(/\s+/).filter(Boolean).length;

/** A passing scripted spec built from a real one: stretch spoken beats to <=1.6 w/s, pad the last beat to 24s. */
function goodSpec() {
  const s = JSON.parse(fs.readFileSync(path.join(DEFAULT_ROOT, "scripts", "abr-20261107-01.json"), "utf8"));
  s.id = "abr-20261120-01";
  s.status = "scripted";
  s.status_history = [{ status: "scripted", at: "2026-11-06T10:00:00-05:00", by: "creative", note: null }];
  for (const b of s.beats) if (b.dialog) b.duration_s = Math.max(b.duration_s, Math.ceil((wc(b.dialog) / 1.6) * 10) / 10);
  const sum = s.beats.reduce((a, b) => a + b.duration_s, 0);
  if (sum < 24) s.beats.at(-1).duration_s = Math.round((s.beats.at(-1).duration_s + 24 - sum) * 10) / 10;
  s.duration_target_s = Math.round(s.beats.reduce((a, b) => a + b.duration_s, 0));
  return s;
}
const okReply = () => JSON.stringify(Object.fromEntries(SUBJECTIVE.map((k) => [k, { pass: true, evidence: "fine" }])));
const mockFetch = (text, { ok = true, status = 200, calls } = {}) => async (url, init) => {
  calls?.push({ url, init });
  return { ok, status, json: async () => ({ content: [{ type: "text", text }] }) };
};
const codes = (d) => d.failures.map((f) => f.code);
const det = (s, extra = {}) => deterministic(s, { root: DEFAULT_ROOT, peers: [], ...extra });

function tmpRoot(spec) {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "gate-"));
  fs.mkdirSync(path.join(root, "contracts"));
  fs.mkdirSync(path.join(root, "scripts"));
  fs.copyFileSync(path.join(DEFAULT_ROOT, "contracts", "reel-spec.schema.json"), path.join(root, "contracts", "reel-spec.schema.json"));
  fs.writeFileSync(path.join(root, "scripts", spec.id + ".json"), JSON.stringify(spec));
  return root;
}

test("baseline fixture passes every deterministic check", () => {
  const d = det(goodSpec());
  assert.deepEqual(d.failures, []);
  assert.ok(d.wps <= 1.8);
});

test("spoken rate above 1.8 w/s fails (per beat and overall)", () => {
  const s = goodSpec();
  s.beats[1].duration_s = 1.5; // 7 words / 1.5s
  assert.ok(codes(det(s)).includes("wps"));
});

test("hook over 8 words fails", () => {
  const s = goodSpec();
  s.hook.text = "one two three four five six seven eight nine";
  assert.ok(codes(det(s)).includes("hook"));
});

test("more than 2 hero_clip beats fails", () => {
  const s = goodSpec();
  s.beats.forEach((b, i) => { if (i < 3) b.shot_type = "hero_clip"; });
  assert.ok(codes(det(s)).includes("hero"));
});

test("beat durations outside +-15% of target fail", () => {
  const s = goodSpec();
  s.beats.at(-1).duration_s += s.duration_target_s * 0.2; // sum is now ~20% over target
  assert.ok(codes(det(s)).includes("duration"));
  const s2 = goodSpec();
  s2.duration_target_s = 40; // above nap-time-pod 20-30 window
  assert.ok(codes(det(s2)).some((x) => x === "length" || x === "duration"));
});

test("disclosure fields are required", () => {
  for (const mut of [
    (s) => { s.disclosure.tiktok_aigc = false; },
    (s) => { s.hashtags = s.hashtags.filter((h) => h !== "#AIgenerated"); },
    (s) => { s.description = "A funny podcast.\n#AIgenerated"; },
    (s) => { delete s.disclosure.caption_tag; },
    (s) => { s.made_for_kids = true; },
  ]) {
    const s = goodSpec(); mut(s);
    const c = codes(det(s));
    assert.ok(c.includes("disclosure") || c.includes("kids") || c.includes("schema"), JSON.stringify(c));
  }
});

test("banned terms and themes fail; word boundaries avoid false hits", () => {
  const s = goodSpec();
  s.beats[2].dialog = "I will vote in the election.";
  s.beats[2].duration_s = 6;
  assert.ok(codes(det(s)).includes("banned"));
  const s2 = goodSpec();
  s2.beats[0].shot_prompt += " The baby is in the bath.";
  assert.ok(det(s2).failures.some((f) => f.code === "banned" && f.msg.includes("bath")));
  assert.deepEqual(bannedHits(["begun", "gunk", "swine", "Wineglass"], ["gun", "wine"]), []);
  assert.deepEqual(bannedHits(["two guns", "#kids", "bathing"], ["gun", "kids", "bath"]).sort(), ["bath", "gun", "kids"]);
});

test("duplicate premise_key and dialog similarity are caught against peers", () => {
  const peer = goodSpec();
  peer.id = "abr-20261119-01"; peer.status = "gated";
  const s = goodSpec();
  const d = det(s, { peers: [peer] });
  assert.ok(codes(d).includes("premise"));
  assert.ok(codes(d).includes("similarity"));
  assert.equal(d.similarity_max, 1);
  const s2 = goodSpec();
  s2.premise_key = "a-totally-different-premise";
  s2.beats.forEach((b, i) => { if (b.dialog) b.dialog = `Wholly unrelated line number ${i} about quarterly synergy reviews today`; b.duration_s = Math.max(b.duration_s, 6); });
  s2.duration_target_s = Math.round(s2.beats.reduce((a, b) => a + b.duration_s, 0));
  const d2 = det(s2, { peers: [peer] });
  assert.ok(!codes(d2).includes("premise") && !codes(d2).includes("similarity"), JSON.stringify(d2.failures));
});

test("jaccard of word 3-grams", () => {
  assert.equal(jaccard(trigrams("a b c d"), trigrams("a b c d")), 1);
  assert.equal(jaccard(trigrams("a b c"), trigrams("x y z")), 0);
  assert.equal(jaccard(trigrams("hi"), trigrams("hi")), 0);
});

test("non-scripted status is refused", () => {
  const s = goodSpec(); s.status = "gated";
  assert.ok(codes(det(s)).includes("status"));
});

/** Mock child_process.spawn: records (bin, argv, opts, stdin text); replies per `mode`. */
function mockSpawn({ stdout = "", code = 0, mode = "ok", calls } = {}) {
  return (bin, argv, opts) => {
    const child = new EventEmitter();
    child.stdout = new EventEmitter(); child.stderr = new EventEmitter();
    let stdin = "";
    child.stdin = Object.assign(new EventEmitter(), { end: (t) => {
      stdin = String(t ?? "");
      calls?.push({ bin, argv, opts, stdin });
      if (mode === "hang") return;
      setImmediate(() => {
        if (mode === "error") return child.emit("error", new Error("spawn ENOENT"));
        child.stdout.emit("data", Buffer.from(stdout));
        child.emit("close", code);
      });
    } });
    child.kill = () => { child.killed = true; };
    return child;
  };
}
const cliJson = (text, extra = {}) => JSON.stringify({ type: "result", subtype: "success", is_error: false, result: text, ...extra });

test("CLI judge: no key -> claude -p, no shell, stdin prompt, tmpdir cwd, pinned model, tools off", async () => {
  const calls = [];
  const j = await judge(goodSpec(), { key: "", spawnImpl: mockSpawn({ stdout: cliJson(okReply()), calls }) });
  assert.equal(j.state, "pass");
  assert.equal(calls.length, 1);
  const { bin, argv, opts, stdin } = calls[0];
  assert.equal(bin, "claude");
  assert.deepEqual(argv.slice(0, 4), ["-p", "--output-format", "json", "--model"]);
  assert.equal(argv[argv.indexOf("--model") + 1], MODEL);
  assert.equal(argv[argv.indexOf("--tools") + 1], "");
  assert.equal(opts.shell, false);
  assert.equal(path.resolve(opts.cwd), path.resolve(os.tmpdir()));
  assert.ok(stdin.includes("<spec>") && stdin.includes("compliance judge"));
  assert.ok(!argv.some((a) => a.includes("<spec>")), "spec travels on stdin, never argv");
});

test("CLI judge: a failing check -> fail with evidence", async () => {
  const bad = JSON.parse(okReply()); bad.no_peril = { pass: false, evidence: "implied danger" };
  const j = await judge(goodSpec(), { key: "", spawnImpl: mockSpawn({ stdout: cliJson(JSON.stringify(bad)) }) });
  assert.equal(j.state, "fail");
  assert.equal(j.checks.no_peril.pass, false);
});

test("CLI judge accepts a reply wrapped in a code fence", async () => {
  const j = await judge(goodSpec(), { key: "", spawnImpl: mockSpawn({ stdout: cliJson("```json\n" + okReply() + "\n```") }) });
  assert.equal(j.state, "pass");
});

test("FAIL CLOSED: CLI spawn error, non-zero exit, is_error, garbage, partial and timeout all hold", async () => {
  const partial = cliJson(JSON.stringify({ no_peril: { pass: true, evidence: "x" } }));
  const cases = [
    mockSpawn({ mode: "error" }),
    mockSpawn({ stdout: cliJson(okReply()), code: 1 }),
    mockSpawn({ stdout: cliJson("Credit balance is too low", { is_error: true }) }),
    mockSpawn({ stdout: "not json at all" }),
    mockSpawn({ stdout: JSON.stringify({ type: "result", is_error: false }) }),
    mockSpawn({ stdout: cliJson("sorry I cannot help") }),
    mockSpawn({ stdout: partial }),
    () => { throw new Error("EPERM"); },
  ];
  for (const spawnImpl of cases) assert.equal((await judge(goodSpec(), { key: "", spawnImpl })).state, "hold");
  const t0 = Date.now();
  const hung = await judge(goodSpec(), { key: "", spawnImpl: mockSpawn({ mode: "hang" }), cliTimeoutMs: 50 });
  assert.equal(hung.state, "hold");
  assert.match(hung.reason, /timed out/);
  assert.ok(Date.now() - t0 < 2000);
});

test("API key present -> Messages API, CLI never spawned", async () => {
  const calls = [];
  const spawnImpl = () => { throw new Error("must not spawn"); };
  const j = await judge(goodSpec(), { key: "sk-x", fetchImpl: mockFetch(okReply(), { calls }), spawnImpl });
  assert.equal(j.state, "pass");
  assert.equal(calls.length, 1);
});

test("CLI hold leaves the spec untouched through gateSpec/applyResult", async () => {
  const s = goodSpec();
  const root = tmpRoot(s);
  const res = await gateSpec(s, { root, peers: [], judgeOpts: { key: "", spawnImpl: mockSpawn({ mode: "error" }) } });
  assert.equal(res.verdict, "hold");
  assert.equal(applyResult(root, res), null);
});

test("FAIL CLOSED: no key and CLI disabled -> hold, spec untouched, nothing written", async () => {
  const s = goodSpec();
  const root = tmpRoot(s);
  const before = fs.readFileSync(path.join(root, "scripts", s.id + ".json"), "utf8");
  const calls = [];
  const res = await gateSpec(s, { root, peers: [], judgeOpts: { key: "", useCli: false, fetchImpl: mockFetch(okReply(), { calls }) } });
  assert.equal(res.verdict, "hold");
  assert.equal(calls.length, 0);
  assert.equal(res.spec.status, "scripted");
  assert.equal(applyResult(root, res), null);
  assert.equal(fs.readFileSync(path.join(root, "scripts", s.id + ".json"), "utf8"), before);
  assert.ok(!fs.existsSync(path.join(root, "rejected")));
});

test("FAIL CLOSED: HTTP error, thrown fetch, garbage and partial replies all hold", async () => {
  const s = goodSpec();
  const partial = JSON.stringify({ no_peril: { pass: true, evidence: "x" } });
  const nonBool = JSON.stringify(Object.fromEntries(SUBJECTIVE.map((k) => [k, { pass: "true", evidence: "" }])));
  for (const f of [
    mockFetch(okReply(), { ok: false, status: 500 }),
    async () => { throw new Error("network down"); },
    mockFetch("sorry I cannot help"),
    mockFetch(partial),
    mockFetch(nonBool),
  ]) {
    const j = await judge(s, { key: "k", fetchImpl: f });
    assert.equal(j.state, "hold");
  }
});

test("judge request: pinned Sonnet id, key only in header, spec fenced as data", async () => {
  const calls = [];
  await judge(goodSpec(), { key: "sk-test-123", fetchImpl: mockFetch(okReply(), { calls }) });
  assert.equal(calls.length, 1);
  const body = JSON.parse(calls[0].init.body);
  assert.equal(body.model, MODEL);
  assert.equal(MODEL, "claude-sonnet-5");
  assert.equal(calls[0].init.headers["x-api-key"], "sk-test-123");
  assert.ok(!calls[0].init.body.includes("sk-test-123"));
  assert.match(body.messages[0].content, /^<spec>/);
});

test("deterministic failure rejects without spending a judge call", async () => {
  const s = goodSpec(); s.hook.text = "one two three four five six seven eight nine";
  const calls = [];
  const res = await gateSpec(s, { root: DEFAULT_ROOT, peers: [], judgeOpts: { key: "k", fetchImpl: mockFetch(okReply(), { calls }) } });
  assert.equal(res.verdict, "rejected");
  assert.equal(res.stage, "deterministic");
  assert.equal(calls.length, 0);
});

test("judge pass -> gated: schema-valid patch, booleans true, history appended; apply writes in place", async () => {
  const s = goodSpec();
  const root = tmpRoot(s);
  const res = await gateSpec(s, { root, peers: [], judgeOpts: { key: "k", fetchImpl: mockFetch("```json\n" + okReply() + "\n```") } });
  assert.equal(res.verdict, "gated", JSON.stringify(res.reasons));
  assert.equal(res.spec.status, "gated");
  for (const k of SUBJECTIVE) assert.equal(res.spec.compliance[k], true);
  assert.ok(res.spec.compliance.similarity_max <= 0.3);
  assert.equal(res.spec.compliance.reviewed_by, null);
  assert.equal(res.spec.status_history.length, 2);
  assert.equal(res.spec.status_history.at(-1).by, "gate");
  assert.match(res.spec.updated_at, /-0[45]:00$/);
  applyResult(root, res);
  assert.equal(JSON.parse(fs.readFileSync(path.join(root, "scripts", s.id + ".json"), "utf8")).status, "gated");
  assert.equal(s.status, "scripted"); // input not mutated
});

test("judge flags a check -> rejected and moved to rejected/", async () => {
  const s = goodSpec();
  const root = tmpRoot(s);
  const bad = JSON.parse(okReply()); bad.no_peril = { pass: false, evidence: "baby near stairs edge" };
  const res = await gateSpec(s, { root, peers: [], judgeOpts: { key: "k", fetchImpl: mockFetch(JSON.stringify(bad)) } });
  assert.equal(res.verdict, "rejected");
  assert.equal(res.stage, "judge");
  assert.equal(res.spec.compliance.no_peril, false);
  applyResult(root, res);
  assert.ok(fs.existsSync(path.join(root, "rejected", s.id + ".json")));
  assert.ok(!fs.existsSync(path.join(root, "scripts", s.id + ".json")));
});

test("loadKey reads env, ignores a missing secrets file", () => {
  assert.equal(loadKey({ ANTHROPIC_API_KEY: "abc" }), "abc");
  assert.equal(loadKey({ NAPTIME_SECRETS: path.join(HERE, "does-not-exist.env") }), "");
});

test("parseJudge requires all keys", () => {
  assert.equal(parseJudge("{}"), null);
  assert.equal(parseJudge(null), null);
  assert.ok(parseJudge(okReply()));
});
