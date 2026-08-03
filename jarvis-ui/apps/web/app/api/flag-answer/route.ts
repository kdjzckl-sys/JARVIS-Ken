import { NextResponse } from "next/server";
import { getVaultPath } from "@/lib/vault";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import { markAnswered } from "@/lib/answeredFlags";
import { AGENT_CODENAMES } from "@/config/agents";
import fs from "node:fs/promises";
import path from "node:path";

export const dynamic = "force-dynamic";

/**
 * POST { id: string, text: string, to?: string | string[] }
 *
 * The answer-a-Chairman-flag-and-relay-it endpoint. Where /api/agent-reply
 * PASSIVELY parks an answer for the asking agent's next cron, this ACTIVELY
 * relays Kenneth's decision to whichever agent(s) should act on it — by
 * appending a real `agent.dispatch` line to runtime/agent-bus.jsonl, the same
 * file the jarvis-voice AgentBusWatcher tails and routes. Works for both
 * escalations (P0/P1 flag cards, which had no input at all) and questions.
 *
 * Steps:
 *  1. If a runtime/pending-questions/<id>.json exists (an agent.question), write
 *     Kenneth's text to its reply_file and delete the pending entry — this
 *     closes the existing Get-AgentReply loop so the asking agent still sees the
 *     answer on its next run even if the relay target differs.
 *  2. For each agent in `to`, append an agent.dispatch to the bus carrying the
 *     answer as a framed directive. The watcher picks it up within ~4s.
 *  3. Record the decision to inbox.md (durable, no-credential audit trail).
 *
 * `to` is optional: omit it to answer/record a flag without dispatching anyone.
 */

// Relay is allowed to the orb agents PLUS the profile-less chiefs + outbound
// team (rolls/maybach/dyno/cruise/apex/paddock/spark/spotter) — those are
// exactly the agents a Chairman flag most often needs to act on (e.g. cruise
// for an approved batch, midas/maybach for a positioning call). Mirrors
// subagent_client._CLAUDE_ONLY_AGENTS ∪ config/agents. Validation prevents a
// crafted `to` from dispatching an arbitrary string.
const RELAY_AGENTS = new Set<string>([
  ...AGENT_CODENAMES,
  "rolls",
  "maybach",
  "dyno",
  "cruise",
  "apex",
  "paddock",
  "spark",
  "spotter",
]);

// Agents with NO Hermes profile must dispatch on the claude engine, else the
// bus line is dead on arrival ("Unknown agent"). Keep in sync with the daemon's
// _message.ps1 $_ClaudeOnlyAgents / subagent_client._CLAUDE_ONLY_AGENTS.
const CLAUDE_ONLY = new Set<string>([
  "rolls",
  "maybach",
  "dyno",
  "cruise",
  "apex",
  "paddock",
  "spark",
  "spotter",
]);

interface FlagContext {
  from: string;
  severity: string;
  surface: string;
  headline: string;
  brief: string;
}

/**
 * Look up the escalation this answer belongs to, so the relay can carry the
 * ORIGINAL flag with it.
 *
 * Without this the receiving agent gets only "[Kenneth's decision on flag
 * 20260729-105048-chairman-0] retire it" — and that id resolves to nothing it
 * can read. The id lives in status.json, which agents never open; it is not on
 * the bus. So the agent had a decision with no subject and had to guess what
 * Kenneth meant, which is why the same instruction kept having to be repeated.
 *
 * Returns null for questions and for escalations already evicted from the
 * last-10 window; callers degrade to the bare decision in that case.
 */
async function loadFlagContext(root: string, id: string): Promise<FlagContext | null> {
  try {
    const statusPath = path.join(root, "jarvis-voice", "runtime", "status.json");
    const data = JSON.parse(await fs.readFile(statusPath, "utf-8")) as {
      pending_escalations?: Array<Partial<FlagContext> & { id?: string }>;
    };
    const hit = (data.pending_escalations ?? []).find((e) => e.id === id);
    if (!hit) return null;
    return {
      from: hit.from ?? "chairman",
      severity: hit.severity ?? "P?",
      surface: hit.surface ?? "unknown",
      headline: hit.headline ?? "",
      brief: hit.brief ?? "",
    };
  } catch {
    return null;
  }
}

/** "2026-07-02T14:03:11" — the timestamp shape the bus + watcher use. */
function busTimestamp(): string {
  const d = new Date();
  const p = (n: number) => String(n).padStart(2, "0");
  return (
    `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}` +
    `T${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`
  );
}

