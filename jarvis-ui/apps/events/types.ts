/**
 * Event bus payloads. Shared by the server (apps/events) and any client
 * that subscribes — the browser dashboard, or any agent runner emitting
 * its own progress. Keep this file dependency-free so it can be imported
 * from anywhere (server, browser, scripts).
 */
export type AgentId =
  | "mercedes"
  | "bmw"
  | "aston"
  | "bugatti"
  | "ferrari";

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
    };
