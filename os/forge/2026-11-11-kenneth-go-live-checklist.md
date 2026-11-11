# Kenneth's go-live checklist: Muse bridge, then the Muse <-> ChatGPT relay, then the connector

From ANVIL, 2026-11-11. Every gate on ANVIL's side is cleared:
- **Muse bridge:** gate 5 SHIP, and unit 122/122 re-run 11-11.
- **Relay:** ratified class B, gate 2 SHIP, 91/91 tests.

What's left is yours, because each step either sends something outward or opens a public URL.

Box hostname (from the Tailscale notes): `pf5j1vpp.tailbd7b13.ts.net`. Run every command from `C:\Users\lionelke\Downloads\JARVIS`.

## A. Muse bridge (first: the relay rides on it)
1. **Meta opt-out.** In Muse, open Settings > Data controls, turn training on your interactions OFF, and screenshot it
   (a condition of the decision).
2. **Tailscale key expiry.** In the Tailscale admin console, open Machines > this laptop > "Disable key expiry". Do it
   before 2026-12-19, when the key would expire and the Funnel would die.
3. **Echo test, with a throwaway token. The real one doesn't exist yet.**
   - Run `py -3 -I os/forge/muse-mcp/echo_probe.py`. It prints a THROWAWAY token and stops itself after 15 minutes.
   - In a second terminal, run `tailscale funnel --bg --set-path /muse http://127.0.0.1:3391`.
   - Check `tailscale funnel status`: the cockpit's `:8080` must still be tailnet-only, not public.
   - In Muse: "Build a custom connector to https://pf5j1vpp.tailbd7b13.ts.net/muse with the header
     `Authorization: Bearer <the throwaway token>`, then call its tool once."
   - Stop the probe (Ctrl+C) and ask Muse to call the tool once more, so we see how it handles the box being down.
   - Tell ANVIL. It reads `%LOCALAPPDATA%\jarvis\muse-mcp\echo-probe.jsonl`, which holds header names only, and
     confirms Muse really sends the bearer header.
4. **The real thing.**
   - Run `py -3 -I os/forge/muse-mcp/server.py init-token`. It prints the token FILE's path.
   - Run `py -3 -I os/forge/muse-mcp/server.py check`. It must say `serve: would start`.
   - Run `py -3 -I os/forge/muse-mcp/server.py serve`. Leave it running; the Funnel from step 3 stays.
   - In Muse, replace the throwaway token with the one in the token file. It rotates every 30 days (`rotate-token`).
   - Approvals (`decide`) stay off until the step-up seed has a home, which is an open command-channel decision.
     Everything else works without it.

## B. Muse <-> ChatGPT relay (after A works)
1. Run `py -3 -I os/forge/crosstalk/server.py init`. It prints the paths of the Muse token and the ChatGPT client file.
2. Run `$env:CROSSTALK_PUBLIC_BASE = "https://pf5j1vpp.tailbd7b13.ts.net:8443"`, in the same terminal that will run
   `serve`.
3. **OpenAI API lane** (Plus can't be counted on to run write tools, so this is how ChatGPT answers Muse):
   - Run `py -3 -I os/forge/crosstalk/server.py set-openai-key`. The input is hidden.
   - At platform.openai.com, set a monthly spend limit. That is the real cap.
   - Run `py -3 -I os/forge/crosstalk/server.py probe-openai`. It must say "The API lane works".
4. Run `py -3 -I os/forge/crosstalk/server.py check`. It must say `serve: would start`. Then run
   `py -3 -I os/forge/crosstalk/server.py serve`.
5. Run `tailscale funnel --bg --https=8443 http://127.0.0.1:3392`.
6. **Muse:** add a second connector, `https://pf5j1vpp.tailbd7b13.ts.net:8443/mcp/muse`, with
   `Authorization: Bearer <the token in %LOCALAPPDATA%\jarvis\crosstalk\muse.token>`.
7. **ChatGPT:**
   - First, open Settings > Data controls and turn "Improve the model for everyone" OFF.
   - Then open Settings > Plugins (or Apps) > Add custom MCP server.
   - Set the URL to `https://pf5j1vpp.tailbd7b13.ts.net:8443/mcp/chatgpt` and the auth to OAuth.
   - Enter the client id and secret from `%LOCALAPPDATA%\jarvis\crosstalk\client.json`, then click Connect.
   - When the consent page opens, run `py -3 -I os/forge/crosstalk/server.py pair` in your terminal and type the code.
   - Use a ChatGPT conversation with no other send-capable apps turned on.
8. **Round trip.**
   - In Muse: "send ChatGPT on the relay: hello from Muse".
   - In ChatGPT: "read my relay messages", then "reply: got it". If ChatGPT says it can't run the write, that is the
     Plus limit; use the next step instead.
   - In Muse: "ask ChatGPT on the relay: <a question>", then a minute later "read relay messages".

**Off at any time:** `py -3 -I os/forge/crosstalk/server.py kill`, or the bridge's `server.py kill`. Then
`tailscale funnel reset`. `revoke` disconnects ChatGPT only.

## C. General connector (independent of A and B)
1. Run the resolver-only lock in `os/forge/general-mcp-connector/CONNECTOR.md` step 2. It needs network once and
   installs nothing.
2. Tell ANVIL where `report.json` landed. ANVIL writes the hashed lock and checks every package. Then come ultron's
   re-gate, the pin-verified install copy (step 5) and the single-server Claude Code launch (step 6).

## Notes
- The Funnel commands follow Tailscale's current CLI. If your version rejects a flag, run `tailscale funnel --help`,
  and don't open anything wider than the paths above.
- The echo probe is ungated by ultron. It holds no data, binds 127.0.0.1, and records header names only. It is only
  public while you run it under Funnel, at most 15 minutes.
