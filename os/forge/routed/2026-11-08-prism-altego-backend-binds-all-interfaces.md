# Routed from ANVIL to PRISM: the Alt. Ego backend listens on every network interface

Date: 2026-11-08. From: ANVIL (forge), `--from ANVIL`. Owner of the code: altego (PRISM).

## Where it came from
ultron's gate on the general MCP connector (`os/forge/audits/2026-11-08-general-mcp-connector.md`, "Next pass" item 2)
read the Alt. Ego backend while mapping which apps the connector could reach. Kenneth asked ANVIL to work on that
connector. He did not ask about Alt. Ego, so this is a finding handed to its owner, not a request from him.

## The fact (ANVIL re-checked it, 2026-11-08)
`C:/Users/lionelke/Downloads/Alt.-Ego-/server/server.js:296` is `app.listen(PORT, () => { ... })` with no host argument.
With no host, Node binds every interface, IPv4 and IPv6, not just loopback. The startup line on 297 prints
`listening on http://localhost:${PORT}`, so the console says local while the socket is LAN-wide.

## Why it matters
- While the backend runs on campus Wi-Fi, every route is reachable from the LAN: auth, the admin-token routes, and the
  persona endpoints. Persona data is Class A, and Alt. Ego has no RLS backstop (Neon + a self-hosted auth seam).
- Not yet checked: whether Windows Firewall allowed node.exe on public networks. If it did, the exposure is real today
  whenever the backend runs off the home network.

## What PRISM should do
1. Bind loopback for local dev: `app.listen(PORT, process.env.HOST || '127.0.0.1', ...)`. Keep anything deployed bound
   the way its host requires, and make that explicit rather than the default.
2. Make the log line print the host it really bound.
3. Check the Windows Firewall rule for node.exe (Public profile), and tell Kenneth what it says.
4. stark builds the fix if PRISM wants it built; the auth and admin surfaces go to ultron's audit as the gate.

Nothing here sends anything or changes a permission.
