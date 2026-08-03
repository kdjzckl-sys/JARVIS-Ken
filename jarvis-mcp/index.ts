/**
 * JARVIS MCP server
 *
 * Exposes read-only vault tools to claude.ai (or any MCP client) over HTTP/SSE.
 * Run behind a Cloudflare Tunnel for zero-config public HTTPS.
 *
 * Setup:
 *   1. cp .env.example .env  →  fill JARVIS_MCP_TOKEN and JARVIS_REPO_ROOT
 *   2. npm install && npm run dev         (dev)
 *      npm run build && npm start         (prod)
 *   3. cloudflared tunnel run jarvis      (tunnel — see README)
 *   4. claude.ai → Settings → MCP → add https://jarvis.<account>.cfargotunnel.com
 *
 * Tools (all read-only):
 *   read_compass        - compass.md (strategic north star)
 *   read_vault_file     - any .md in the repo (path-traversal safe)
 *   search_vault        - ripgrep keyword search over wiki pages + agent briefs
 *   get_area_state      - areas/<venture>/<agent>/state.md
 *   list_briefs         - last N briefs for a given agent
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import { z } from "zod";
import { createServer, IncomingMessage, ServerResponse } from "http";
import { promises as fs } from "fs";
import { execFile } from "child_process";
import { promisify } from "util";
import path from "path";
import { fileURLToPath } from "url";

const execFileAsync = promisify(execFile);

// ── Config ────────────────────────────────────────────────────────────────────

const TOKEN    = process.env.JARVIS_MCP_TOKEN ?? "";
const PORT     = Number(process.env.JARVIS_MCP_PORT ?? "3333");
// fileURLToPath, not URL.pathname: on Windows the latter yields "/C:/Users/..."
// and path.resolve turns that leading slash into "C:\C:\Users\..." — a root that
// doesn't exist, which silently breaks every vault tool below.
const REPO_ROOT = process.env.JARVIS_REPO_ROOT ??
  path.resolve(fileURLToPath(new URL(".", import.meta.url)), "..");

if (!TOKEN) {
  console.error("JARVIS_MCP_TOKEN is required. Set it in .env");
  process.exit(1);
}

// ── Vault helpers ─────────────────────────────────────────────────────────────

function vaultPath(...segments: string[]): string {
  return path.join(REPO_ROOT, ...segments);
}

async function readFileOrNull(absPath: string): Promise<string | null> {
  try { return await fs.readFile(absPath, "utf8"); } catch { return null; }
}

/** Resolve a user-supplied relative path, fail-closed on traversal. */
function resolveVaultPath(relPath: string): string | null {
  const cleaned = relPath.replace(/\\/g, "/").replace(/^\/+/, "");
  if (!cleaned || cleaned.includes("..") || !cleaned.endsWith(".md")) return null;
  const abs = path.resolve(REPO_ROOT, cleaned);
  const root = REPO_ROOT.endsWith(path.sep) ? REPO_ROOT : REPO_ROOT + path.sep;
  if (abs !== REPO_ROOT && !abs.startsWith(root)) return null;
  return abs;
}

async function ripgrepSearch(query: string, limit: number): Promise<Array<{ file: string; line: number; snippet: string }>> {
  const searchPaths = [
    vaultPath("JARVIS", "wiki", "pages"),
    vaultPath("JARVIS", "wiki", "raw", "agents"),
  ];

  try {
    const { stdout } = await execFileAsync(
      "rg",
      ["--json", "-i", "--max-count", "2", "-C", "1", "--max-filesize", "200K", "--", query.trim(), ...searchPaths],
      { maxBuffer: 512 * 1024, timeout: 8000 },
    );

    const results: Array<{ file: string; line: number; snippet: string }> = [];
    const seen = new Set<string>();

    for (const raw of stdout.split("\n")) {
      if (!raw.trim()) continue;
      let msg: { type: string; data: Record<string, unknown> };
      try { msg = JSON.parse(raw); } catch { continue; }
      if (msg.type !== "match") continue;

      const d = msg.data as { path?: { text?: string }; line_number?: number; lines?: { text?: string } };
      const filePath = (d?.path?.text ?? "").replace(/\\/g, "/");
      const relFile = filePath.replace(REPO_ROOT.replace(/\\/g, "/") + "/", "");
      if (seen.has(relFile)) continue;
      seen.add(relFile);

      results.push({
        file: relFile,
        line: d?.line_number ?? 0,
        snippet: (d?.lines?.text ?? "").replace(/\r?\n$/, ""),
      });
      if (results.length >= limit) break;
    }
    return results;
  } catch {
    return [];
  }
}

// ── MCP server ────────────────────────────────────────────────────────────────

/**
 * Build a fresh MCP server with every tool registered.
 *
 * Called once per request, not once per process. StreamableHTTPServerTransport
 * in stateless mode (sessionIdGenerator: undefined) accepts exactly one
 * `initialize` per instance — a single process-wide instance meant the second
 * client to connect got a bodyless 500, so every Claude Code restart failed
 * silently until jarvis-mcp was restarted too. Per-request instances also stop
 * concurrent clients from colliding on JSON-RPC request ids.
 */