export async function POST(req: Request) {
  // CSRF: this route writes a runtime file AND appends an agent-dispatch that
  // makes the daemon spawn a subagent. Guard before any side effect.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: { id?: string; text?: string; to?: string | string[] };
  try {
    body = (await req.json()) as typeof body;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON" }, { status: 400 });
  }

  const id = body.id?.trim();
  const text = body.text?.trim();
  if (!id || !text) {
    return NextResponse.json({ ok: false, error: "id and text required" }, { status: 400 });
  }

  // Normalize `to` → a validated, de-duped list of agent codenames.
  const rawTargets = Array.isArray(body.to)
    ? body.to
    : typeof body.to === "string"
      ? body.to.split(",")
      : [];
  const targets = [...new Set(rawTargets.map((t) => t.toLowerCase().trim()).filter(Boolean))];
  const unknown = targets.filter((t) => !RELAY_AGENTS.has(t));
  if (unknown.length) {
    return NextResponse.json(
      { ok: false, error: `unknown relay agent(s): ${unknown.join(", ")}` },
      { status: 400 },
    );
  }

  const root = getVaultPath();

  // ── Step 1: close the passive question loop, if this id is a question ──────
  // Not every flag is a question (escalations have no pending file); a missing
  // file is fine — we simply skip the reply-file write and go straight to relay.
  let closedQuestion = false;
  let questionFrom = "";
  const pendingPath = path.join(root, "runtime", "pending-questions", `${id}.json`);
  try {
    const pending = JSON.parse(await fs.readFile(pendingPath, "utf-8")) as {
      reply_file?: string;
      from?: string;
    };
    questionFrom = pending.from ?? "";
    const replyFile = pending.reply_file;
    if (replyFile) {
      // Path-traversal guard — reply_file is bus-sourced (attacker-influenceable);
      // confine the write to runtime/agent-replies/.
      const repliesBase = path.resolve(root, "runtime", "agent-replies");
      const resolved = path.resolve(replyFile);
      if (resolved === repliesBase || resolved.startsWith(repliesBase + path.sep)) {
        await fs.mkdir(path.dirname(resolved), { recursive: true });
        await fs.writeFile(resolved, text, "utf-8");
        closedQuestion = true;
      }
    }
    await fs.unlink(pendingPath).catch(() => {});
  } catch {
    // No pending question for this id — it's an escalation/flag. Proceed to relay.
  }

  // ── Step 2: relay the decision to each target agent via the bus ───────────
  // Resolve the original flag first — the decision text alone is meaningless
  // without the escalation it answers.
  const ctx = await loadFlagContext(root, id);

  const busFile = path.join(root, "runtime", "agent-bus.jsonl");
  const dispatched: string[] = [];
  const ts = busTimestamp();
  for (let i = 0; i < targets.length; i++) {
    const to = targets[i];
    const flagBlock = ctx
      ? `THE FLAG YOU ARE BEING ANSWERED ON (raised by ${ctx.from}, ${ctx.severity}, surface: ${ctx.surface}):\n` +
        `${ctx.headline}\n` +
        (ctx.brief ? `Source brief — READ THIS FIRST for the full context: ${ctx.brief}\n` : "")
      : `(Original flag ${id} is no longer in the escalation window — act on the decision text alone.)\n`;
    const task =
      `${flagBlock}\n` +
      `KENNETH'S DECISION: ${text}\n\n` +
      `Act on this now. This is Kenneth answering a ${ctx?.from ?? "Chairman"} flag from the ` +
      `cockpit — treat it as a direct instruction, execute your part, and write your brief. ` +
      `Do not re-ask; if the decision is ambiguous, make the smallest reasonable ` +
      `interpretation and note it.`;
    const line = {
      id: `${ts}-kenneth-${to}-${i}`,
      ts,
      from: "kenneth",
      type: "agent.dispatch",
      to,
      task,
      priority: "high",
      engine: CLAUDE_ONLY.has(to) ? "claude" : "",
    };
    try {
      // Node's appendFile writes UTF-8 with NO BOM, which the watcher requires
      // (a BOM on a fresh line makes json.loads drop it). Newline-terminated.
      await fs.appendFile(busFile, JSON.stringify(line) + "\n", "utf-8");
      dispatched.push(to);
    } catch {
      // keep going; report what landed
    }
  }

  // ── Step 2b: persist "answered" so the card never comes back ──────────────
  // The daemon holds this escalation in status.json until ten newer ones evict
  // it. Without this marker the flag reappears on the next refresh and gets
  // answered (and re-dispatched) a second time.
  await markAnswered({ id, ts, text, relayed: dispatched });

  // ── Step 3: durable audit line to inbox.md ────────────────────────────────
  const relayLabel = dispatched.length ? `→ relayed to ${dispatched.join(", ")}` : "(recorded, no relay)";
  const inboxLine =
    `[${ts}] [kenneth answered flag ${id}] ${relayLabel}: ${text.slice(0, 240)}`;
  try {
    const inboxPath = path.join(root, "inbox.md");
    let prefix = "";
    try {
      const st = await fs.stat(inboxPath);
      if (st.size > 0) {
        const fd = await fs.open(inboxPath, "r");
        const buf = Buffer.alloc(1);
        await fd.read(buf, 0, 1, st.size - 1);
        await fd.close();
        if (buf[0] !== 0x0a) prefix = "\n";
      }
    } catch {
      /* inbox may not exist yet */
    }
    await fs.appendFile(inboxPath, prefix + inboxLine + "\n", "utf-8");
  } catch {
    // inbox write is best-effort; the relay already landed
  }

  return NextResponse.json({
    ok: true,
    dispatched,
    closedQuestion,
    from: questionFrom || undefined,
  });
}
