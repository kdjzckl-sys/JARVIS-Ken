# Trading Floor → public Vercel deploy (routed by OUTCRY to ANVIL)

**Kenneth, 2026-10-20 (his words):** "I want you to create a post about the trading game that we're creating. So we can get traders, etc. on it, get some feedback on it. I want you to put the trading game on Vercel."

## What ANVIL should do
1. Deploy `C:\Users\lionelke\Downloads\trading-floor` (origin github.com/kdjzckl-sys/trading-floor, main @ f05cc5d, working tree clean as of 2026-10-20) to Vercel as a public preview/production URL that traders can open without logging in.
2. Gate it first (ultron, per CLAUDE.md §6): a public URL is a new attack surface. Look specifically at:
   - `/api/market` is a server proxy to Yahoo. In public, that's an open relay anyone can hammer, and Yahoo may block Vercel egress IPs. Rate-limit it, and confirm Live/Replay still work from Vercel. If they don't, ship Simulated + Replay from bundled bars and say so.
   - Nothing under `data/` that is not ours to redistribute (LOBSTER raw samples are gitignored, ~110MB; confirm none ship).
   - No keys in the client bundle.
3. Add a feedback path a stranger can use (a short form or mailto link to kenneth.lionel@student.shu.edu). Nothing auto-sends.
4. Report back: the URL, which price modes work in prod, and anything held.

## Known / unknown
- Known: Next 15.5.19, React 19, node >=22; 310 tests; no `.vercel/` link yet. ANVIL's 10-17 UI-redo brief is at os/forge/ventures/trading-floor/2026-10-17-ui-redo-brief.md (it branched off `derivatives-desks`; confirm which branch is the one to ship).
- Unknown: which Vercel account/team to deploy under (the self-hosted Vercel MCP is wired, see memory project_vercel_mcp_no_refresh_token).
- OUTCRY is drafting the LinkedIn post (os/career/posts/2026-10-20-trading-floor.md) with a `<URL>` placeholder. It won't go out until the URL exists.
