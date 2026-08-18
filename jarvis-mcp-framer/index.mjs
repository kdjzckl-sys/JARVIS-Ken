/**
 * JARVIS — Framer MCP server (self-hosted, Kenneth-owned)
 *
 * WHY THIS EXISTS: Stark builds in code (Next.js / React / TS / Tailwind), but
 * a Framer site is not a repo — it is a hosted project you normally can only
 * touch by opening the editor. Framer's Server API (open beta, Feb 2026) closes
 * that gap: a long-lived API key over a stateful WebSocket, with the same
 * capability surface as the Plugin API. That makes it drivable headless, from
 * a scheduled dispatch, with no OAuth and no browser — the exact property the
 * hosted Vercel MCP lacked (see jarvis-mcp-vercel/index.mjs for that story).
 *
 * There is no first-party Framer MCP. The community ones would hold a key that
 * can publish to a live domain, so this is a thin, auditable wrapper we own,
 * built directly on the official `framer-api` package (version pinned).
 *
 * Transport: stdio (launched by .mcp.json via `node index.mjs`). No network
 * listener, no inbound surface — outbound WSS to framer.com only.
 *
 * Auth: FRAMER_API_KEY. Created per-project in Framer under
 * Settings → General → API Keys (Cmd+K → "open settings"). The key is
 * project-scoped; mint one per site. It never appears in args, logs, or results.
 *
 * Posture:
 *   - READ-heavy. Reads are always live.
 *   - Writes are DRY-RUN unless FRAMER_ALLOW_WRITE=1. A dry run returns the
 *     exact payload it would have sent.
 *   - PUBLISH is double-gated: FRAMER_ALLOW_WRITE=1 AND FRAMER_ALLOW_PUBLISH=1.
 *     Publishing is outward-facing — on a main branch with staging disabled,
 *     framer.publish() goes straight to the live domain. It does not ride the
 *     same flag that enables a CMS edit.
 *   - NO delete tools are exposed by design (no removeNode, no removeNodes, no
 *     removeItems, no removeFields, no removeRedirects). Destructive stays a
 *     human action in the Framer editor, where it is undoable.
 *   - The project reference is validated against framer.com before connect().
 *     connect() opens a socket to whatever it is handed; a model-supplied URL
 *     is the one place that could be pointed somewhere else.
 *
 * Setup: see SETUP.md.
 *
 * Tools (read):
 *   framer_project_info         - project, user, active branch, publish targets
 *   framer_list_pages           - web + design pages on the canvas
 *   framer_get_node             - one node, its attributes and its children
 *   framer_list_code_files      - code files (metadata only)
 *   framer_get_code_file        - full source of one code file
 *   framer_list_collections     - CMS collections, their fields and item counts
 *   framer_get_collection_items - items in one collection
 *   framer_publish_status       - publish info, unpublished changes, deployments
 *   framer_screenshot           - render a node to PNG/JPEG (visual verification)
 *   framer_typecheck            - typecheck component source before writing it
 *
 * Tools (write — dry-run unless FRAMER_ALLOW_WRITE=1):
 *   framer_write_code_file      - create a React code component / override
 *   framer_create_page          - create a web page at a path
 *   framer_set_text             - set the text of a text node
 *   framer_create_collection    - create a CMS collection with fields
 *   framer_add_collection_items - add or update CMS items
 *   framer_add_redirects        - add redirects
 *   framer_agent                - hand a design instruction to Framer's own agent
 *
 * Tools (publish — dry-run unless FRAMER_ALLOW_WRITE=1 AND FRAMER_ALLOW_PUBLISH=1):
 *   framer_publish              - publish the project (staging, or LIVE if none)
 *   framer_deploy               - promote a deployment to production domains
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import {
  connect,
  isTextNode,
  isFrameNode,
  isWebPageNode,
  isDesignPageNode,
  isComponentNode,
  isSVGNode,
  isComponentInstanceNode,
} from "framer-api";

import {
  writeGate,
  publishGate,
  makeRedactor,
  parseProjectRef,
  truncate,
  clampLimit,
  slimNode,
  slimCodeFile,
  slimCollection,
  slimDiagnostics,
  dryRun,
  errorText,
} from "./lib/shape.mjs";

// ── Config ───────────────────────────────────────────────────────────────────

const API_KEY = process.env.FRAMER_API_KEY ?? "";
const PROJECT = process.env.FRAMER_PROJECT_URL ?? "";
const IDLE_MS = 90_000;

const redact = makeRedactor(API_KEY);

const writesLive = () => writeGate(process.env.FRAMER_ALLOW_WRITE);
const publishLive = () => publishGate(process.env.FRAMER_ALLOW_WRITE, process.env.FRAMER_ALLOW_PUBLISH);

const WRITE_HINT = "set FRAMER_ALLOW_WRITE=1 and restart the MCP server";
const PUBLISH_HINT = "set FRAMER_ALLOW_WRITE=1 AND FRAMER_ALLOW_PUBLISH=1 and restart the MCP server";

if (!API_KEY) {
  console.error(
    "[framer-mcp] FRAMER_API_KEY is not set. The server will start but every " +
      "tool call will return an auth error. Create a key in Framer: open the " +
      'project -> Cmd+K -> "open settings" -> General -> API Keys, then: ' +
      'setx FRAMER_API_KEY "..."',
  );
}
if (!PROJECT) {
  console.error(
    "[framer-mcp] FRAMER_PROJECT_URL is not set. Tools will require an explicit " +
      "project_url argument. Set the default with: " +
      'setx FRAMER_PROJECT_URL "https://framer.com/projects/Website--aabbccdd1122"',
  );
}

// ── Connection ───────────────────────────────────────────────────────────────
//
// One cached WebSocket per project ref, torn down after IDLE_MS of quiet. A
// build loop makes many calls in a burst; reconnecting per call would triple
// the latency of every read. But a socket left open across an idle overnight
// window goes stale silently, so it is disposed rather than trusted.

let cached = null; // { ref, framer, timer }

async function dispose() {
  if (!cached) return;
  const { framer, timer } = cached;
  cached = null;
  clearTimeout(timer);
  try {
    await framer.disconnect();
  } catch {
    /* already gone — nothing to salvage */
  }
}

