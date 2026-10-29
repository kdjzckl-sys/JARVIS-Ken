# Keel v1: installable on every device, does the work while you're away (build brief)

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
   Gate (Phase 1 in projects/keel.md): opened 5 of 7 mornings without being prompted.

## Decisions that are Kenneth's (blocking)

- Hosting and DB (his accounts): where the worker runs.
- What Approve does in v1: create a Gmail draft (he hits send) vs actually send.
- Anthropic API key + monthly cap for the deployed worker (subscription auth doesn't work off this box).
- He creates the Google Cloud OAuth client himself and adds himself as a test user. No agent creates accounts.

Nothing is deployed until ultron clears it and Kenneth says deploy.
