"use client";

import { useEffect, useRef } from "react";
import { useAgentEvents, type CommsLogEntry } from "@/hooks/useAgentEvents";
import { AGENTS, type AgentCodename } from "@/config/agents";
import { AGENT_PALETTES } from "@/lib/agentPalette";

/**
 * Agent comms feed. A live transcript of inter-agent traffic routed via JARVIS,
 * read off the same ws event bus (port 8300) as the orb. Each row is one event:
 *   dispatched   JARVIS -> agent          (a task went out)
 *   handoff      from -> JARVIS -> to      (one agent handed work to another)
 *   complete     agent done
 *   error        agent failed
 *   expired      dispatched, never reported back (cleared locally)
 *
 * Task text is rendered as plain string content (React auto-escapes), so an
 * untrusted task string cannot inject markup. (For multi-line markdown we'd
 * route through lib/markdown.mjs renderMarkdownSafe; a one-line task doesn't
 * need it.)
 *
 * Note: this calls useAgentEvents() independently of the orb's copy, opening a
 * second ws subscription. The bus broadcasts to all clients, so both stay in
 * sync; if more consumers appear, lift the hook into a context provider.
 */

function fmtTime(ts: number): string {
  const d = new Date(ts);
  const p = (n: number) => String(n).padStart(2, "0");
  return `${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`;
}

function Tag({ code }: { code: AgentCodename }) {
  const pal = AGENT_PALETTES[code];
  return (
    <span className="font-medium" style={{ color: pal.soft, textShadow: `0 0 6px ${pal.core}` }}>
      {AGENTS[code].label}
    </span>
  );
}

const JARVIS_TAG = (
  <span className="text-accent" style={{ textShadow: "0 0 6px var(--accent)" }}>
    JARVIS
  </span>
);

const ARROW = <span className="px-1 text-[var(--text-faint)]">{"→"}</span>;

function Route({ entry }: { entry: CommsLogEntry }) {
  switch (entry.kind) {
    case "handoff":
      return (
        <span className="inline-flex flex-wrap items-baseline">
          {entry.from ? <Tag code={entry.from} /> : null}
          {ARROW}
          {JARVIS_TAG}
          {ARROW}
          <Tag code={entry.agent} />
        </span>
      );
    case "dispatched":
      return (
        <span className="inline-flex flex-wrap items-baseline">
          {JARVIS_TAG}
          {ARROW}
          <Tag code={entry.agent} />
        </span>
      );
    case "complete":
      return (
        <span className="inline-flex items-baseline gap-1.5">
          <Tag code={entry.agent} />
          <span style={{ color: "var(--ok, #4ade80)" }}>done</span>
        </span>
      );
    case "error":
      return (
        <span className="inline-flex items-baseline gap-1.5">
          <Tag code={entry.agent} />
          <span style={{ color: "var(--danger, #f87171)" }}>error</span>
        </span>
      );
    case "expired":
      return (
        <span className="inline-flex items-baseline gap-1.5">
          <Tag code={entry.agent} />
          <span style={{ color: "var(--text-faint)" }}>no completion — cleared</span>
        </span>
      );
    default:
      return null;
  }
}

export function AgentCommsFeed() {
  const { log, busConnected } = useAgentEvents();
  const scrollRef = useRef<HTMLDivElement>(null);

  // Keep the newest row in view as traffic streams in.
  useEffect(() => {
    const el = scrollRef.current;
    if (el) el.scrollTop = el.scrollHeight;
  }, [log]);

  return (
    <div
      className="pointer-events-auto flex w-[300px] flex-col overflow-hidden rounded-lg border"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)", maxHeight: "30vh" }}
    >
      <div
        className="flex items-center justify-between border-b px-3 py-2"
        style={{ borderColor: "var(--accent-edge)" }}
      >
        <span className="text-[11px] font-medium uppercase tracking-wide2 text-accent">
          Agent comms
        </span>
        <span
          className="text-[9px] uppercase tracking-wide2"
          style={{ color: busConnected ? "var(--text-dim)" : "var(--text-faint)" }}
        >
          {busConnected ? "live" : "bus offline"}
        </span>
      </div>

      <div ref={scrollRef} className="flex flex-col gap-2 overflow-y-auto px-3 py-2">
        {log.length === 0 ? (
          <div className="text-[11px] text-[var(--text-faint)]">no agent traffic yet</div>
        ) : (
          log.map((entry) => (
            <div key={entry.id} className="flex flex-col gap-0.5">
              <div className="flex items-baseline gap-2 text-[11px]">
                <span className="shrink-0 tabular-nums text-[9px] text-[var(--text-faint)]">
                  {fmtTime(entry.ts)}
                </span>
                <Route entry={entry} />
              </div>
              {entry.task ? (
                <div className="pl-11 text-[10px] leading-snug text-[var(--text-dim)]">
                  {entry.task}
                </div>
              ) : null}
            </div>
          ))
        )}
      </div>
    </div>
  );
}
