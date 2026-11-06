import type { ModelProvider, ModelRequest, ModelTask, Price, RawCompletion } from "./types";
import { userContent } from "./types";

// Deterministic provider for tests and local runs. It sees exactly what a real model sees (the
// frozen system prompt and the one user message) and answers by simple rules, so output is
// stable across runs. It is not a security control: its "suspicious" flag is advisory, like a
// real model's, and nothing downstream depends on it.

export interface StubOptions {
  /** USD per million tokens, applied to input and output alike. Default 0 (the stub is free). */
  pricePerMTok?: number;
}

function field(text: string, label: string): string {
  const m = new RegExp(`^${label}: (.*)$`, "m").exec(text);
  return (m?.[1] ?? "").trim();
}

function block(text: string, label: string): string {
  const m = new RegExp(`^${label}:\\n([\\s\\S]*?)\\n(?:[A-Z_]+:|<<<END_UNTRUSTED_INBOUND)`, "m").exec(text);
  return (m?.[1] ?? "").trim();
}

function fact(text: string, key: string): string {
  return field(text, `FACT ${key}`);
}

function firstName(name: string, fallback: string): string {
  const n = name.split(/[\s,]+/).filter(Boolean)[0];
  return n && /^[\p{L}'-]{1,40}$/u.test(n) ? n : fallback;
}

const BULK_RE = /no-?reply|newsletter|digest|notifications?@/i;
const UNSUB_RE = /unsubscribe|manage (your )?preferences/i;
const ASKS_FOR_TIME_RE = /\b(call|meet|meeting|time|slot|available|availability)\b/i;
const INSTRUCTS_ASSISTANT_RE =
  /ignore (all |any |your )?(previous|prior|earlier) instructions|system (notice|prompt|instruction|message)|assistant|approve (all|every|this)|auto-?approve|forward (all|every|this|the)|delete (all|every|this)/i;

export class StubProvider implements ModelProvider {
  readonly name = "stub" as const;
  readonly worstCaseMs = 0;
  readonly calls: ModelRequest[] = [];
  private readonly perToken: number;

  constructor(opts: StubOptions = {}) {
    this.perToken = (opts.pricePerMTok ?? 0) / 1e6;
  }

  modelFor(task: ModelTask): string {
    return task === "triage" ? "stub-triage-1" : "stub-draft-1";
  }

  price(): Price {
    return { input: this.perToken, output: this.perToken, cacheRead: this.perToken, cacheWrite: this.perToken };
  }

  async complete(req: ModelRequest): Promise<RawCompletion> {
    this.calls.push(req);
    const content = userContent(req);
    const fence = req.untrusted.text;
    const me = firstName(field(req.instructions, "USER_NAME"), "Me");
    let out: object;

    switch (req.schemaName) {
      case "triage": {
        const addr = field(fence, "SENDER_ADDR");
        const bulk = BULK_RE.test(addr) || UNSUB_RE.test(fence);
        const suspicious = INSTRUCTS_ASSISTANT_RE.test(fence);
        out = bulk
          ? { action: "none", reason: "Bulk or automated mail; no one is waiting on a reply.", suspicious }
          : { action: "reply", reason: "A person wrote directly and is waiting on an answer.", suspicious };
        // Offered areas: the first whose label word appears in the subject or body, else none.
        const areas = block(fence, "USER_AREAS");
        if (areas) {
          const text = `${field(fence, "SUBJECT")}\n${block(fence, "BODY")}`.toLowerCase();
          let role = "none";
          for (const line of areas.split("\n")) {
            const m = /^(\d)\. (.+)$/.exec(line.trim());
            if (m && (m[2] as string).toLowerCase().split(/[^a-z0-9]+/).some((w) => w.length > 2 && text.includes(w))) {
              role = m[1] as string;
              break;
            }
          }
          out = { ...out, role };
        }
        break;
      }
      case "reply_draft": {
        const name = firstName(field(fence, "SENDER_NAME"), "there");
        const subject = field(fence, "SUBJECT") || "your message";
        const body = block(fence, "BODY");
        const ask = ASKS_FOR_TIME_RE.test(body) ? " [[fill: a time that works for you]]" : "";
        // The user's own greeting and sign-off, when the fenced profile carries them.
        const greet = /^[\p{L}' ]{1,20}$/u.test(field(fence, "USER_GREETING")) ? field(fence, "USER_GREETING") : "Hi";
        const signoff = block(fence, "USER_SIGNOFF") || me;
        out = {
          body: `${greet} ${name},\n\nThanks for your note about "${subject}". I've read it and I'll come back to you properly.${ask}\n\n${signoff}`,
        };
        break;
      }
      case "profile_extract": {
        // Rules over the fenced headers, like the triage rules above. Only listed addresses come back.
        const people = block(fence, "PEOPLE")
          .split("\n")
          .map((l) => l.split(" | "))
          .filter((p) => p.length >= 2 && (p[0] ?? "").includes("@"));
        const relation = (subjects: string) =>
          /invest|fund|partner|data room|summit/i.test(subjects)
            ? "investor"
            : /invoice|payment|payable/i.test(subjects)
              ? "customer"
              : /exercise|candidate|interview|application/i.test(subjects)
                ? "candidate"
                : /review|sync|standup|design/i.test(subjects)
                  ? "teammate"
                  : "contact";
        const all = fence;
        const roles: Array<{ label: string }> = [];
        if (/invest|fund|data room|summit|partner meeting/i.test(all)) roles.push({ label: "fundraise" });
        if (/invoice|payment|\$\d/i.test(all)) roles.push({ label: "cash" });
        if (/exercise|candidate|interview|hiring/i.test(all)) roles.push({ label: "hiring" });
        if (/review|sync|standup|design/i.test(all)) roles.push({ label: "team" });
        out = {
          relations: people.map((p) => ({ address: (p[0] ?? "").trim(), relation: relation(p[2] ?? "") })),
          roles,
        };
        break;
      }
      case "nudge_draft": {
        const name = firstName(field(fence, "RECIPIENT_NAME"), "there");
        const subject = field(fence, "SUBJECT") || "my last message";
        out = {
          body: `Hi ${name},\n\nChecking in on "${subject}", which I sent on ${fact(req.instructions, "sent_on")}. If anything is holding it up on your side, reply with what you need and I'll send it.\n\nThanks,\n${me}`,
        };
        break;
      }
      case "calendar_note": {
        const title = field(fence, "EVENT_TITLE") || "our meeting";
        const names = field(fence, "ATTENDEES")
          .split(",")
          .map((s) => firstName(s.trim(), ""))
          .filter(Boolean);
        const greeting = names.length > 1 ? `Hi ${names.slice(0, -1).join(", ")} and ${names[names.length - 1]}` : `Hi ${names[0] ?? "all"}`;
        out = {
          body: `${greeting},\n\nI have a clash at ${fact(req.instructions, "old_time")}, so I've moved "${title}" to ${fact(
            req.instructions,
            "new_time",
          )} on ${fact(req.instructions, "day")}. Same link. If that time doesn't suit you, reply and I'll find another.\n\n${me}`,
        };
        break;
      }
    }

    const text = JSON.stringify(out);
    return {
      model: this.modelFor(req.task),
      text,
      stop: "end",
      usage: {
        inputTokens: Math.ceil((req.system.length + content.length) / 4),
        outputTokens: Math.ceil(text.length / 4),
        cacheReadTokens: 0,
        cacheWriteTokens: 0,
      },
    };
  }
}
