/**
 * Event bus payloads. Shared by the server (apps/events) and any client
 * that subscribes — the browser dashboard, or any agent runner emitting
 * its own progress. Keep this file dependency-free so it can be imported
 * from anywhere (server, browser, scripts).
 */
// Full agent roster (keep in sync with apps/web config/agents AGENT_CODENAMES).
export type AgentId =
  | "mercedes"
  | "bmw"
  | "aston"
  | "bugatti"
  | "ferrari"
  | "midas"
  | "pagani"
  | "extro"
  | "ford"
  | "kenny"
  | "nissan"
  | "ultron"
  | "vision"
  | "structuro"
  | "bolt"
  | "lambo";

export type JarvisEvent =
  | {
      type: "agent.dispatched";
      agent: AgentId;
      correlationId: string;
      task: string;
      ts: number;
    }
  | {
      type: "agent.complete";
      agent: AgentId;
      correlationId: string;
      ts: number;
    }
  | {
      type: "agent.error";
      agent: AgentId;
      correlationId: string;
      error: string;
      ts: number;
    }
  // Agent-to-agent handoff, routed via JARVIS: `from` handed `task` to `agent`.
  // No correlationId (the orchestrator emits this outside the dispatch's id).
  | {
      type: "agent.handoff";
      from: AgentId;
      agent: AgentId;
      task: string;
      ts: number;
      correlationId?: string;
    }
  // Agent bus escalation — urgent finding written to inbox.md + dashboard by the watcher.
  | {
      type: "agent.escalate";
      from: string;
      severity: "P0" | "P1" | "P2";
      surface: string;
      headline: string;
      brief: string;
      ts: number;
    };