function touchIdle() {
  if (!cached) return;
  clearTimeout(cached.timer);
  cached.timer = setTimeout(() => {
    void dispose();
  }, IDLE_MS);
  cached.timer.unref?.();
}

async function getFramer(projectUrl) {
  if (!API_KEY) {
    return {
      ok: false,
      error:
        "FRAMER_API_KEY is not configured on the server. Create a project API key in Framer " +
        '(Cmd+K -> "open settings" -> General -> API Keys) and set it via setx.',
    };
  }

  const parsed = parseProjectRef(projectUrl || PROJECT);
  if (!parsed.ok) return parsed;
  const ref = parsed.value;

  if (cached && cached.ref === ref) {
    touchIdle();
    return { ok: true, framer: cached.framer };
  }
  if (cached) await dispose();

  try {
    const framer = await connect(ref, API_KEY);
    cached = { ref, framer, timer: null };
    touchIdle();
    return { ok: true, framer };
  } catch (err) {
    return { ok: false, error: `Could not connect to the Framer project: ${errorText(err, redact)}` };
  }
}

/**
 * Run a tool body against a live connection.
 *
 * Retries exactly once on failure, from a fresh connection: the common failure
 * here is a socket that died while idle, which looks identical to a real error
 * until you try again. One retry, never a loop.
 */
async function withFramer(projectUrl, fn) {
  const first = await getFramer(projectUrl);
  if (!first.ok) return { ok: false, error: first.error };

  try {
    return { ok: true, data: await fn(first.framer) };
  } catch (err) {
    await dispose();
    const second = await getFramer(projectUrl);
    if (!second.ok) {
      return { ok: false, error: `${errorText(err, redact)} (reconnect also failed: ${second.error})` };
    }
    try {
      return { ok: true, data: await fn(second.framer) };
    } catch (retryErr) {
      return { ok: false, error: errorText(retryErr, redact) };
    }
  }
}

// ── MCP result helpers ───────────────────────────────────────────────────────

function ok(payload) {
  return { content: [{ type: "text", text: truncate(JSON.stringify(payload, null, 2), 60_000) }] };
}

function fail(message) {
  return { isError: true, content: [{ type: "text", text: redact(String(message)) }] };
}

/** Wrap a read tool: connect, run, shape, never throw. */
function readTool(fn) {
  return async (args = {}) => {
    const res = await withFramer(args.project_url, (framer) => fn(framer, args));
    return res.ok ? ok(res.data) : fail(res.error);
  };
}

