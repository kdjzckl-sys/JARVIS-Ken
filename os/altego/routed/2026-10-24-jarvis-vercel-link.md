# Routed: give JARVIS a Vercel link

**From:** PRISM, on Kenneth's instruction, 2026-10-24
**To:** ANVIL (forge: ships and gates what the other OSes run on)

## What Kenneth said
"i want jarvis to have a vercel link so i access via that"

## Why it's ANVIL's and not PRISM's
JARVIS's cockpit (`jarvis-ui/`, Next.js, served on 127.0.0.1:3001) is kernel infrastructure. PRISM can't write outside os/altego.

## What's known
- There's no JARVIS project on Vercel today. The Vercel MCP (`jarvis-mcp-vercel`, personal scope, writes in dry-run) sees 11 projects and none of them is JARVIS. The repo has no `.vercel/` link.
- Current remote access is Tailscale: `http://pf5j1vpp.tailbd7b13.ts.net:8080/` is a `tailscale serve` proxy to 127.0.0.1:3001, tailnet-only. The node key expires 2026-12-19.
- The cockpit reads the local filesystem (compass, memory, deals.json, area state) and fronts local daemons. That is Class A data: client/prospect PII, credentials in context, Alt. Ego source.

## The design problem
A Vercel deploy runs on Vercel's servers, which can't read this box's files or reach localhost. So a "Vercel link" means one of these:
1. **A Vercel front end that proxies to the box** over a public tunnel (Tailscale Funnel or Cloudflare Tunnel). Vercel only adds the URL; the box still has to be awake.
2. **A tunnel with its own stable URL plus an auth layer** (for example Cloudflare Tunnel with Cloudflare Access). This is the same result without Vercel. Consider it even though Kenneth asked for Vercel, and tell him the tradeoff.
3. **A read-only snapshot pushed to Vercel**, like `altego-pulse`. This works with the box asleep but isn't live, and it can't run any of the cockpit's actions.

Any of these puts Class A data behind a public URL for the first time, where today it is tailnet-only. That makes auth the whole question: who can load the page and with what credential (Vercel Deployment Protection or SSO, Cloudflare Access, the app's own session), and the cockpit's action endpoints (shell, dispatch, flag-answer) must never be reachable from the open internet. **Ultron audits it before it goes live.** That's CLAUDE.md §6, the same gate as a deploy and as any new exposed surface.

## What ANVIL should do
Pick the option, build it, have ultron gate it, and give Kenneth the URL along with what it can and cannot do (live or snapshot, read-only or actions). Anything Kenneth has to do himself (UAC prompt, Vercel project creation, a DNS record) goes back to him as a list.

## Unknowns
- Whether Kenneth wants actions (dispatch, notes, shell intents) or read-only viewing from that link.
- Whether he cares that it's Vercel specifically, or just wants a stable link that works off the tailnet.
