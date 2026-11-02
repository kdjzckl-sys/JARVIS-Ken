# Keel v1: installable on every device, does the work while you're away (build brief)

> **FROZEN after phase 2 (Kenneth, 2026-11-01).** Pitch Council KILL 0-7, held, not applied. Nothing more is built (no Google OAuth client, no real
> executor, no phase 3/4) until the founder test in `../founder-test/TEST.md` passes (3+ of 10 by 2026-11-28). Phases 1-2 are done: ultron re-gate
> SHIP at f6bb24ed, fake executor only. Carry-overs if it reopens: N-1 (dev tools must need a loopback KEEL_APP_URL, unset included) goes in the first deploy
> PR; N-3..N-5 plus G1-G15 belong to the real-executor gate (audits/2026-10-30-keel-v1-phase1-regate.md).

**Kenneth, 2026-10-29 (ANVIL session):** "the prototype should be on a phone and can download on latops,ipads etc. I want to test it out on it and we want it to actually do work when you are away"

Council prototype (static, fictional, unchanged; the seats still judge it): `os/forge/ventures/keel/prototype/index.html`.
v1 lives here: `os/forge/ventures/keel/v1/`.

## Shape (follows the hard constraints in projects/keel.md)

- **One installable web app (PWA).** iPhone and iPad: Safari, Add to Home Screen (Web Push needs iOS 16.4+ and a home-screen install).
  Android and laptops: install from Chrome or Edge. No app store: Google Play bans apps that autonomously initiate actions, and
  Apple 4.2.7 confines remote clients (projects/keel.md). The device is the **console**: approve / hold / kill.
- **The work runs in the cloud on a schedule, never on a device.** The laptop sleeps (10-29, 10:06-13:20), and a phone can't be the executor.
- **The loop:** every ~15 min the worker reads new mail and calendar through OAuth connectors. Claude drafts the decisions
  (reply, calendar move, nudge) into the queue, and a Web Push says "N decisions drafted, nothing sent". The user's tap executes them.
- **Nothing goes out without a tap.** This is enforced server-side and tested: no send or move happens without an approval row tied to the
  user's session. One unauthorized send = stop (the Phase-2 rule in projects/keel.md).
- **Inbound mail is untrusted.** It reaches the model as fenced data, never as instructions (the pattern: hermes-mail +
  jarvis_voice.mail_sanitizer).
- **Class A.** Mail and calendar content is personal data, so it goes to Claude only (Anthropic API) with pinned full model ids, never the
  open lane.
- **Cost from day one.** Log tokens per user per day. Kill line: $150/user/mo (projects/keel.md). At a $20-50 price,
  cost-to-serve has to land around $5-10/user/mo. The system Keel productizes costs ~$1,970/mo per user (projects/keel.md).

## Phases (one subagent at a time while the box is under the RAM floor)

1. **stark (build):** the PWA shell grown from the prototype (manifest, service worker, icons, push opt-in, offline queue view),
   schema, and the worker run against a FAKE inbox fixture. No real account is touched. Tests: the no-send-without-approval invariant,
   worker idempotency (a rerun drafts nothing twice), and injection fixtures (an email that tries to instruct the agent).
2. **ultron (gate):** OAuth scopes, token encryption at rest, RLS or the connection-string boundary, the send invariant, prompt injection,
   and the Web Push keys. stark never self-certifies. Nothing connects to a real account before this passes.
3. **vision (compliance facts):** Google restricted-scope verification and CASA (Testing mode allows up to 100 named test users, which covers the
   pilot), Google API Limited Use, the privacy policy a verified app needs, and Anthropic API data retention.
4. **Kenneth connects his own Google account** as the only test user, installs on phone, iPad and laptop, and runs 7 days.
   Self-test bar: opened 5 of 7 mornings without being prompted. This proves the plumbing and Kenneth's own pull only. It is NOT the
   projects/keel.md Phase 1 gate, which needs ONE operator who is not Kenneth, 5 of 7 mornings unprompted, for 4 straight weeks
   (corrected 2026-11-01 after the Pitch Council KILL 0-7; see council/2026-10-29/VERDICT.md).

## Kenneth's decisions (2026-10-29, AskUserQuestion)

- **Hosting:** Vercel + Supabase (his accounts).
- **Approve = really send** (email sent, event moved). The send path ships behind a server flag that is OFF until ultron's audit
  clears it. That's what the option he picked said.
- **Models:** "run it on the open source models and tweak it up, you can use ollama and install the best one for this."
  **Conflict, unresolved:** mail and calendar are Class A. Class A may reach a LOCAL model (the revolver's one A-ceiling chamber) and
  never a hosted open-model API. A local Ollama model on this laptop is compliant but only drafts while the laptop is awake, which
  fails "while you're away". A rented always-on server running the model is a hard-rule interpretation (is a server he rents "local"?),
  so it goes to /board, not to an agent. Free + away + private: pick two. So **the model layer is pluggable**: one interface,
  with an Anthropic provider and an Ollama provider (OpenAI-compatible endpoint), chosen by env. Phase 1 runs on the fake inbox with a stub
  and doesn't block on this.
- **Ollama install:** after ultron's supply-chain review (pinned official installer) and only when the box can hold a model.
  A 7-8B model at Q4 needs ~5 GB RAM; the box had ~1.5 GB free on 10-29. Pick the model with a modellab-style bench on Keel's own
  task (draft a reply from a fixture thread) with the no-fabrication gate: with Approve = really send, a model that invents a date,
  a number or a commitment is barred.
- **RESOLVED 2026-10-29 (Kenneth: "fine use claude for this"):** the test week runs on Claude (Anthropic API) from the cloud worker.
  Use pinned full model ids from the claude-api skill, never aliases: classify/triage on Haiku, drafting on Sonnet. A worker-side
  budget guard defaults to $25/mo (ANVIL's recommendation; Kenneth didn't set a number) and pauses the worker at the cap.
  The Ollama provider stays in the interface as the challenger, to be benched later.
- He creates the Google Cloud OAuth client himself and adds himself as a test user. No agent creates accounts.
- **Box prerequisites before stark runs:** on AC, and C: has room. It was 2.2 GB free on 10-29 15:03, and npm + .next need several hundred MB.

Nothing is deployed until ultron clears it and Kenneth says deploy.