/**
 * Wrap a write tool. Blocked writes return the payload they would have sent,
 * so a dry run is reviewable without reading this file.
 */
function writeTool(action, buildPayload, fn, { publish = false } = {}) {
  return async (args = {}) => {
    const live = publish ? publishLive() : writesLive();
    if (!live) {
      return ok(dryRun(action, buildPayload(args), publish ? PUBLISH_HINT : WRITE_HINT));
    }
    const res = await withFramer(args.project_url, (framer) => fn(framer, args));
    return res.ok ? ok({ dry_run: false, action, result: res.data }) : fail(res.error);
  };
}

/** Classify a marshalled canvas node without dumping its whole trait set. */
function nodeKind(node) {
  if (!node) return "unknown";
  if (isWebPageNode(node)) return "webPage";
  if (isDesignPageNode(node)) return "designPage";
  if (isTextNode(node)) return "text";
  if (isComponentNode(node)) return "component";
  if (isComponentInstanceNode(node)) return "componentInstance";
  if (isSVGNode(node)) return "svg";
  if (isFrameNode(node)) return "frame";
  return "node";
}

/** Drain an AsyncIterable into a capped array — listDeployments etc. */
async function take(iterable, limit) {
  const out = [];
  for await (const item of iterable) {
    out.push(item);
    if (out.length >= limit) break;
  }
  return out;
}

const projectArg = {
  project_url: z
    .string()
    .optional()
    .describe("Framer project URL or id. Defaults to FRAMER_PROJECT_URL."),
};

// ── Server ───────────────────────────────────────────────────────────────────

const server = new McpServer({ name: "jarvis-framer", version: "0.1.0" });

// ── Read tools ───────────────────────────────────────────────────────────────

server.tool(
  "framer_project_info",
  "Framer project identity and state: project name/id, the account the API key belongs to, the active branch, and the current staging/production publish targets. Start here to confirm which site you are about to touch.",
  projectArg,
  readTool(async (framer) => {
    const [info, user, branch, publishInfo] = await Promise.all([
      framer.getProjectInfo(),
      framer.getCurrentUser().catch(() => null),
      framer.getActiveBranch().catch(() => null),
      framer.getPublishInfo().catch(() => null),
    ]);
    return {
      project: { id: info?.id, name: info?.name, url: info?.url },
      user: user ? { id: user.id, name: user.name } : null,
      activeBranch: branch ? { id: branch.id, name: branch.name ?? branch.title } : null,
      publishTargets: {
        production: publishInfo?.production?.url ?? null,
        staging: publishInfo?.staging?.url ?? null,
      },
      writes_live: writesLive(),
      publish_live: publishLive(),
    };
  }),
);

server.tool(
  "framer_list_pages",
  "List the pages on the canvas — web pages (routable, with a path) and design pages. Use this to map the site before editing it.",
  projectArg,
  readTool(async (framer) => {
    const root = await framer.getCanvasRoot();
    const children = await framer.getChildren(root.id);
    return {
      rootId: root.id,
      pages: children.map((n) => slimNode(n, nodeKind(n))),
    };
  }),
);

server.tool(
  "framer_get_node",
  "Read one canvas node: its type, name, size, and its immediate children. Walk the tree down from framer_list_pages rather than dumping the whole canvas.",
  {
    ...projectArg,
    node_id: z.string().describe("Node id, e.g. from framer_list_pages."),
    include_text: z.boolean().optional().describe("Also return the plaintext of text children. Default false."),
  },
  readTool(async (framer, { node_id, include_text }) => {
    const node = await framer.getNode(node_id);
    if (!node) return { error: `No node with id ${node_id}.` };
    const children = await framer.getChildren(node_id);
    const shaped = await Promise.all(
      children.map(async (c) => {
        const s = slimNode(c, nodeKind(c));
        if (include_text && isTextNode(c)) {
          s.text = truncate((await c.getText().catch(() => null)) ?? "", 500);
        }
        return s;
      }),
    );
    return { node: slimNode(node, nodeKind(node)), children: shaped };
  }),
);

server.tool(
  "framer_list_code_files",
  "List the project's code files (React code components and overrides) with their exports. Metadata only — fetch source with framer_get_code_file.",
  projectArg,
  readTool(async (framer) => {
    const files = await framer.getCodeFiles();
    return { count: files.length, files: files.map(slimCodeFile) };
  }),
);

