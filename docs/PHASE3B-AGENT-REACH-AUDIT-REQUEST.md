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
