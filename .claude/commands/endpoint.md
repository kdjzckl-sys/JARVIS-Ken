---
description: Add a backend endpoint — Next.js API route, server action, or Supabase Edge Function — wired, authed, and validated.
---

# /endpoint [what]

Build one backend entry point and wire it to the data layer. Next.js API route, server action, or Supabase Edge Function — authed, input-validated, and returning a real, typed response. This is the server half; pair with `/component` or `/feature` for the UI.

## Read

- Existing route handlers / server actions in the repo — match the auth pattern, error shape, and response convention already in use.
- The Supabase tables and RLS policies the endpoint reads or writes.

## Steps

1. Confirm: route path / function name, method, inputs, output shape, auth requirement, which tables it touches.
2. Write the handler. Auth check at the top — no exceptions on routes handling user/client data. Validate every input at the boundary.
3. Use parameterized Supabase queries (the client, not string-built SQL). Respect RLS — verify the policy actually allows the intended access, and rely on it rather than bypassing with `service_role` from anywhere reachable by the browser.
4. Type the response. Handle the error path explicitly — don't leak stack traces or internal detail to the client.
5. Run it — start the server and hit the route (curl/Playwright) or run the test. Show the actual response.

## Rules

- `service_role` key never reaches the browser or a `NEXT_PUBLIC_*` var.
- Rate-limit AI/LLM endpoints per user, not per IP — flag if missing.
- Anything touching auth, payments, or secrets gets flagged for an Ultron audit before deploy.
- No fabrication — show the real request/response. No `git push` or deploy without go-ahead.
