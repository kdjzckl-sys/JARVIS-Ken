// @ts-check
// Run: node --test lib/outbound-engine.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  channelOK,
  reachable,
  verified,
  route,
  blockReason,
  evidenceFromDeal,
  evaluate,
  DYNO_CHECKS,
  COLD_CHANNELS,
} from "./outbound-engine.mjs";

/** A fully-passing, reachable lead. Override fields per test. */
function ev(overrides = {}) {
  return {
    icp: "pass",
    email: "pass",
    phone: "pass",
    social: "pass",
    compliance: "pass",
    referral: false,
    consent: false,
    ...overrides,
  };
}

test("the five checks and three cold channels are fixed, in order", () => {
  assert.deepEqual([...DYNO_CHECKS], ["icp", "email", "phone", "social", "compliance"]);
  assert.deepEqual([...COLD_CHANNELS], ["cruise", "apex", "paddock"]);
});

test("channelOK maps each cold channel to its evidence", () => {
  assert.equal(channelOK("cruise", ev({ email: "pass" })), true);
  assert.equal(channelOK("cruise", ev({ email: "fail" })), false);
  assert.equal(channelOK("apex", ev({ social: "pass" })), true);
  assert.equal(channelOK("apex", ev({ social: "fail" })), false);
  assert.equal(channelOK("paddock", ev({ referral: true })), true);
  assert.equal(channelOK("paddock", ev({ referral: false })), false);
});

test("spark is NEVER a cold routing destination", () => {
  assert.equal(channelOK("spark", ev({ phone: "pass", consent: true })), false);
});

test("a phone number ALONE never makes a lead routable", () => {
  // Only phone passes; no email, no social, no referral.
  const e = ev({ icp: "pass", compliance: "pass", email: "fail", social: "fail", referral: false, phone: "pass" });
  assert.equal(reachable(e), false);
  assert.equal(verified(e), false);
  const r = route(e);
  assert.equal(r.verified, false);
  assert.deepEqual(r.channels, []);
  assert.equal(r.blocked_reason, "unreachable");
});

test("ambiguity = fail: a pending check blocks the gate", () => {
  assert.equal(verified(ev({ icp: "pending" })), false);
  assert.equal(verified(ev({ compliance: "pending" })), false);
  // pending reachability channel doesn't count either
  const e = ev({ email: "pending", social: "fail", referral: false });
  assert.equal(reachable(e), false);
});

test("verified iff ICP pass AND compliance pass AND reachable", () => {
  assert.equal(verified(ev()), true); // all pass + email reachable
  assert.equal(verified(ev({ icp: "fail" })), false);
  assert.equal(verified(ev({ compliance: "fail" })), false);
  assert.equal(verified(ev({ email: "fail", social: "fail", referral: false })), false);
  // reachable via referral alone (no email/social) still verifies
  assert.equal(verified(ev({ email: "fail", social: "fail", referral: true })), true);
});

test("route fans a verified lead out to every cold channel it clears", () => {
  const r = route(ev({ email: "pass", social: "pass", referral: true }));
  assert.deepEqual(r.channels, ["cruise", "apex", "paddock"]);
  const r2 = route(ev({ email: "pass", social: "fail", referral: false }));
  assert.deepEqual(r2.channels, ["cruise"]);
});

test("spark follow-up: phone + consent + at least one cold channel", () => {
  // phone + consent + a cold channel open → follow-up set
  assert.equal(route(ev({ email: "pass", phone: "pass", consent: true })).followup, true);
  // phone + consent but NO cold channel → not set (would be a cold first touch)
  assert.equal(
    route(ev({ email: "fail", social: "fail", referral: false, phone: "pass", consent: true })).followup,
    false,
  );
  // cold channel but no consent → not set
  assert.equal(route(ev({ email: "pass", phone: "pass", consent: false })).followup, false);
  // consent but no valid phone → not set
  assert.equal(route(ev({ email: "pass", phone: "fail", consent: true })).followup, false);
});

test("blockReason names the first failing gate", () => {
  assert.equal(blockReason(ev({ icp: "fail" })), "icp");
  assert.equal(blockReason(ev({ compliance: "fail" })), "compliance");
  assert.equal(blockReason(ev({ email: "fail", social: "fail", referral: false })), "unreachable");
  assert.equal(blockReason(ev()), null);
});

test("evidenceFromDeal reads channels + qual + a DNC scan", () => {
  const e = evidenceFromDeal({
    qual: { fit: 40, disqualified: false },
    channels: { email: "a@b.com", linkedin: "linkedin.com/in/x", sms_consent: true },
    notes: "great fit",
  });
  assert.equal(e.icp, "pass");
  assert.equal(e.email, "pass");
  assert.equal(e.social, "pass");
  assert.equal(e.phone, "fail"); // no phone in channels
  assert.equal(e.consent, true);

  // low fit → icp fail; DNC note → compliance fail
  assert.equal(evidenceFromDeal({ qual: { fit: 5 }, channels: {} }).icp, "fail");
  assert.equal(evidenceFromDeal({ qual: { disqualified: true }, channels: {} }).icp, "fail");
  assert.equal(evidenceFromDeal({ qual: { fit: 40 }, channels: {}, notes: "do not contact" }).compliance, "fail");
});

test("evaluate produces the per-lead verdict the panel renders", () => {
  const v = evaluate({
    id: "acme-corp",
    qual: { fit: 40 },
    channels: { email: "a@b.com" },
  });
  assert.equal(v.lead_id, "acme-corp");
  assert.equal(v.verified, true);
  assert.deepEqual(v.channels, ["cruise"]);
  assert.equal(v.checks.email, "pass");
  assert.equal(v.checks.phone, "fail");
  assert.equal(v.blocked_reason, null);
});
