---
date: 2026-11-18
owner: auctus (TORQUE)
source_posts:
  - https://www.instagram.com/p/Dfm5F5_jqWg/ (@sebastianhardy_, "7 free repos turn you into a real-life Tony Stark")
  - https://www.instagram.com/p/Df1kgaJPtN3/ (@samgwinsbury, "A 20-second hack to start signing more clients from LinkedIn")
input: os/auctus/research/2026-11-18-social-intel.md (the post finder's read of both posts)
method: GitHub REST API (unauthenticated, read-only) for stars, license, default-branch last commit, pulled 2026-11-18 about 06:00 UTC. LICENSE files read raw. READMEs and Chatwoot's help center read via WebFetch. Nothing installed, cloned, starred or forked.
rule_held: CLAUDE.md §6. No new tool lands before ultron's supply-chain audit. Nothing touched LinkedIn.
---

# Seven repos and one LinkedIn hack: what's real, what's already covered, what's worth an audit

## Bottom line

The Stark carousel is a generic small-business stack. Kenneth's stack already covers five of its seven steps: the clone, the site, the ads, sales-to-signature and invoicing. A sixth step, the AI CEO, overlaps JARVIS itself, and the post's version of it breaks two of the §6/§8 rules. **The one step with no coverage is the AI support inbox (step 4, almost certainly Chatwoot).** That step also maps straight onto two of the four leaks reviewmine diagnoses: "nobody called back" and "nobody explained." It's the only one worth an ultron audit, and it would be audited as something Auctus deploys for a client, not as a JARVIS tool.

The LinkedIn hack (Promise, Proof, Packaging) is a one-time manual edit, so it doesn't break the LinkedIn rule. But its target slot, the personal headline, is already decided: Kenneth chose markets-first on 11-04, and OUTCRY vetoes any headline without a markets signal. The Proof slot also has nothing true to put in it yet. So extro applies the formula to invite notes, first DMs and the Auctus company Page tagline, not to his headline.

---

## 1. The Stark repos

### What the post actually names

**Only one repo is named in the post: Paperclip**, which is visible in the step-7 app UI. Step 3 carries "Made by HeyGen." The slides, caption and comments print no other names and no GitHub URLs. The real list sits behind the comment-to-DM gate. Kenneth commented STARK on about 11-15, so the links are probably in his IG DMs from @sebastianhardy_. That thread is still unopened, because opening it sends a read receipt, and that's Kenneth's call.

A web search turned up **no published list from the creator**: "sebastianhardy_ STARK 7 GitHub repos", and "Sebastian Hardy" with the candidate repo names. So steps 1-6 below are **identifications by star count and demo UI, not names from the post**. Each one carries its evidence. The slide counts were captured on or before about 11-11, and the API counts are a week later.

| # | Step on the slide | Slide stars | Candidate repo | Stars 11-18 | How sure |
|---|---|---|---|---|---|
| 1 | Clone any app, site or game | 27.8K | [storytold/craft-anything](https://github.com/storytold/craft-anything) | 36,009 | **Weak to moderate.** Its description reads "understand how any software works, and craft your own." Created 10-31, so a jump from 27.8K to 36.0K in a week fits a repo that's 18 days old. The README doesn't mention the Microsoft Office demo. It does belong to the ArtCraft suite, which has "WordCraft" and "GridCraft" sibling apps, and that may be what the demo showed. Alternatives: JCodesMore/ai-website-cloner-template has 39,404 stars, but it's websites only, and it would have needed about +11.6K stars in a week, which is unlikely for an 8-month-old repo. "Reverse Engineer Anything (REA)": no repo found. |
| 2 | Paste a link, get the site | 28.9K | [firecrawl/open-lovable](https://github.com/firecrawl/open-lovable) | 28,924 | **Strong.** The star count matches to three significant figures, and the purpose matches. |
| 3 | Video ads from a prompt, to MP4 | 82.6K | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 86,109 | **Strong.** The slide says "Made by HeyGen." The repo is HeyGen's agent-native video renderer, growing about 3.5K a week. |
| 4 | AI support on chat, email and WhatsApp, with handoff to you | 39.6K | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | 40,073 | **Moderate.** The star count fits, and the omnichannel inbox with human handoff is Chatwoot's core. |
| 5 | Pipeline → quote → e-sign → order | 55.7K | [odoo/odoo](https://github.com/odoo/odoo) | 55,884 | **Strong.** The star count fits, and the demo is Odoo's CRM kanban. |
| 6 | Invoices, quotes, recurring billing via Stripe or PayPal | 10.6K | [invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja) | 10,603 | **Strong.** The star count matches exactly, and the demo is Invoice Ninja's UI. |
| 7 | AI CEO hires an AI CMO and CTO | 113K | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 114,624 | **Confirmed.** The name is visible in the slide's UI. |

### Facts per repo

| Repo | What it does | License | Last commit (default branch) | Runs on |
|---|---|---|---|---|
| craft-anything | Study an app → build a new version → check it against the original → ready. About 320 tools exposed as CLI and MCP. Clean-room mode by default; Deep mode reads code and uses Ghidra. Early alpha. | MIT or Apache-2.0 (dual). ArtCraft trademarks excluded. | 2026-11-18 | Rust 1.97+, a signed-in coding agent (Claude Code is primary), an optional fal.ai key |
| open-lovable | Scrapes a URL with Firecrawl and rebuilds it as a React app through chat. "An example app made by the Firecrawl team." | MIT | 2026-10-09 (about 6 weeks quiet; 106 open issues) | A **required** Firecrawl key, one LLM key (Gemini, Anthropic, OpenAI or Groq), and a Vercel Sandbox or E2B |
| hyperframes | Write HTML, render a deterministic MP4. Headless Chrome via Puppeteer plus FFmpeg. Has a Claude Code plugin and skills. | Apache-2.0 | 2026-11-18 | Node 22+, FFmpeg. No HeyGen key needed for local renders. |
| chatwoot | Open-source omnichannel help desk: live chat, email, WhatsApp, and more, with agents and handoff. An Intercom/Zendesk alternative. | **MIT core.** `enterprise/` is under its own license. **The "learns from your docs" AI (Captain) isn't in the free Community Edition.** Chatwoot's help center puts it in the paid Premium/Enterprise self-hosted plans, and it runs on your own **OpenAI** key (defaults gpt-4.1-mini / gpt-5.2; an OpenAI-compatible endpoint is optional). | 2026-11-18 | Rails, Postgres, Redis, workers. A server app, not a CLI. |
| odoo | Full ERP: CRM, sales, quotes, invoicing, inventory and more. | LGPL-3.0 (Community). Some apps are Enterprise-only; check which ones the demo used before quoting it to anyone. | 2026-11-18 | Python and Postgres. A large deploy. |
| invoiceninja | Invoices, quotes, recurring billing, expenses, client portal, Stripe/PayPal. | **Elastic License 2.0**: source-available, not OSI. **It bars offering the software to third parties as a hosted or managed service.** | 2026-10-18 (other branches pushed 11-16) | Laravel/PHP |
| paperclip | Self-hosted control plane for agent "companies": org chart, tasks, goals, per-agent budgets, a governance dashboard. | MIT | 2026-11-18 | Node 24.11+, embedded Postgres. Quickstart is `npx paperclipai@latest onboard`. **Telemetry is on by default.** Orchestrates Claude Code, Codex, OpenClaw, Gemini CLI, Hermes, Grok and others. |

### What Kenneth's stack already covers

**From CLAUDE.md §6 and §7:**
- **Connectors:** Gmail (hermes-mail, drafts only), Google Drive and Calendar, Supabase, Canva, M365.
- **Browser:** playwright MCP for headless work, Claude-in-Chrome for interactive work, and LinkedIn always interactive through extro.
- **Computer use:** last resort only.
- **Surface owners:**
  - web research: mercedes, bugatti and ford (Exa and Firecrawl MCP are planned, not wired)
  - design: pagani, midas and aston, through Canva
  - quant: kenny
  - security gate on every new MCP or plugin: ultron
- **Plugins:** claude-code-setup and frontend-design.
- **Skills:** task-observer.
- **Deliberately not installed:** OmniRoute, Headroom and claude-mem.

**On disk beyond §6-§7:**
- jarvis-reels (Remotion) and the reels-lab ffmpeg pipeline
- the Auctus client portal at :3042: in-house ESIGN signing, live Stripe Checkout, deliverable sign-off, client messages
- the Lambo `/pipeline` board over deals.json, with auto-priority and per-card call scripts
- `os/auctus/ledger/ledger.py`
- the static Auctus site on Vercel, hand-built with Claude Code
- the JARVIS kernel: 5 OSes, chairman, `route.py`, `spawn.py`, the agent comms bus, the :8350 loop dashboard and `/usage` budgets

| Step | Already covered by | What the repo would add |
|---|---|---|
| 1 Clone app | Claude Code with frontend-design | A structured study/build/check loop. It isn't Auctus's business. It's an IP-risk surface ("only software you own or may examine"). Deep mode runs agents and npm install scripts with your permissions. |
| 2 Clone site | Claude Code with frontend-design. The site already exists. | Speed on throwaway mock-ups. Cost: three outside services (Firecrawl, an LLM API, a sandbox) that each receive page content and prompts. |
| 3 Video ads | jarvis-reels (Remotion), the reels-lab ffmpeg pipeline, and the Canva, Higgsfield and Adobe connectors | HTML authoring with no bundler, and Apache-2.0 instead of Remotion's source-available license. It's the same headless-Chrome RAM profile, so it doesn't fix the "Remotion out at about 1 GB free" problem. **The reel bottleneck is posting, not rendering:** 305 Auctus reels with 0 posted (10-09), and 13 LinkedIn posts with 0 posted (11-12). |
| 4 AI support | **Nothing.** The portal's messages are Auctus-to-client, not a client's customer inbox. | **The one real gap.** An omnichannel inbox Auctus can stand up *for a client*. It's the delivery surface for reviewmine's callback fix (text-back, after-hours flow) and explanation fix (status texts, job summaries). |
| 5 Pipeline to e-sign | Lambo `/pipeline`, deals.json, and the portal's ESIGN | Possibly the "quote changed" leak fix (approved written quotes, change orders) for a client. But a full ERP is a hard sell to a 5-truck plumber who already runs Jobber-class software. |
| 6 Invoicing | The portal with live Stripe Checkout, plus ledger.py | Nothing for Auctus's own books. ELv2 rules out Auctus hosting it for clients. |
| 7 AI CEO | The JARVIS kernel itself | **Net negative.** It's a second control plane competing with the kernel. `@latest` in the install path breaks the §6 pin rule. Telemetry is on by default. Its value is mixing Codex, Gemini, OpenClaw and others under one dashboard, which is the vendor mix §8 bars for Class A work (all 13 production loops are Class A). |

### Ranked by real value to Auctus (north star: qualified calls per week)

1. **Chatwoot. High.** It's the only uncovered capability, and it's sellable: two of reviewmine's four leaks are the fixes it delivers, so the diagnosis card can end in a concrete build. Caveats:
   - The free part is the inbox. The AI part is paid on self-hosted installs.
   - The AI part defaults to OpenAI. Any Auctus-operated deployment that handles a client's customer messages is Class A, so routing it to OpenAI is the council's call, not a default.
   - The RAM rules this box out as a host. It belongs on the client's infra or a separate VPS.
2. **Odoo. Low to moderate.** A possible client deliverable for the quote leak, but heavy, and outside the current home-services/title wedge.
3. **HyperFrames. Low.** Cleaner authoring for Auctus's own content, but rendering isn't the constraint. If it ever lands, it's as a Claude Code plugin, so the §7 plugin gate and an ultron audit apply.
4. **Invoice Ninja. Low.** The portal and Stripe cover Auctus's own billing, and ELv2 blocks the resale angle.
5. **Open Lovable. Low.** Claude Code already does this without three outside keys. It has also been quiet since 10-09.
6. **Craft Anything. Low.** Claude Code covers it, and the legal surface makes it a poor fit for a consulting brand.
7. **Paperclip. Negative.** It duplicates the kernel and breaks the pin and vendor rules.

### The one worth an ultron audit first: Chatwoot

Scope it as a **client-deployment component**, not a JARVIS install:
- Community Edition only, pinned to a release tag, on a throwaway VPS (never this box).
- Questions for the audit:
  - Does any `enterprise/` code load in a Community build?
  - Does it phone home (hub or telemetry), and can that be turned off?
  - Where does WhatsApp traffic go (Meta Cloud API)?
  - Data retention and export for client PII.
  - Whether Captain can point at an approved, non-OpenAI endpoint. Until it can, a Captain deployment is a Class A egress question for the council.
- The audit is ANVIL's (forge) work. Routing a brief there is the next step if Kenneth wants it. This run didn't route anything.

**Fastest way to replace inference with fact:** Kenneth opens the @sebastianhardy_ DM (his call, because it sends a read receipt) and checks the seven links against the table above.

---

## 2. The LinkedIn hack: Promise, Proof, Packaging

**The hack (from the reel's subtitles; the audio wasn't heard).** Rewrite the headline, the line under your name that shows beside every post, as one tagline with three parts:
- **Promise:** what you actually help people do.
- **Proof:** evidence you're good at it, such as client count, revenue generated, or names worked with.
- **Packaging:** your distinct way of doing it.

The payoff he claims: feed viewers know at once what you do, who you help and how to hire you, and they trust it.

**Does it fit Kenneth's LinkedIn rules?** On automation, yes. It's a one-time profile edit made by hand, or driven interactively in his own Chrome with his OK, as on 11-04. Nothing is scheduled, scraped or sent headless, so CLAUDE.md §6 holds. It collides with two standing calls:
- **The headline is taken.** On 11-04 Kenneth set it markets-first ("Mathematical Finance @ Seton Hall | Co-VP & Senior Equity Research Analyst (Industrials), Hall Street Fund | Founder, Auctus Systems & Ops and Alt. Ego"). OUTCRY vetoes any headline without a markets signal, because S&T contacts see it on every invite and DM. A Promise-led Auctus headline undoes his call.
- **Proof has nothing true to hold yet.** Auctus has zero paying clients and $0 in the ledger (11-01). Kenneth keeps the pipeline numbers and the Auctus offer off LinkedIn. The 10-07 profile rule stands: claim nothing that isn't true today.

**Leverage check:** the hack works through feed impressions. Kenneth's personal profile has 1 Auctus post ever, and the 13-post paste set shows 0 posted. Today the headline is mostly seen on his hand-sent invites and DMs, where the first ~60 characters show "Mathematical Finance @ Seton Hall," not Auctus. That makes the invite note, not the headline, the slot that carries the Auctus message.

### How extro applies it for Auctus prospects

1. **Leave the personal headline alone unless Kenneth reopens it.** If he does, draft 3 variants that keep the Seton Hall and Hall Street Fund signal in the first ~60 characters, give them to OUTCRY for the veto read, and let Kenneth pick.
2. **Write one Auctus Promise, Proof, Packaging line and reuse it:**
   - **Promise:** in the owner's words, the four reviewmine leaks: callbacks, on-time arrivals, quotes that hold, status updates.
   - **Proof:** only checkable, true items, such as that business's own review count from its reviewmine card, a sourced Bottleneck number, or Hall Street Fund. Never client counts or revenue.
   - **Packaging:** the diagnosis-first method ("I read your one- and two-star reviews and bring the diagnosis to the first call").
3. **Put it where the headline rule doesn't bind: the Auctus company Page tagline.** Kenneth makes the edit by hand, or JARVIS drives his Chrome interactively with his OK. Never headless. If the edit touches his personal profile, two form traps apply: read the Notify-network switch before clicking it, and pick the second headline radio so the form doesn't overwrite his headline.
4. **Make it the identity sentence of every Auctus invite note and first DM.** Structure:
   - the line in sentences 1-2 (the Oct 20 shape: identity first)
   - then that business's specific leak from its reviewmine card
   - then the phone ask

   Run `/slop` before staging, and keep the note inside the character counter LinkedIn shows in the invite box.
5. **Kenneth sends every invite and DM himself.** Extro only writes into the day's paste sheet: no auto-connect, no scheduled touches, no profile scraping.
6. **Measure it:**
   - Tag each send (`bin/network/mark_sent.py` freezes it into `paths.jsonl`).
   - Compare accept and reply rates for Promise, Proof, Packaging notes against the current notes. Call the result only at n ≥ 20 per side.
   - Register the Page tagline change with `os/auctus/inbound/inbound.py asset --channel linkedin-company ...` so a booking from it gets credited.

---

Sources: [craft-anything](https://github.com/storytold/craft-anything) · [open-lovable](https://github.com/firecrawl/open-lovable) · [hyperframes](https://github.com/heygen-com/hyperframes) · [chatwoot](https://github.com/chatwoot/chatwoot) · [Chatwoot: enable Captain on self-hosted](https://www.chatwoot.com/hc/user-guide/articles/1755284287-how-to-enable-captain-on-self_hosted-installations) · [odoo](https://github.com/odoo/odoo) · [invoiceninja](https://github.com/invoiceninja/invoiceninja) · [paperclip](https://github.com/paperclipai/paperclip) · [ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) · [Craft Anything, pbxscience](https://pbxscience.com/?p=24951) · [REA, mindstudio](https://www.mindstudio.ai/blog/reverse-engineer-anything-repo) · [7-repo roundup, pasqualepillitteri (unrelated list, ruled out)](https://pasqualepillitteri.it/en/news/10901/open-source-stack-every-ai-startup-7-github-repos)
