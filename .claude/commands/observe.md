---
description: Stark wires observability — structured logging, error monitoring, and the health signals to know a surface is working in production. Never logs secrets or PII.
---

# /observe [surface]

A surface you can't see is one you debug by guessing after it breaks. Point this at a feature or service and Stark instruments it: structured logs with correlation, error capture that reaches you, and the one or two signals that tell you it's healthy — so the next production problem shows up as an alert, not a user complaint.

## Read

- Existing logging/error handling in the repo (logger setup, any error boundary, Sentry-style hookups).
- The critical path being instrumented and what "broken" looks like for it.

## Steps

1. Dispatch `stark` (`[build]`) with the surface and what failure would look like.
2. Stark wires: **structured** logs (leveled, a correlation/request id, machine-readable), error capture on both the client boundary and server, and the key health signal (latency, error rate, or a domain metric) surfaced where Kenneth would actually look.
3. Stark scrubs the log path — no secrets, tokens, or PII ever reach a log line or an error report.
4. Stark verifies by triggering a real error and showing it captured with enough context to debug.

## Rules

- Never log secrets, tokens, or PII — scrub at the boundary. This is a security point; if the data classification is fuzzy, route it to Ultron `/audit`.
- Structured over string-concat — a log you can't query is noise.
- Actionable — an error/alert names what broke and where, not just "something failed."
- No fabrication — trigger a real error and show it captured, don't assert the wiring works.
