---
description: Stark builds a form end to end — typed fields, client + server validation, every state, wired to an action/endpoint. The most common full-stack slice.
---

# /form [what]

Forms are where frontend, validation, and backend meet — and where most bugs and injection holes hide. Point this at a form (signup, contact, waitlist, settings, a create/edit) and Stark builds the whole slice: typed fields, validation on both client and server, real loading/error/success states, and the submit path wired to a server action or endpoint. Validation at the server boundary is non-negotiable — client validation is UX, not security.

## Read

- An existing form in the repo — match the form library/pattern (server actions, the validation lib in use), field components, and error display.
- The endpoint/action and table the form writes to, and its RLS policy.

## Steps

1. Dispatch `stark` (`[build]`) with the form's fields, the destination (action/endpoint + table), and world (prototype = frontend-only is fine; production = full slice).
2. Stark builds: typed fields (no `any`), accessible labels + keyboard handling, client validation for UX, **server validation at the boundary** as the real gate, parameterized write, and the loading/error/empty/success states.
3. For production, the write goes through an authed action/endpoint with input validation; RLS on the target table is verified.
4. Stark runs it — submits valid + invalid input, shows both paths behaving.
5. If the form touches auth/payments/PII, Stark routes the submit path to Ultron `/audit`.

## Rules

- Server-side validation always — never trust the client. This is the line between a form and an injection hole.
- Match the repo's form/validation pattern; don't add a new form library it doesn't use.
- Real states, not just the happy path — loading, error, and success are part of "done."
- Prototype: frontend-only waitlist/contact form, no backend, don't over-engineer. Production: full authed slice.
- No fabrication — show the actual valid + invalid submit behavior.