server.tool(
  "framer_get_code_file",
  "Read the full source of one code file, by id or path. This is how you review a component before rewriting it.",
  {
    ...projectArg,
    id_or_path: z.string().describe("Code file id, or its path (e.g. 'Hero.tsx')."),
  },
  readTool(async (framer, { id_or_path }) => {
    const file = await framer.getCodeFile(id_or_path);
    if (!file) return { error: `No code file matching ${id_or_path}.` };
    return { ...slimCodeFile(file), source: truncate(file.content ?? file.code ?? "", 40_000) };
  }),
);

server.tool(
  "framer_list_collections",
  "List the CMS collections with their fields and item counts. Field ids are what framer_add_collection_items writes against.",
  projectArg,
  readTool(async (framer) => {
    const collections = await framer.getCollections();
    const shaped = await Promise.all(
      collections.map(async (c) => {
        const [fields, items] = await Promise.all([
          c.getFields().catch(() => null),
          c.getItems().catch(() => []),
        ]);
        return slimCollection(c, fields, items.length);
      }),
    );
    return { count: shaped.length, collections: shaped };
  }),
);

server.tool(
  "framer_get_collection_items",
  "Read items from one CMS collection. Capped — this is for inspecting shape and spot-checking content, not for bulk export.",
  {
    ...projectArg,
    collection_id: z.string().describe("Collection id from framer_list_collections."),
    limit: z.number().optional().describe("Max items to return (default 25, max 200)."),
  },
  readTool(async (framer, { collection_id, limit }) => {
    const collection = await framer.getCollection(collection_id);
    if (!collection) return { error: `No collection with id ${collection_id}.` };
    const cap = clampLimit(limit, 25, 200);
    const items = await collection.getItems();
    return {
      collection: { id: collection.id, name: collection.name },
      total: items.length,
      returned: Math.min(items.length, cap),
      items: items.slice(0, cap).map((i) => ({
        id: i.id,
        slug: i.slug,
        draft: i.draft ?? undefined,
        fieldData: i.fieldData,
      })),
    };
  }),
);

server.tool(
  "framer_publish_status",
  "What is live, what is staged, and what is sitting unpublished: publish targets, unpublished page changes, and recent deployments. Read this before and after any publish.",
  {
    ...projectArg,
    deployments: z.number().optional().describe("How many recent deployments to include (default 5, max 25)."),
  },
  readTool(async (framer, { deployments }) => {
    const cap = clampLimit(deployments, 5, 25);
    const [publishInfo, changes, deploys] = await Promise.all([
      framer.getPublishInfo().catch(() => null),
      framer.getUnpublishedPageChanges().catch(() => []),
      take(framer.listDeployments(cap), cap).catch(() => []),
    ]);
    return {
      production: publishInfo?.production ?? null,
      staging: publishInfo?.staging ?? null,
      unpublishedChanges: changes.map((c) => ({ path: c.path, status: c.status })),
      recentDeployments: deploys.map((d) => ({
        id: d.id,
        status: d.status,
        createdAt: d.createdAt,
        hostnames: d.hostnames,
      })),
    };
  }),
);

server.tool(
  "framer_screenshot",
  "Render a canvas node to an image and return it. This is the visual verification step — after editing a page, screenshot it rather than assuming the change landed.",
  {
    ...projectArg,
    node_id: z.string().describe("Node id to render, e.g. a page from framer_list_pages."),
    format: z.enum(["png", "jpeg"]).optional().describe("Default png."),
    scale: z.number().optional().describe("Pixel density: 0.5, 1, 1.5, 2, 3 or 4. Default 1."),
  },
  async (args = {}) => {
    const res = await withFramer(args.project_url, async (framer) => {
      const opts = {};
      if (args.format) opts.format = args.format;
      if (args.scale) opts.scale = args.scale;
      const shot = await framer.screenshot(args.node_id, opts);
      return {
        mimeType: shot.mimeType ?? "image/png",
        base64: Buffer.from(shot.data).toString("base64"),
      };
    });
    if (!res.ok) return fail(res.error);
    return {
      content: [
        { type: "text", text: `Screenshot of node ${args.node_id} (${res.data.mimeType})` },
        { type: "image", data: res.data.base64, mimeType: res.data.mimeType },
      ],
    };
  },
);

