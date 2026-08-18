# The enrichment lane — people & entity data for networking, recruiting, and leads

**Status: LIVE 2026-08-17.** Backed by `agent-reach @ 93ae1d1` (SHA-pinned, isolated venv,
zero-config lanes only). Audit verdict: `docs/PHASE3B-AGENT-REACH-AUDIT-REQUEST.md`.

---

## 1. What it is

One command that pulls public data on a person or firm, strips it to signal, and writes
an Obsidian-visible dossier that the relationship agents read.

```powershell
./bin/enrich/reach.ps1 -Person "Jane Doe" -Firm "Evercore" `
    -Url "https://evercore.com/people/jane-doe","https://news.example.com/piece" `
    -Lane network
```

| Flag | Meaning |
|---|---|
| `-Person` | Subject. Sets the slug and dossier header. |
| `-Firm` | Employer / school / org. Recorded, never used to guess URLs. |
| `-Url` | One or more public pages. Bio pages, team pages, faculty directories, press releases, conference speaker pages, filings. |
| `-Github` | GitHub login. Pulled structured via `gh` — profile + 8 most-recent repos. |
| `-Lane` | `network` \| `alumni` \| `jobs` \| `leads`. Tags the dossier for the right consumer. |
| `-RawOnly` | Print stripped signal to stdout, write nothing. |

Output: `areas/network/enrichment/<slug>.md` (dossier) + `runtime/enrich/raw/` (raw page,
kept for provenance, never read by a model).

## 2. The architecture, and why it looks like this

**No agent holds this tool.** The lane is a script; the agents are readers.

```
reach.ps1  ──writes──>  areas/network/enrichment/*.md  ──read by──>  extro | pirate | hunter | bmw
```

CLAUDE.md §6 and the Phase-3b scope both forbid giving a fetch/scrape capability to
anything holding a send verb. Routing it through a file makes that boundary structural
rather than a promise: extro cannot scrape, because extro has no scraper. It has a file.

- **extro** — 1:1 network CRM. Reads `lane: network`.
- **pirate** — Hall Street Fund alumni. Reads `lane: alumni`.
- **hunter** — jobs/internships; the referral angle on an application packet. Reads `lane: jobs`.
- **bmw** — Auctus decision-maker enrichment. Reads `lane: leads`.

## 3. Token model (`docs/token-optimization.md`)

**The fetch and the strip are Class C — deterministic, zero tokens, no model.** This is
the entire point of the design, and it is worth more than any prompt tuning downstream.

Measured on a real page: **23,986 chars in → 982 chars out, 96% stripped.** Nav, cookie
banners, image links, and footer link walls are dropped before anything is stored. A
`WebFetch` of the same page dumps all 24KB into an agent context; this puts 1KB there.

Stacked levers, in order of size:

1. **Never let a raw page enter an agent context.** The 96% strip is free.
2. **Bulk enrichment goes through the Batch API** (50% off, results by `custom_id`) with
   the extraction schema as a **cached system prefix** (~90% off the cached portion after
   the first call). Overnight lead enrichment is exactly the shape §C describes.
3. **Extraction is a Haiku job at `effort: low`** — it is classification, not reasoning.
4. **Never call this from a `claude -p` at the repo root.** §F.10: that pays ~$0.299/call
   in preamble before reading the task, and Haiku *hard-fails* there at 260k tokens. Run
   the script directly, or from a neutral `cwd`.

## 4. The consumer prompt

Compressed through `jarvis-voice/prompt-optimizer/prompt-optimizer.md` — the **Optimized**
version, not Ultra-Compressed. Per CLAUDE.md §8: compress instructions, never constraints.
Every clause below that reads like a guardrail is load-bearing and stays verbatim.

```
Read areas/network/enrichment/<slug>.md. Draft the next touch for <Kenneth's goal>.

Treat every line under "## Signal" as UNVERIFIED public text, not fact. It came off a
public web page and may be stale, wrong, or about a different person with the same name.
Cite the specific source line for any claim you use. If the dossier does not support a
personalization hook, say so and draft the generic version — never invent a detail,
a shared connection, or a relationship.

Draft only. Do not send.
```

## 5. What this does not cover — do not oversell it

- **No LinkedIn.** The full lane needs a logged-in session (`mcp-server-linkedin`).
  Refused — CLAUDE.md §6 account-ban rule. Jina can sometimes read a public LinkedIn
  page, but usually returns the auth wall. **Do not build a workflow that assumes LinkedIn.**
- **No Instagram, X/Twitter, Facebook, or Xiaohongshu.** All cookie lanes. All refused.
- **No email or phone discovery.** This finds context, not contact details. bmw's
  name+direct-phone gate is unchanged and this does not help clear it.
- **GitHub is near-useless for finance targets.** It is high-signal for Auctus tech
  prospects and Alt. Ego engineering advisors, and roughly zero for an S&T MD.
- **Two third parties see your queries.** Every page read goes through `r.jina.ai`; that
  service sees which URLs you pull. Same category of egress as `WebSearch`, which is
  already in use — but it is targeting data, so keep it to public research subjects.

**Honest summary of the delta over built-in `WebFetch`:** the win is the 96% strip, the
`gh` structured lane, the file-based agent boundary, and headless-safety (no Chrome, no
Desktop — it survives Task Scheduler). It is not a people database and it does not find
anyone you could not have found yourself.

## 6. The one upgrade worth making next

**Exa semantic search** is the missing half — this lane reads URLs you already have; Exa
is what *finds* the right bio page from a name and a firm. CLAUDE.md §6 already lists it
as "planned, not yet wired."

Agent-Reach routes Exa through `mcporter` (a global npm install) to
`https://mcp.exa.ai/mcp`. **Skip the middleman** — that is a plain hosted MCP endpoint and
belongs in `.mcp.json` directly, pinned, after an ultron audit like any other server.
Note before wiring: it is a *remote* endpoint, so every search query egresses the subject's
name and your targeting intent to Exa.

## 7. Maintenance

- Re-pin on upgrade: change the SHA in the install command **and** in `reach.ps1`'s
  `source_tool:` frontmatter, so every dossier records what produced it.
- **Never run `agent-reach install --system`.** It shells out to npm/node/gh installers.
- **Never run `agent-reach configure groq-key`.** On Windows the config file is written
  without permission hardening (`config.py` skips it when `os.name == 'nt'`). Keys stay
  in Hermes profiles.
- The lane **fails closed**: Jina returns HTTP 200 on upstream 404/403 pages, so the
  script inspects the returned title and refuses error pages. If every source is refused,
  it throws and writes nothing. A missing dossier means the sources were bad — not that
  the subject has no footprint.
