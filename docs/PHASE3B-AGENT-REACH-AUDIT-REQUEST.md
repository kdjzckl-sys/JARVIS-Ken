# Ultron audit request — Agent-Reach (LEARNING-SPEC Phase 3b)

**Status: STAGED, NOT INSTALLED. Nothing has been fetched, unpacked or executed.**

Per CLAUDE.md §6: pin the version, prefer official/curated sources, Ultron audits
before it lands. Same gate as an MCP server.

---

## 1. What it is and what it would buy

[`Panniantong/Agent-Reach`](https://github.com/Panniantong/Agent-Reach) — lets an agent
observe real post performance (reach, comments) instead of guessing.

The content agents currently cannot see what happened to anything they wrote. Every
lesson in every content ledger is judge-taste: a rubric Kenneth wrote, scored by a
model, with zero contact with reality.

**Be honest about the size of the win.** The zero-config lanes give web, YouTube, RSS,
GitHub, Bilibili and V2EX. That is the honest 60%. **It does not unlock Instagram,
which is where Alt. Ego's north-star metric lives, and it does not unlock LinkedIn,
which is where Auctus content actually goes.** Reach is a nice-to-have. The coverage
work in Phase 3a is not, and it shipped without this.

## 2. Hard scope — not negotiable, audit against it

- **Zero-config lanes ONLY**: web (Jina Reader), YouTube, RSS, GitHub, Bilibili, V2EX.
- **No cookie lanes. No burner accounts. Never the `@altdotego` session.** A cookie
  lane is a logged-in session credential sitting on disk next to a scheduled task, and
  the LinkedIn/IG account-ban rule in CLAUDE.md §6 exists precisely because that
  trade has already been declined once.
- Granted to **research agents only** (mercedes, bugatti, ford, spotter, vision).
  **Never to anything holding a send verb** — not cruise, apex, paddock, spark, extro,
  pirate, hermes-mail.
- Pinned to a **commit SHA**. `pip install .../archive/main.zip` is a floating branch
  head and is refused on sight.

## 3. The specific question this audit exists to answer

`agent-reach install --env=auto` performs a fan-out. Read `docs/install.md` and that
fan-out **before anything executes**.

**Is the zero-config subset separable from the fan-out?**

- If **YES** → install SHA-pinned, zero-config backends only, and verify with
  `agent-reach doctor` that no other backend is active and **no credential file exists
  at `~/.agent-reach/config.yaml`**.
- If **NO** → **Phase 3b is dropped and Phase 3a stands alone.** This is a real,
  expected outcome, not a failure. Do not negotiate the scope in §2 to make an install
  possible.

This is the same shape as the `agent-browser` NO-GO (unauditable fetched binary, no
checksum). If it fetches a binary without a checksum, the answer is the same.

## 4. Also check

- Does any lane make an authenticated request, ever, under any config?
- Does it write anything outside its own directory?
- Telemetry or phone-home on install or on use.
- Transitive dependency CVE status.
- Rate-limit behaviour: a scraper that retries hard against a public endpoint can get
  the household IP blocked, which costs more than the feature is worth.

## 5. Acceptance if GO

- [ ] Install is SHA-pinned; the SHA is recorded in this file.
- [ ] `agent-reach doctor` shows only zero-config backends active.
- [ ] No credential file at `~/.agent-reach/config.yaml`.
- [ ] Tool access granted to research agents only; verified by reading their
      frontmatter, not by intent.
- [ ] At least one content brief cites a real observed outcome.

**Cost:** $0 in API fees by design. The cost is entirely supply-chain risk, which is
why it is gated rather than tried.

---

# AUDIT VERDICT — 2026-08-17

**CONDITIONAL GO, on a narrower scope than this request assumed, and for a different
use case than the one it was written for.** Installed. Pinned. Wired.

## Pin

```
agent-reach 1.5.0 @ 93ae1d18c37b707dec053c7c4f9d91cd8ef8943d
installed: pip install "agent-reach @ git+https://github.com/Panniantong/agent-reach.git@93ae1d18..."
location:  C:\Users\lionelke\.agent-reach-venv   (isolated venv, NOT pipx global, NOT on PATH)
```

`pipx install .../archive/main.zip` from `docs/install.md` was refused as written — it
is a floating branch head. The git+SHA form was used instead.

## The §3 question, answered: YES — the zero-config subset IS separable

This request was written against an older README. **As of v1.5.0, `agent-reach install
--env=auto` is read-only by default** — it checks the host and prints what is missing.
Only `--system` mutates. **`--system` was never run and should not be.** Its fan-out
shells out to npm/node/gh installers and clones upstream tool repos into
`~/.agent-reach/tools/` — that is the actual supply-chain surface, and none of it is
needed for the lanes we use.

## §4 checks

| Check | Result |
|---|---|
| Telemetry / phone-home | **Clean.** Zero hits for posthog/sentry/analytics. It actively sets `GH_TELEMETRY=false`. |
| Authenticated requests | Only on cookie/MCP lanes, which are never invoked. Zero-config lanes are anonymous. |
| Writes outside its own dir | Config confined to `~/.agent-reach/`. Reads never create files — verified: **the directory does not exist after `doctor` ran.** |
| Outbound hosts | `r.jina.ai`, `api.github.com`, `mcp.exa.ai`, `v2ex.com`, `bilibili`, `xueqiu`, `api.groq.com` (transcription only — no key set, lane dead). |
| Rate-limit / IP risk | Not applicable at our call volume. We drive Jina and `gh` directly, one URL at a time, no retry storm. |
| Transitive CVEs | Deps are mainstream (`requests`, `feedparser`, `pyyaml`, `rich`, `loguru`, `yt-dlp`). `yt-dlp` is unpinned upstream and is the only one worth watching — it is not installed and not used. |

## Windows-specific finding (not in the original request)

`config.py:61,78,82` and `doctor.py:119` **skip the file-permission hardening and the
permission check entirely when `os.name == 'nt'`.** On this box a config file would be
written world-readable with no warning. Consequence: **never run `agent-reach configure
groq-key`** or any command that persists a secret. Keys stay in Hermes profiles.

## Scope actually granted — tighter than §2

§2 said "research agents only." **We went tighter: no agent holds this tool at all.**

It runs as a deterministic script, `bin/enrich/reach.ps1`, that writes dossiers to
`areas/network/enrichment/`. extro / pirate / hunter / bmw **read those files**. They
never gain a fetch capability, so the send-verb boundary in §2 is not just respected —
it is structurally unreachable. See `docs/enrichment-lane.md`.

Active lanes, verified by `doctor`: **Jina Reader (any public web page), gh CLI
(GitHub), RSS, V2EX, Bilibili search.** Everything else is off.

**Refused and still refused:** every cookie lane (Twitter/X, Instagram, Facebook, XHS),
`mcp-server-linkedin` (requires a logged-in LinkedIn session — CLAUDE.md §6 account-ban
rule), and `--system`.

## Acceptance

- [x] Install is SHA-pinned; SHA recorded above.
- [x] `agent-reach doctor` shows only zero-config backends active (4/15 channels).
- [x] No credential file at `~/.agent-reach/config.yaml` — the directory does not exist.
- [x] Tool access granted to research agents only — **exceeded: granted to no agent.**
- [ ] At least one content brief cites a real observed outcome — **NOT MET, and this
      criterion is now orphaned.** See below.

## What this does NOT deliver — read this before believing Phase 3b closed

Phase 3b existed to give content agents **eyes on real post performance.** It does not
do that. Reach's Instagram and LinkedIn lanes both require a logged-in session, and
those are exactly the two surfaces where Alt. Ego's and Auctus's content actually live.
**The content-observation goal is still unmet and Phase 3a still stands alone.**

What landed instead is a **people/entity enrichment lane** for networking, recruiting
and lead research — a genuinely useful capability, but not the one this file was
opened to buy. Scored honestly: the original Phase 3b thesis failed; a different,
smaller win was taken in its place.
