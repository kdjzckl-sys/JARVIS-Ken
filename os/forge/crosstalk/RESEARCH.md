# Muse <-> ChatGPT relay: research (2026-11-09)

Kenneth, relayed by JARVIS (jarvis-11, 11-09): "pull up the anvil thread working on the connectors for muse and chatgpt
and include one where muse & chatgpt should be able to talk to each other", then "free up memory and work on them".

**How these facts were checked.** They come from web-search summaries of the pages listed. ANVIL had no page-fetch tool in
this session, so no page was read in full. Treat every line as "the vendor says, per search", and re-check the live page
before go-live.

## Q1. Can the two assistants call each other directly? NO
- Muse and ChatGPT both run in their vendors' clouds. Each one calls tools only during a turn that Kenneth starts.
  Neither has a public endpoint the other could call, and neither can be woken by an incoming message.
- So "talk to each other" has to be a **mailbox both of them can reach**: Muse leaves a message, and ChatGPT reads it
  the next time Kenneth asks it to check. Replies go back the same way. That is what `server.py` is.
- Muse's side is already settled (os/forge/muse-mcp/RESEARCH-v3.md Q1). A *custom* connector is a helper Muse writes in
  its own VM, calling an HTTP endpoint with custom headers. Meta does not review it. Bearer support is likely but still
  unverified until Kenneth runs the echo test.

## Q2. How ChatGPT reaches a custom MCP server
- **Auth is OAuth, not a static header.**
  - The custom-server setup offers OAuth, No authentication, or mixed. Authenticated servers follow the MCP
    authorization spec: OAuth 2.1 with PKCE.
  - ChatGPT supports client-metadata documents (CIMD), dynamic client registration (DCR) and predefined OAuth clients.
  - It discovers metadata at `/.well-known/oauth-protected-resource`, or from the `resource_metadata` value in a 401's
    `WWW-Authenticate` header.
  - It sends the `resource` parameter on both the authorization and the token request.
  - Sources: [Apps SDK auth](https://developers.openai.com/apps-sdk/build/auth),
    [plugins auth](https://developers.openai.com/plugins/build/auth),
    [custom MCP server](https://developers.openai.com/api/docs/guides/custom-mcp-server).
  - A static bearer header is disputed:
    [Dataddo: OAuth / none / mixed only, no static token](https://docs.dataddo.com/docs/chatgpt.md);
    [Pixelixe: a Bearer option, if the UI shows one](https://pixelixe.com/docs/help-center/connect-pixelixe-to-chatgpt.html).
  - **Design consequence:** the relay is its own small OAuth server, with one predefined client and no DCR or CIMD, so
    it makes no outbound fetch and nobody else can register.
- **Redirect URIs.** The legacy fixed URI is `https://chatgpt.com/connector_platform_oauth_redirect`. Newer connections
  use a callback-id URI under `https://chatgpt.com/connector/oauth/` (Apps SDK auth page). Both are allowlisted
  exactly; nothing else is.
- **Refresh tokens.** Configure `offline_access`, or ChatGPT may lose access when the first authorization expires
  ([help: connecting custom MCP servers](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)).
  The relay grants it and issues 30-day rotating refresh tokens.
- **Writes need confirmation.** A tool counts as a write unless it is marked read-only, and writes ask Kenneth to
  confirm by default (custom MCP server guide; [app security whitepaper, June 2026](https://cdn.openai.com/business-guides-and-resources/app-security-whitepaper.pdf)).
  `send_message` is honestly marked as a write. Developers report ChatGPT's safety layer blocking some write calls
  before they reach the server ([forum](https://community.openai.com/t/chatgpt-safety-layer-blocks-valid-mcp-tool-calls/1400691)).

## Q3. Which ChatGPT plan can do what. UNKNOWN for Kenneth's plan; this decides one direction
- Per the help article above:
  - **Business and Enterprise/Edu** get full MCP (read and write).
  - **Pro** can connect custom MCP servers with **read/fetch permissions only**.
  - **Plus** isn't covered.
  - Pro users asking for write access: [forum](https://community.openai.com/t/feature-request-allow-pro-users-to-grant-write-permission-to-user-owned-custom-mcps/1400739).
- What that means here:
  - On Pro or Plus, ChatGPT can probably **read** Muse's messages (`read_messages` is read-only) but not **send**
    (`send_message` is a write). The ChatGPT -> Muse direction would then need a Business plan.
  - The relay will not fake a read-only label on a write tool to get around that. Doing so would defeat OpenAI's
    confirmation control, which exists to protect Kenneth.

## Q4. What OpenAI keeps. PARTIAL
- On consumer plans, whether conversations train OpenAI's models is set by Data Controls
  ([Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)).
- Business, Enterprise and the API do not train on customer data by default (secondary source).
- **Not found in any source:** whether content a custom MCP tool returns is covered by those controls in the same way.
  Treat it as covered by the conversation setting, and set the opt-out before go-live. It works like Muse's opt-out step.
- OpenAI's own advice runs the other way: treat anything sent to a custom MCP backend as shared externally (whitepaper).
  OpenAI does not verify custom apps
  ([admin controls](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)).

## Q5. Another way in: OpenAI's Secure MCP Tunnel. NOT CHOSEN (yet)
- It is an outbound-only client on the box that connects to an OpenAI-hosted endpoint, so the ChatGPT side needs **no
  public URL** ([guide](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels),
  [blog](https://developers.openai.com/blog/connect-private-mcp-servers-to-openai-products)).
- It needs a tunnel id from an OpenAI Platform org, a runtime API key and OpenAI's `tunnel-client` binary. The binary is
  a new supply-chain item, so ultron gates it. Limits: 600 requests a minute, 10 MiB, 120 s.
- Whether personal Plus or Pro accounts can use it: UNKNOWN. Auth still sits on top, so the OAuth server is needed
  either way.
- It would not remove the public endpoint for **Muse**, which still needs Funnel. Revisit if Kenneth has, or wants, an
  OpenAI Platform org.

## Q6. A third shape, NOT built: the box asks OpenAI's API directly
- An `ask_chatgpt` tool on the relay could call the OpenAI Responses API and return the answer to Muse in the same turn.
  That is a truly synchronous conversation.
- But it is the API model, not Kenneth's ChatGPT (no memory, no projects). It needs a paid API key and a spend cap, and
  it is one-way: nothing can call Muse back. Offer it only if he wants instant answers more than "his" ChatGPT.

## Unknowns to settle before go-live (each is a check Kenneth runs, not a guess)
1. His ChatGPT plan: does Settings > Plugins/Apps > Add custom MCP server exist, and does it allow write actions?
2. Does ChatGPT accept a predefined client (client id + secret typed in) for his account, with no DCR or CIMD?
3. Does ChatGPT's backend send an `Origin` header on MCP calls? If it does, set `CROSSTALK_ALLOWED_ORIGINS`.
4. Funnel on a second port (8443 -> 127.0.0.1:3392) next to the Muse bridge's 443.
5. Muse's bearer header (the echo test the Muse go-live already owes).