function createJarvisServer(): McpServer {
  const server = new McpServer({
    name: "jarvis",
    version: "0.1.0",
  });

  server.tool(
    "read_compass",
    "Read Kenneth's compass.md — his quarterly strategic north star (the bet, 90-day goals, non-negotiables).",
    {},
    async () => {
      const content = await readFileOrNull(vaultPath("compass.md"));
      return { content: [{ type: "text", text: content ?? "(compass.md not found or empty)" }] };
    },
  );

  server.tool(
    "read_vault_file",
    "Read any markdown file in the JARVIS repo by relative path. Path must end in .md and cannot traverse outside the repo root.",
    { path: z.string().describe("Repo-relative path, e.g. 'JARVIS/wiki/pages/entities/alt-ego.md'") },
    async ({ path: relPath }) => {
      const abs = resolveVaultPath(relPath);
      if (!abs) return { content: [{ type: "text", text: "Invalid path — must be a .md file inside the repo, no traversal." }] };
      const content = await readFileOrNull(abs);
      return { content: [{ type: "text", text: content ?? `(not found: ${relPath})` }] };
    },
  );

  server.tool(
    "search_vault",
    "Keyword search across the wiki pages and agent briefs (ripgrep, case-insensitive). Returns up to 'limit' file matches with a snippet.",
    {
      query: z.string().min(2).describe("Search query"),
      limit: z.number().int().min(1).max(20).default(5).describe("Max results (default 5)"),
    },
    async ({ query, limit }) => {
      const results = await ripgrepSearch(query, limit ?? 5);
      if (!results.length) return { content: [{ type: "text", text: "No results." }] };
      const text = results.map((r) => `**${r.file}** (line ${r.line})\n${r.snippet}`).join("\n\n---\n\n");
      return { content: [{ type: "text", text }] };
    },
  );

  server.tool(
    "get_area_state",
    "Read the state log for a specific area/agent (e.g. 'auctus/mercedes', 'learning/vision', 'alt-ego/maybach').",
    { area: z.string().describe("Path segment like 'auctus/mercedes' or 'learning/vision'") },
    async ({ area }) => {
      const safe = area.replace(/[^a-zA-Z0-9/_-]/g, "");
      if (!safe || safe.includes("..")) return { content: [{ type: "text", text: "Invalid area path." }] };
      const content = await readFileOrNull(vaultPath("areas", safe, "state.md"));
      return { content: [{ type: "text", text: content ?? `(no state file for areas/${safe}/state.md)` }] };
    },
  );

  server.tool(
    "list_briefs",
    "List the most recent briefs for a given agent (e.g. 'vision', 'rolls', 'mercedes'). Returns filenames and dates.",
    {
      agent: z.string().describe("Agent codename, e.g. 'vision', 'rolls', 'maybach'"),
      limit: z.number().int().min(1).max(20).default(5),
    },
    async ({ agent, limit }) => {
      const safe = agent.replace(/[^a-zA-Z0-9_-]/g, "");
      if (!safe) return { content: [{ type: "text", text: "Invalid agent name." }] };
      const dir = vaultPath("JARVIS", "wiki", "raw", "agents", safe);
      try {
        const entries = await fs.readdir(dir, { withFileTypes: true });
        const files = entries
          .filter((e) => e.isFile() && e.name.endsWith(".md") && !e.name.startsWith("."))
          .map((e) => e.name)
          .sort()
          .reverse()
          .slice(0, limit ?? 5);
        if (!files.length) return { content: [{ type: "text", text: `No briefs found for agent: ${safe}` }] };
        return { content: [{ type: "text", text: files.join("\n") }] };
      } catch {
        return { content: [{ type: "text", text: `Agent dir not found: ${safe}` }] };
      }
    },
  );

  return server;
}

// ── HTTP server with bearer-token auth ────────────────────────────────────────

const httpServer = createServer(async (req: IncomingMessage, res: ServerResponse) => {
  // Auth gate — every request must carry the bearer token.
  const auth = req.headers["authorization"] ?? "";
  if (!auth.startsWith("Bearer ") || auth.slice(7) !== TOKEN) {
    res.writeHead(401, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ error: "Unauthorized" }));
    return;
  }

  // Health check
  if (req.method === "GET" && req.url === "/health") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ ok: true, server: "jarvis-mcp" }));
    return;
  }

  // Fresh server + transport per request — see createJarvisServer.
  const server = createJarvisServer();
  const transport = new StreamableHTTPServerTransport({ sessionIdGenerator: undefined });

  res.on("close", () => {
    void transport.close();
    void server.close();
  });

  try {
    await server.connect(transport);
    await transport.handleRequest(req, res);
  } catch (err) {
    console.error("MCP request failed:", err);
    if (!res.headersSent) {
      res.writeHead(500, { "Content-Type": "application/json" });
      res.end(JSON.stringify({
        jsonrpc: "2.0",
        error: { code: -32603, message: "Internal server error" },
        id: null,
      }));
    }
  }
});

httpServer.listen(PORT, () => {
  console.log(`JARVIS MCP server running on http://localhost:${PORT}`);
  console.log(`Repo root: ${REPO_ROOT}`);
  console.log(`Tools: read_compass, read_vault_file, search_vault, get_area_state, list_briefs`);
});
