// Tests for the multi-CRM classifier and the crm-overrides.json store.
// Run with the rest of the suite: `node --test lib/*.test.mjs`.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  CRM_IDS,
  classifyContact,
  normalizeCrm,
  parseOverrides,
  parseSecondary,
  resolveCrm,
} from "./network-crm.mjs";
import { parseFrontmatter } from "./network-parse.mjs";

const here = path.dirname(fileURLToPath(import.meta.url));
const AREAS = path.resolve(here, "../../../../areas/network");

test("the three CRM lanes map 1:1", () => {
  assert.equal(classifyContact({ lane: "s-and-t" }).crm, "st");
  assert.equal(classifyContact({ lane: "auctus" }).crm, "auctus");
  assert.equal(classifyContact({ lane: "alt-ego" }).crm, "altego");
  assert.equal(classifyContact({ lane: "s-and-t" }).source, "lane");
});

test("a crm: field outranks the lane, and aliases normalise", () => {
  const r = classifyContact({ lane: "s-and-t", data: { crm: "entrepreneurship" } });
  assert.equal(r.crm, "entrepreneurship");
  assert.equal(r.source, "field");
  assert.equal(normalizeCrm("alt-ego"), "altego");
  assert.equal(normalizeCrm("S&T"), "st");
  assert.equal(normalizeCrm("auctus   # comment"), "auctus");
  assert.equal(normalizeCrm(""), "");
});

test("an unknown crm: value is surfaced as unclassified, never guessed", () => {
  const r = classifyContact({ lane: "s-and-t", data: { crm: "sales" } });
  assert.equal(r.crm, null);
  assert.equal(r.source, "none");
  assert.match(r.reason, /"sales"/);
});

test("Holdfast campus-recruit campaign -> Entrepreneurship", () => {
  const r = classifyContact({ lane: "faculty", role: "Professor of Psychology", data: { campaign: "hult-campus-recruit" } });
  assert.equal(r.crm, "entrepreneurship");
});

test("a founder signal counts only in the primary title", () => {
  assert.equal(classifyContact({ lane: "college", role: "Founder and CEO, PayRio, Inc." }).crm, "entrepreneurship");
  const kuehn = classifyContact({
    lane: "college",
    role: "Principal, The DAK Group; Founder (2003) and Founding Chairman, ACG New Jersey",
  });
  assert.equal(kuehn.crm, null, "an M&A principal who once founded a chapter is not a founder relationship");
});

test("finance-career signal -> S&T; conflicting signals -> unclassified", () => {
  assert.equal(classifyContact({ lane: "college", role: "Investment Banking Analyst" }).crm, "st");
  const both = classifyContact({ lane: "college", role: "Co-founder, student investment fund" });
  assert.equal(both.crm, null);
  assert.match(both.reason, /conflicting/);
});

test("no signal stays unclassified with a stated reason", () => {
  const r = classifyContact({ lane: "faculty", role: "Professor of Mathematics" });
  assert.equal(r.crm, null);
  assert.ok(r.reason.length > 0);
});

test("secondary tags: ecosystem words in the role, never equal to primary", () => {
  const r = classifyContact({ lane: "auctus", role: "Vice President, Entrepreneurship — NJII" });
  assert.equal(r.crm, "auctus");
  assert.deepEqual(r.secondary, ["entrepreneurship"]);
  const self = classifyContact({ lane: "college", role: "Founder, a startup", data: {} });
  assert.ok(!self.secondary.includes(self.crm));
  assert.deepEqual(parseSecondary("st, auctus, bogus"), ["st", "auctus"]);
  assert.deepEqual(parseSecondary(["alt-ego"]), ["altego"]);
});

test("parseOverrides: empty is empty, BOM stripped, valid shape parses", () => {
  assert.deepEqual(parseOverrides(""), { updated: "", overrides: {} });
  const ok = parseOverrides(
    String.fromCharCode(0xfeff) +
      JSON.stringify({ updated: "x", overrides: { "a-b": { crm: "st", set_at: "2026-10-15", note: "" }, c: { crm: null, set_at: "", note: "" } } }),
  );
  assert.equal(ok.overrides["a-b"].crm, "st");
  assert.equal(ok.overrides.c.crm, null);
});

test("parseOverrides FAILS CLOSED on wrong shape — syntactic validity is not shape validity", () => {
  assert.throws(() => parseOverrides("[]"));
  assert.throws(() => parseOverrides(JSON.stringify({ something: 1 })));
  assert.throws(() => parseOverrides(JSON.stringify({ overrides: [] })));
  assert.throws(() => parseOverrides(JSON.stringify({ overrides: { x: { crm: "sales" } } })));
  assert.throws(() => parseOverrides(JSON.stringify({ overrides: { "../evil": { crm: "st" } } })));
  assert.throws(() => parseOverrides(JSON.stringify({ overrides: { x: { crm: "st", secondary: ["nope"] } } })));
  assert.throws(() => parseOverrides("{not json"));
});

test("resolveCrm: an override wins and keeps the classifier's answer visible", () => {
  const cls = classifyContact({ lane: "s-and-t" });
  const r = resolveCrm(cls, { crm: "auctus", set_at: "2026-10-15", note: "" });
  assert.equal(r.primary, "auctus");
  assert.equal(r.source, "override");
  assert.equal(r.classifier, "st");
  const held = resolveCrm(cls, { crm: null, set_at: "", note: "" });
  assert.equal(held.primary, null);
  assert.equal(resolveCrm(cls, undefined).primary, "st");
});

test("live: every contact file classifies; CRM lanes never land unclassified without a crm: reason", () => {
  const dir = path.join(AREAS, "contacts");
  const counts = Object.fromEntries([...CRM_IDS, "unclassified"].map((k) => [k, 0]));
  for (const f of fs.readdirSync(dir)) {
    if (!f.endsWith(".md") || f === "README.md") continue;
    const { data } = parseFrontmatter(fs.readFileSync(path.join(dir, f), "utf8"));
    const r = classifyContact({ lane: String(data.network ?? ""), role: String(data.role ?? ""), firm: String(data.firm ?? ""), data });
    counts[r.crm ?? "unclassified"]++;
    assert.ok(r.reason, `${f} has no reason`);
    const lane = String(data.network ?? "").replace(/\s+#.*$/, "");
    if (["s-and-t", "auctus", "alt-ego"].includes(lane) && r.crm === null) {
      assert.match(r.reason, /crm: field/, `${f} is on a CRM lane but unclassified`);
    }
  }
  const total = Object.values(counts).reduce((a, b) => a + b, 0);
  assert.ok(total > 0);
  assert.ok(counts.unclassified < total);
});

test("live: crm-overrides.json, if present, has a valid shape", () => {
  const p = path.join(AREAS, "crm-overrides.json");
  if (!fs.existsSync(p)) return;
  parseOverrides(fs.readFileSync(p, "utf8"));
});
