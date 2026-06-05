# Phone JARVIS — app access architecture

Date: 2026-06-05
Status: Accepted

## The call

How does the phone-reachable JARVIS (Telegram → `jarvis-voice` orchestrator) get
"access to my apps so it knows me" — and what does "access to my iPhone" actually mean?

## Decision

**Two principles, locked:**

1. **Accounts, not device.** JARVIS does not get access to the iPhone. iOS app
   sandboxing makes blanket "see everything on my phone" impossible without MDM or
   jailbreak — both rejected. Instead JARVIS reads the *cloud accounts* the phone
   syncs to (Gmail, Calendar, Drive, etc.) via MCP connectors, and receives
   phone-side context only via explicit **push** (iOS Shortcuts → webhook, Telegram
   share sheet). The phone is a push client, never a pull target.

2. **Reads cheap, writes gated.** Read access (peek calendar, triage inbox, find a
   doc) flows freely. Write/outbound actions (send email, create event, delete) sit
   behind an explicit confirm gate — same discipline as the existing `shell` path.
   An LLM classifier + Telegram must never fire an irreversible outbound action
   unconfirmed.

## Options considered

- **Path 1 — `claude -p` bridge.** Orchestrator shells out to the local `claude`
  CLI with `--allowedTools "mcp__..."`; reuses the claude.ai connectors already
  authorized on this box. Cost: ~1 day, zero new OAuth. Risk: dies if the daemon
  leaves this claude.ai-logged-in machine (e.g. moves to a VPS).
  **Spike 2026-06-05: PASSED** — headless `claude -p` read a real Calendar event
  once the tool was allow-listed. See [[project_headless_claude_connectors]].

- **Path 2 — dedicated chief-of-staff Hermes profile.** A 16th Hermes profile with
  its own Google OAuth app + MCP servers; dispatched like any other agent codename.
  Cost: ~1 week (OAuth plumbing, token refresh). Headless-proof, VPS-ready.

- **Path 3 — native Google API clients in the orchestrator.** Rejected: most code,
  worst maintenance, no upside over Path 2.

## Chosen path

Path 1 as v1 (fast, reuses working auth), Path 2 as the durable foundation.
Sequencing:

- **Phase 1 (~1 day):** add `app_query` action to the orchestrator + classifier;
  handler shells to `claude -p --allowedTools`. Read-only.
- **Phase 2 (~1 wk):** chief-of-staff Hermes profile with own OAuth. Retire or
  demote the `claude -p` bridge to fallback.
- **Phase 3:** iOS Shortcuts push channel (location, photos, quick-capture) +
  write actions behind confirm gate.

## What would change our mind

- If headless `claude -p` connector access proves flaky/rate-limited in daily use →
  jump to Path 2 sooner.
- If the daemon moves to an always-on VPS before Phase 2 ships → Path 1 breaks;
  Path 2 becomes urgent, not optional.
- If Apple ships a real cross-app agent API (App Intents at OS scope) → revisit the
  "accounts not device" principle for genuinely on-device data.
