# hermes-mail Path 2 — Gmail write (labels + drafts)

The claude.ai Gmail connector is **read-only**. Path 2 adds label + draft writes
**without** giving the triage agent any write power.

## Architecture (why it's safe)

```
inbound mail ──> hermes-mail (claude -p, READ-ONLY connector)  ── classifies, emits structured actions
                                                                     │  (no write tool in the agent's hands)
                                                                     ▼
                        jarvis_voice.mail_triage_dispatch.apply_gmail_actions(...)   (trusted)
                                                                     │  pipes actions JSON
                                                                     ▼
                        scripts/gmail-apply.mjs  ── SEND-LESS executor (labels + drafts.create only)
                                                                     │
                                                                     ▼
                                              Gmail: labels applied · draft created UNSENT
```

A prompt-injected email can at worst make the agent **mis-classify or draft bad
text** (which you review). It can never trigger a write — the agent has no write
tool, and the executor only runs on already-structured input, never raw email.
The executor has **no send code path**; drafts land in Gmail Drafts unsent.

## One-time setup (yours — ~10 min in Google Cloud)

Reuses the **same** OAuth client as the Calendar integration. No new project.

1. **Google Cloud Console → the existing project:**
   - APIs & Services → **Enable** the **Gmail API**.
   - OAuth consent screen → **Add scope** `https://www.googleapis.com/auth/gmail.modify`.
   - OAuth consent screen → **Test users** → add your own Gmail address (lets an
     unverified app consent to a sensitive scope).
   - The redirect URI `http://localhost:3030/oauth2/callback` is already on the
     client from the Calendar bootstrap.
2. **Mint the token** (from `apps/web/`, with `GOOGLE_CLIENT_ID/SECRET` in `.env.local`):
   ```
   npm run bootstrap:gmail -w apps/web
   ```
   Browser → consent → it writes `GMAIL_REFRESH_TOKEN` into `.env.local`.

## Test the executor standalone (before wiring it live)

```
echo '{"actions":[{"threadId":"<a real thread id>","labels":["jarvis/test"]}]}' \
  | node apps/web/scripts/gmail-apply.mjs
```
Expect `{"ok":true,"results":[{...,"labelsApplied":["jarvis/test"]}]}` and a
`jarvis/test` label on that thread in Gmail. Add a `"draft"` to an action to
verify an unsent draft appears in Drafts:
```
{"actions":[{"threadId":"<id>","labels":["jarvis/urgent"],
  "draft":{"to":"someone@example.com","subject":"Re: ...","bodyText":"draft body"}}]}
```

## Scope honesty

Gmail has no "labels + drafts but not send" scope. `gmail.modify` is the minimal
scope covering label-apply (`threads.modify`) **and** draft-create
(`drafts.create`). The token can therefore technically send — but **send is
prevented in code**: `gmail-apply.mjs` has no send call, and the agent is
read-only. Enforcement is at the app layer, documented, not at the scope.

## What's left to wire (needs the token first)

The Python bridge `apply_gmail_actions()` + the executor are built and tested.
To go end-to-end, hermes-mail must emit a machine-parseable **actions block**
(JSON) alongside its triage table, and `dispatch_triage` must parse it and call
`apply_gmail_actions(...)`. That's a small follow-up once the token exists and
the standalone executor test above passes — deferred so we don't ship a live
write path that can't be verified yet.