server.tool(
  "framer_typecheck",
  "Typecheck component source against the project's TypeScript setup WITHOUT writing it. Run this before framer_write_code_file — a code file that does not compile breaks the site's build, and this is the cheap way to find out first.",
  {
    ...projectArg,
    file_name: z.string().describe("File name the source would be written as, e.g. 'Hero.tsx'."),
    source: z.string().describe("The TypeScript/TSX source to check."),
  },
  readTool(async (framer, { file_name, source }) => {
    const diagnostics = await framer.typecheckCode(file_name, source);
    const shaped = slimDiagnostics(diagnostics);
    return {
      file: file_name,
      clean: shaped.length === 0,
      diagnosticCount: Array.isArray(diagnostics) ? diagnostics.length : 0,
      diagnostics: shaped,
    };
  }),
);

// ── Write tools (dry-run unless FRAMER_ALLOW_WRITE=1) ────────────────────────

server.tool(
  "framer_write_code_file",
  "Create a React code component or override in the project. This is the main build surface: write the component in TS/TSX exactly as you would in a repo, and it becomes usable on the canvas. Typecheck it first with framer_typecheck. Dry-run unless FRAMER_ALLOW_WRITE=1.",
  {
    ...projectArg,
    name: z.string().describe("File name, e.g. 'PricingTable.tsx'."),
    source: z.string().describe("Full TypeScript/TSX source."),
  },
  writeTool(
    "create code file",
    (a) => ({ name: a.name, sourceBytes: String(a.source ?? "").length }),
    async (framer, { name, source }) => {
      const file = await framer.createCodeFile(name, source);
      return slimCodeFile(file);
    },
  ),
);

server.tool(
  "framer_create_page",
  "Create a web page at a path (e.g. '/pricing'). The page is created empty — compose it with code components or Framer's agent. Dry-run unless FRAMER_ALLOW_WRITE=1.",
  {
    ...projectArg,
    path: z.string().describe("Page path, e.g. '/pricing'."),
  },
  writeTool(
    "create web page",
    (a) => ({ path: a.path }),
    async (framer, { path }) => {
      const page = await framer.createWebPage(path);
      return slimNode(page, "webPage");
    },
  ),
);

server.tool(
  "framer_set_text",
  "Set the plaintext of a text node. Copy edits on an existing page go through here. Dry-run unless FRAMER_ALLOW_WRITE=1.",
  {
    ...projectArg,
    node_id: z.string().describe("Text node id."),
    text: z.string().describe("New text content."),
  },
  writeTool(
    "set text",
    (a) => ({ node_id: a.node_id, text: truncate(a.text, 500) }),
    async (framer, { node_id, text }) => {
      const node = await framer.getNode(node_id);
      if (!node) throw new Error(`No node with id ${node_id}.`);
      if (!isTextNode(node)) throw new Error(`Node ${node_id} is not a text node (it is a ${nodeKind(node)}).`);
      await node.setText(text);
      return { node_id, updated: true };
    },
  ),
);

server.tool(
  "framer_create_collection",
  "Create a CMS collection and its fields in one call. Fields follow Framer's CreateField shape — a string field is {type:'string', name:'Title'}; an enum is {type:'enum', name:'Status', cases:[{name:'Draft'}]}. Dry-run unless FRAMER_ALLOW_WRITE=1.",
  {
    ...projectArg,
    name: z.string().describe("Collection name, e.g. 'Case Studies'."),
    fields: z
      .array(z.record(z.any()))
      .optional()
      .describe("Field definitions to add after creation."),
  },
  writeTool(
    "create collection",
    (a) => ({ name: a.name, fields: a.fields ?? [] }),
    async (framer, { name, fields }) => {
      const collection = await framer.createCollection(name);
      let created = [];
      if (Array.isArray(fields) && fields.length > 0) {
        created = await collection.addFields(fields);
      }
      return {
        collection: { id: collection.id, name: collection.name },
        fields: created.map((f) => ({ id: f.id, name: f.name, type: f.type })),
      };
    },
  ),
);

