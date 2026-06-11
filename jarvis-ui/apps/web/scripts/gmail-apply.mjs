#!/usr/bin/env node
/**
 * gmail-apply — the TRUSTED, SEND-LESS executor for hermes-mail Path 2.
 *
 * ARCHITECTURE (why this exists)
 * ------------------------------
 * The claude.ai Gmail connector hermes-mail rides is READ-ONLY. To apply the
 * triage agent's decisions (labels + draft replies) we do NOT give the agent a
 * write-capable MCP — that would re-open the prompt-injection -> autonomous
 * action surface the whole design avoids. Instead the agent stays read-only and
 * emits STRUCTURED actions; this trusted script applies them. A poisoned email
 * can at worst make the agent mis-classify or draft bad text (which Kenneth
 * reviews) — it can never trigger a write, because the agent has no write tool
 * and this executor only ever runs on already-parsed structured input, never on
 * raw email content.
 *
 * THE SEND GUARANTEE
 * ------------------
 * This file calls ONLY: gmail.users.labels.{list,create},
 * gmail.users.threads.modify (apply labels), gmail.users.drafts.create.
 * It NEVER calls gmail.users.messages.send or drafts.send. A draft lands in
 * Gmail Drafts UNSENT; Kenneth sends it himself. There is no send code path
 * here — grep this file for "send" and you will find only this paragraph.
 *
 * Gmail's scope model has no "labels+drafts but not send" scope, so the OAuth
 * token carries gmail.modify (which technically permits send). Send-prevention
 * is therefore enforced at THIS layer (no send call) + the agent layer
 * (read-only), not at the scope. That is the honest limit; documented loudly.
 *
 * AUTH: reuses the existing Calendar OAuth client (GOOGLE_CLIENT_ID/SECRET) with
 * a Gmail-scoped refresh token GMAIL_REFRESH_TOKEN (mint via
 * `node scripts/bootstrap-gmail-oauth.mjs`). Reads apps/web/.env.local.
 *
 * IO: reads an actions JSON from stdin, prints a result JSON to stdout.
 *   in:  { "actions": [ { "threadId": "..", "labels": ["jarvis/urgent"],
 *                         "draft": { "to": "..", "subject": "..",
 *                                    "bodyText": ".." } } ] }
 *   out: { "ok": true, "results": [ { threadId, labelsApplied, draftId|null,
 *                                     error|null } ] }
 * Label names are created under the agent's namespace if missing. `draft` is
 * optional per action.
 */
import { google } from "googleapis";
import { promises as fs } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const ENV_PATH = path.resolve(
  path.dirname(fileURLToPath(import.meta.url)),
  "..",
  ".env.local",
);

async function loadEnv() {
  const out = { ...process.env };
  try {
    const text = await fs.readFile(ENV_PATH, "utf8");
    for (const line of text.split(/\r?\n/)) {
      const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
      if (m && !out[m[1]]) out[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  } catch {
    // env.local optional if the vars are already in the real environment
  }
  return out;
}

function gmailClient(env) {
  const { GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GMAIL_REFRESH_TOKEN } = env;
  if (!GOOGLE_CLIENT_ID || !GOOGLE_CLIENT_SECRET || !GMAIL_REFRESH_TOKEN) {
    throw new Error(
      "Gmail not configured. Set GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, and " +
        "GMAIL_REFRESH_TOKEN in apps/web/.env.local — run " +
        "`node scripts/bootstrap-gmail-oauth.mjs` to mint the Gmail refresh token.",
    );
  }
  const auth = new google.auth.OAuth2(GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET);
  auth.setCredentials({ refresh_token: GMAIL_REFRESH_TOKEN });
  return google.gmail({ version: "v1", auth });
}

/** Ensure every requested label exists; return a name->id map. */
async function ensureLabels(gmail, names) {
  const existing = await gmail.users.labels.list({ userId: "me" });
  const byName = new Map();
  for (const l of existing.data.labels ?? []) byName.set(l.name, l.id);
  for (const name of names) {
    if (byName.has(name)) continue;
    const created = await gmail.users.labels.create({
      userId: "me",
      requestBody: {
        name,
        labelListVisibility: "labelShow",
        messageListVisibility: "show",
      },
    });
    byName.set(name, created.data.id);
  }
  return byName;
}

/** RFC2822 base64url for an UNSENT draft. No send headers beyond addressing. */
function buildRawMessage({ to, subject, bodyText }) {
  const headers = [
    to ? `To: ${to}` : null,
    `Subject: ${subject ?? ""}`,
    "Content-Type: text/plain; charset=utf-8",
    "MIME-Version: 1.0",
  ].filter(Boolean);
  const mime = headers.join("\r\n") + "\r\n\r\n" + (bodyText ?? "");
  return Buffer.from(mime, "utf8")
    .toString("base64")
    .replace(/\+/g, "-")
    .replace(/\//g, "_")
    .replace(/=+$/, "");
}

async function applyAction(gmail, labelMap, action) {
  const result = { threadId: action.threadId, labelsApplied: [], draftId: null, error: null };
  try {
    const addLabelIds = (action.labels ?? [])
      .map((n) => labelMap.get(n))
      .filter(Boolean);
    if (action.threadId && addLabelIds.length > 0) {
      await gmail.users.threads.modify({
        userId: "me",
        id: action.threadId,
        requestBody: { addLabelIds },
      });
      result.labelsApplied = action.labels ?? [];
    }
    if (action.draft) {
      // drafts.create ONLY. This creates an UNSENT draft in the thread; Kenneth
      // reviews and sends it himself. We never call send.
      const raw = buildRawMessage(action.draft);
      const created = await gmail.users.drafts.create({
        userId: "me",
        requestBody: {
          message: action.threadId
            ? { raw, threadId: action.threadId }
            : { raw },
        },
      });
      result.draftId = created.data.id ?? null;
    }
  } catch (e) {
    result.error = e?.message ? String(e.message) : String(e);
  }
  return result;
}

async function main() {
  const env = await loadEnv();
  const gmail = gmailClient(env);

  let raw = "";
  for await (const chunk of process.stdin) raw += chunk;
  let payload;
  try {
    payload = JSON.parse(raw || "{}");
  } catch {
    process.stdout.write(JSON.stringify({ ok: false, error: "invalid JSON on stdin" }));
    process.exit(1);
    return;
  }
  const actions = Array.isArray(payload.actions) ? payload.actions : [];

  // Collect every label name across actions, ensure they exist once up front.
  const allLabels = new Set();
  for (const a of actions) for (const n of a.labels ?? []) allLabels.add(n);
  const labelMap = await ensureLabels(gmail, [...allLabels]);

  const results = [];
  for (const action of actions) {
    results.push(await applyAction(gmail, labelMap, action));
  }
  process.stdout.write(JSON.stringify({ ok: true, results }, null, 2));
}

main().catch((e) => {
  process.stdout.write(JSON.stringify({ ok: false, error: String(e?.message ?? e) }));
  process.exit(1);
});
