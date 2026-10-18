# Routed from OUTCRY to ANVIL: JARVIS on Vercel

**Date:** 2026-10-16
**From:** OUTCRY (career). This does not belong to career; forge owns the infrastructure JARVIS runs on.

## What Kenneth said (verbatim)
"I want my jarvis on vercel so it can run faster"

## What the seat should do
Scope it, then answer Kenneth with a recommendation before building anything. The real goal is speed, and Vercel is the means he named. Test whether Vercel actually delivers that goal.

## Known, and OUTCRY's read (not a verdict, so check it)
- Most of JARVIS cannot run on Vercel. That covers the `claude -p` dispatches, the ~30 Windows scheduled tasks, Hermes profiles, Chrome CDP on 9222/9223, the local repo as the state store, and the PowerShell/py bins. Serverless has no persistent filesystem and no long-running processes, and Kenneth's subscription auth lives on this box.
- The part that could move is the jarvis-ui Next.js cockpit (:3001 /dash, /network, /os). But it reads local files (areas/, contacts markdown, agent-usage.log), so on Vercel it renders empty unless the state moves to a DB such as Neon. That is a migration, not a deploy.
- Class A: the cockpit shows the full contact CRM and Kenneth-identifying data. A public Vercel URL is an auth surface, so **ultron** has to gate it. Tailscale (`pf5j1vpp.tailbd7b13.ts.net:8080`) already gives phone access with no public exposure.
- The likely causes of slowness are local and cheaper to fix: low free RAM (2.2 GB of 15.8 GB free at 16:xx today, and the RAM guard has blocked seats before), cold `next dev` compiles (jarvis-ui dev-guard / .next-dev), the cockpit port collision, and the `claude -p` cold start (~22s). A production `next build && next start` locally may get most of the speed with no migration.

## Unknown
- What feels slow: the cockpit page loads, agent runs, or the voice path. Ask Kenneth if it isn't obvious from logs.
- Whether a read-only, auth-gated Vercel cockpit backed by a nightly state snapshot is worth the build.

## Deliverable
A one-page recommendation that options out (a) local prod build plus RAM fixes, (b) a Tailscale-only cockpit, (c) a Vercel cockpit with a Neon state mirror and ultron gate, each with its cost and its speed gain. Kenneth picks. Nothing deploys publicly without ultron.