server.tool(
  "framer_add_collection_items",
  "Add or update CMS items. An item without an id is created; an item with an id merges into the existing record. fieldData is keyed by FIELD ID (get them from framer_list_collections) — an item looks like {slug:'acme', fieldData:{'<fieldId>':{type:'string', value:'Acme'}}}. Dry-run unless FRAMER_ALLOW_WRITE=1.",
  {
    ...projectArg,
    collection_id: z.string().describe("Collection id from framer_list_collections."),
    items: z.array(z.record(z.any())).describe("Items to add or update."),
  },
  writeTool(
    "add collection items",
    (a) => ({ collection_id: a.collection_id, itemCount: (a.items ?? []).length, items: a.items }),
    async (framer, { collection_id, items }) => {
      const collection = await framer.getCollection(collection_id);
      if (!collection) throw new Error(`No collection with id ${collection_id}.`);
      await collection.addItems(items);
      return { collection_id, written: items.length };
    },
  ),
);

server.tool(
  "framer_add_redirects",
  "Add redirects — each one looks like {from:'/old', to:'/new'}. Removing a redirect is deliberately not exposed; do that in the editor. Dry-run unless FRAMER_ALLOW_WRITE=1.",
  {
    ...projectArg,
    redirects: z.array(z.record(z.any())).describe("Redirect definitions."),
  },
  writeTool(
    "add redirects",
    (a) => ({ redirects: a.redirects }),
    async (framer, { redirects }) => {
      const created = await framer.addRedirects(redirects);
      return { added: created.length, redirects: created };
    },
  ),
);

server.tool(
  "framer_agent",
  "Hand a design instruction to Framer's own in-project agent, e.g. 'build a pricing section matching the hero styling'. Use this for VISUAL composition — laying out and styling a page — which is the one thing code files cannot do well from the outside. It may come back asking for clarification. NOTE: this rides Framer's internal agent API, which is marked unstable and can change without warning. Dry-run unless FRAMER_ALLOW_WRITE=1.",
  {
    ...projectArg,
    prompt: z.string().describe("What the agent should build or change, in plain language."),
    page_path: z.string().optional().describe("Page to work on, e.g. '/pricing'."),
  },
  writeTool(
    "run framer agent",
    (a) => ({ prompt: truncate(a.prompt, 1000), page_path: a.page_path }),
    async (framer, { prompt, page_path }) => {
      const opts = page_path ? { pagePath: page_path } : undefined;
      const result = await framer.agent.startConversation(prompt, opts);
      return JSON.parse(truncate(JSON.stringify(result ?? {}), 20_000));
    },
  ),
);

// ── Publish tools (double-gated) ─────────────────────────────────────────────

server.tool(
  "framer_publish",
  "Publish the project. READ THIS: on a branch it updates that branch's deployment; on the main branch it publishes to staging IF staging is enabled, and otherwise goes STRAIGHT TO THE LIVE DOMAIN. Check framer_publish_status first. Dry-run unless BOTH FRAMER_ALLOW_WRITE=1 and FRAMER_ALLOW_PUBLISH=1.",
  projectArg,
  writeTool(
    "publish project",
    () => ({ note: "publish() — target depends on branch and whether staging is enabled" }),
    async (framer) => {
      const result = await framer.publish();
      return {
        deploymentId: result?.deployment?.id,
        status: result?.deployment?.status,
        hostnames: result?.deployment?.hostnames ?? result?.hostnames,
      };
    },
    { publish: true },
  ),
);

server.tool(
  "framer_deploy",
  "Promote an existing deployment to production domains — this is the step that puts a staged build in front of the public. Dry-run unless BOTH FRAMER_ALLOW_WRITE=1 and FRAMER_ALLOW_PUBLISH=1.",
  {
    ...projectArg,
    deployment_id: z.string().describe("Deployment id from framer_publish or framer_publish_status."),
    domains: z.array(z.string()).optional().describe("Specific domains. Omit for the project default."),
  },
  writeTool(
    "promote deployment to production",
    (a) => ({ deployment_id: a.deployment_id, domains: a.domains ?? "project default" }),
    async (framer, { deployment_id, domains }) => {
      const hostnames = await framer.deploy(deployment_id, domains);
      return { deployment_id, liveOn: hostnames };
    },
    { publish: true },
  ),
);

// ── Boot ─────────────────────────────────────────────────────────────────────

const shutdown = () => {
  void dispose().finally(() => process.exit(0));
};
process.on("SIGINT", shutdown);
process.on("SIGTERM", shutdown);

await server.connect(new StdioServerTransport());
