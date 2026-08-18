# MCP gate — Exa search (`mcp.exa.ai`)

**Status: STAGED 2026-08-17. NOT in `.mcp.json`. Nothing is live.**
Per CLAUDE.md §6, a new MCP server is audited before it lands. This is the audit and the
staged config. Kenneth ratifies; see §8 for the one command that lands it.

Companion to `docs/enrichment-lane.md` — that lane READS URLs you already have; this is
what FINDS them.

---

## 1. What it is

`https://mcp.exa.ai/mcp` — Exa's hosted, remote MCP endpoint. Streamable HTTP, no install,
no npm package, no local process. Probed live 2026-08-17:

```
serverInfo: exa-search-server v3.2.1
protocol:   2025-06-18
auth:       none required for the default surface
```

**Not routed through `mcporter`.** Agent-Reach's install path adds `mcporter` as a global
npm middleman in front of this exact URL. That is one more unpinned dependency for zero
benefit — Claude Code speaks HTTP MCP natively, the same way `neon` is already wired.

## 2. Tool surface — measured, not assumed

Keyless default is **two read-only tools**:

| Tool | Params | What it does |
|---|---|---|
| `web_search_exa` | `query`, `numResults` | Neural/semantic web search returning cleaned content + highlights |
| `web_fetch_exa` | `urls`, `maxCharacters` | Page → clean markdown |

**The extended surface is key-gated, and this is the single best security property here.**
Requesting `?tools=company_research_exa,linkedin_search_exa,deep_researcher_start,crawling_exa`
returns **HTTP 401**. Without an API key the surface cannot be widened into research agents,
crawlers, or paid deep-research calls — not by us, not by a prompt injection, not by an
agent improvising. **Do not add an `EXA_API_KEY`.** Adding one silently unlocks all of it
and converts a $0 read lane into a metered one.

## 3. Why it's worth wiring — the measured result

The reason to take this is not "better search." It is that **Exa's index carries LinkedIn
profile content**, which is where every one of Kenneth's networking targets actually lives.

Live test, one query, no key:

> Query: *"Seton Hall Stillman School of Business finance alumni working in sales and
> trading at an investment bank"*
> Returned: a named Stillman **Mathematical Finance** graduate, now a **Convertible Bond
> Trader at Jefferies**, with prior **Equities Sales & Trading Summer Analyst** history —
> 8,093 chars of structured career detail.

That is a pirate/extro target profile, sourced in one call, from a cold semantic query. No
keyword search in the stack does this. It is the difference between the enrichment lane
being useful and being decorative.

## 4. The LinkedIn question — answered explicitly, not buried

**This does not violate the CLAUDE.md §6 LinkedIn rule.** That rule exists to prevent
account bans: no logged-in session, no cookies on disk, no automated action on Kenneth's
account. None of that happens here. We query a third-party search index and read what it
already crawled. It is ordinary search-engine use.

**But be honest about what it is:** LinkedIn profile data about real, named people is
reaching the stack via a third party, and it lands in files under `areas/network/`.
Three standing constraints follow:

- **Professional public information only.** Role, firm, education, career history, public
  writing. Nothing personal, nothing inferred, nothing about a private individual.
- **Index data is not truth.** Exa reports its own crawl date, not reality. Every fact
  reaches `confidence: unverified-public` in a dossier and must be confirmed before it is
  used in outreach. The enrichment lane already enforces this framing.
- **This is a research index, not a CRM.** It supports a person Kenneth is actually going
  to contact. It is not a licence to accumulate dossiers on people he isn't.

Jurisdiction (§9): cheap and reversible in under a minute — delete one `.mcp.json` entry.
That is `/decide`, not `/board`.

## 5. Data egress — the real cost

Every query egresses to Exa: **the subject's name, their firm, and Kenneth's targeting
intent.** The results come back carrying third-party PII.

Under §8's sensitivity gate this is **not** an LLM route — no prompt or output is being
sent to a non-Anthropic model, so the Class A rule is not engaged. It is a search API, the
same category as the `WebSearch` already in daily use. But recruiting queries are more
revealing than generic research: *"who from Seton Hall trades at Jefferies"* tells Exa
what Kenneth is building. Keep it to public professional research; keep client and
prospect names out of it — an Auctus prospect query would put a client-adjacent name in a
third party's logs, and that **is** Class A territory.

## 6. Audit findings

| Check | Result |
|---|---|
| Auth model | None required. No OAuth, therefore **none of the refresh-token rot that killed the hosted Vercel MCP.** |
| Credentials on disk | **Zero.** No key, no token, no config file. Nothing to leak or rotate. |
| Tool surface | 2 read-only tools. Extended surface 401s without a key. No write verb exists. |
| Local process / supply chain | **None.** No npm package, no binary, no postinstall. The entire local attack surface is an HTTPS call. |
| Version pinning | **FAILS §6 — see below.** |
| Rate limits keyless | **Unmeasured.** Assume they exist. Callers must fail soft. |
| Token cost | 2 tool schemas in every request prefix, fleet-wide. ~500 tokens/call; at ~30 headless calls/night ≈ **under $2/month.** Negligible — this is a 2-tool server, not a 30-tool one. |

### The one real finding: it cannot be pinned

CLAUDE.md §6 says pin the version, never float. **A hosted MCP endpoint is unpinnable by
construction.** It reported `v3.2.1` today; Exa can change the tool set, the schemas, or
the behaviour tomorrow with no notice and no version we control. This is the same
structural flaw that forced `jarvis-mcp-vercel` to be self-hosted.

**Why it's accepted here and was not there:** the Vercel MCP failed on *auth* — no refresh
token meant permanent re-login and impossible headless operation, a daily operational
wound. Exa has no auth to rot, no credential to expire, and no write verb to abuse. The
worst case of an unannounced upstream change is that a search returns nothing or the tool
vanishes — a **fail-soft degradation of a research nicety**, not a broken fleet.

**Accepted with a mitigation, not waved through:** `bin/enrich/exa-probe.ps1` records the
server version and tool list. Run it at the weekly review. **If the tool count is no longer
2, or a write/research verb has appeared, pull the entry that day** — a silently widened
tool surface is the actual risk, and it is the one thing here that could change without us.

## 7. Refused

- **No `EXA_API_KEY`** — key-gating is the control keeping this to 2 read tools (§2).
- **No `mcporter`** — an unpinned global npm middleman for an HTTP call we make natively.
- **Not granted to any send-verb agent.** Same boundary as the enrichment lane: research
  and enrichment read it; cruise/apex/paddock/spark/extro/pirate/hermes-mail do not.

## 8. To land it

```powershell
./bin/enrich/stage-exa-mcp.ps1 -Apply     # merges config/staged/exa.mcp.json into .mcp.json
```

Dry-run by default; `-Apply` writes. Restart Claude Code to pick up the server.
To reverse: delete the `exa` block from `.mcp.json`. That is the whole rollback.

**Kill condition:** the probe shows a tool count other than 2, or any write/research verb
appears, or a search returns PII beyond public professional information.
**Kill check:** 2026-09-14.
