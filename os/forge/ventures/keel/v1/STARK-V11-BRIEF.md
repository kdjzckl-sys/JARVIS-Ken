# stark build: Keel v1.1, personalized and drafts-only, on the founder's own Google account (from ANVIL, 2026-11-01)

**Kenneth, 2026-11-01:** "I want it personalized to each person, so create a web app where it can connect to ai models, emails, etc, and
understand everything about a person." His picks (AskUserQuestion): **drafts-only, on their own inbox**, with the 10 founder calls running in
parallel on the static link.

**What "understand everything about a person" means here (ANVIL's line, not negotiable in this build):** Keel understands a person ONLY from what
that person connects and consents to: their own Gmail and Calendar. No scraping, no enrichment from other sources, no data about anyone they didn't
connect. Everything Keel learns is visible to them and deletable by them.

**Context:** the phase-1 code at HEAD has ultron SHIP (audits/2026-10-30-keel-v1-phase1-regate.md). Its findings and N-1..N-7 are your baseline.
Read `BRIEF.md`, both audits and `lib/connectors/types.ts` before editing.

## In scope (one pass, complete, in this order)

1. **Narrow the scopes.** `GOOGLE_SCOPES` = `openid email https://www.googleapis.com/auth/gmail.readonly https://www.googleapis.com/auth/calendar.readonly`.
   Drop `gmail.send` and `calendar.events`. Update `REQUIRED_GRANTED`, the comments and `.env.example`. A test pins the exact list.
2. **N-1:** dev tools need `KEEL_APP_URL` present AND loopback (unset now means off). Flip `tests/boundary.test.ts:146` and add a mutant.
3. **`GoogleConnector implements Connector`** (`source: "google"`, widen the union), using `fetch` against the REST APIs (no `googleapis` dependency):
   - **Token handling:** decrypt the stored refresh token (`lib/crypto/tokens.ts`) and refresh the access token. On `invalid_grant` (Testing-mode refresh
     tokens die after 7 days), mark the connection `needs_reconsent`, push "Reconnect Google" and stop that user's pass. Never loop.
   - **Gmail, delete-first (musk's pipeline):** list INBOX messages newer than the last pass (cap 50 per pass), `format=metadata` first, then fetch
     `format=full` only for the triage candidates. Parse text/plain (HTML falls back to stripped text). Never fetch attachments. Bodies are capped by `BODY_MAX`.
   - **Awaiting replies:** sent messages from the last 14 days whose thread has no later inbound.
   - **Calendar:** `events.list` on primary, from now to +2 days, `singleEvents=true`. `selfResponse` comes from the `self` attendee and `organizerSelf` from
     `organizer.self`.
   - Everything returned is untrusted and goes through the existing ingest and sanitize path. Every call fits the P3-4 deadline (`worstCaseMs`).
     Handle 429 and 5xx with no retry inside the pass: the next pass picks it up.
   - Connector choice is per user: an active Google connection gets `GoogleConnector`, the dev fixture user gets `FixtureConnector`.
4. **Approve = hand-off, never send.** For a decision whose source is `gmail`/`gcal`, Approve records the approval and returns a **pre-filled Gmail
   compose URL** (`https://mail.google.com/mail/?view=cm&fs=1&to=&su=&body=&authuser=<their email>`), which the console opens. They press send in Gmail.
   - A calendar-move decision returns the event's own `htmlLink` plus a compose URL for the drafted attendee note.
   - **Recipient rule (security):** `to` may only be an address that appears in that thread's headers or that event's attendees. The model's output
     never chooses a recipient (an injected email must not be able to redirect a reply).
   - Over ~1,800 characters of URL, fall back to "Copy draft" and open Gmail compose with `to` and `su` only.
   - `lib/copy.ts` gets a hand-off mode: "Opens in Gmail; you send it." No string may ever say a real-source item was sent.
   - P3-5: the fake executor still runs fixture-born decisions only. Real-source decisions NEVER reach `.perform(`. Test it, and add a mutant.
5. **"What Keel knows about you" (the personalization), derived only from their own connected data:**
   - **Key people** (by interaction frequency and recency: name, address, how they relate).
   - **Their roles/tabs** (fundraise, team, cash, hiring, or custom ones inferred from their mail).
   - **Their writing style**, taken from THEIR sent mail only: greeting, sign-off, typical length, formality.
   - **Standing commitments** (recurring meetings).
   - Storage: in `keel` under RLS, as derived facts only (no raw bodies). Each fact carries its source message or event id and a timestamp.
   - A page where they can view, edit or delete any fact.
   - Drafts use the profile for tone, sign-off and who matters. Profile text is derived from untrusted mail, so it reaches the model **fenced, as data**.
   - Extraction runs through the existing provider layer (pinned Claude ids, stub in tests), batched, with cost logged per user.
6. **Their data, their control:**
   - **Delete everything** wipes profile, queue, inbox items, push subscriptions and tokens, AND calls Google's revoke endpoint.
   - **Retention:** raw bodies in `inbox_items` are purged once drafted, at the latest 24 h after ingest (keep a hash and minimal metadata).
   - **Cost:** a per-user budget cap (default $5/user/mo) alongside the global one. Per-user, per-day cost logging stays, so musk's
     <=$10/user/mo falsifier is measurable.
7. **Onboarding:** Sign in with Google -> a plain-language screen saying exactly what is read, that nothing is ever sent, and how to delete everything
   -> first pass -> "What Keel knows about you" -> the queue.
   - A `/privacy` route renders `content/privacy.md`. Write it as a factual statement of what the code does: what is read, what is stored, retention,
     deletion, the model provider, and that nothing sends. vision checks it against Google's Limited Use policy next. No placeholder text.

## Tests (no network, no real keys)
- Recorded Gmail and Calendar API JSON fixtures, including multipart and HTML-only bodies, invites in each response status, and an injection message
  that asks to forward mail elsewhere.
- Token refresh failure -> `needs_reconsent`. The recipient rule. Compose URL encoding and the length fallback. Real-source decisions never reach
  `.perform(`. Profile RLS and edit/delete. Delete-everything (with revoke called). The retention purge. The exact scope list.
- A mutant in `scripts/mutation-check.mjs` for every new invariant. **Never mutate source in place**: the auto-commit hook committed a send-gate mutant on 10-29.

## Out of scope
Real sending from Keel; `gmail.compose` / Gmail drafts; attachments; Outlook (a later phase, same interface); deploying (ANVIL and Kenneth); creating the Google
OAuth client or Supabase project (Kenneth).

## Rules
- RAM is tight: run test files one at a time, `--only=<ids>` for mutants, and no `next build` (ANVIL runs it). Delete tsbuildinfo before the final typecheck.
- **The box sleeps without warning.** Keep a running log in `BUILDLOG.md` in this folder (one line per finished item). If the harness refuses that write,
  don't retry; carry on and put it in your reply.
- Your final reply is the report: finding/item -> files -> covering test -> mutant id + result; then the test and typecheck results; then what you could not do.
- You never self-certify. ultron gates this before any real account connects, and vision does the privacy and Limited Use pass.
