# acceptance.md — definition of done

> This file is the contract. The loop runs until everything here is true AND the machine gate in
> the loop config (`gate`) is green. Write it like you're describing the finished product to someone
> who will verify it without asking you anything. Vague spec = the loop stops too early or never
> stops. Every line below should be checkable by a test or a command, not by taste.

## What we're building
<!-- one paragraph: what the product is and who it's for -->

## Done when ALL of these hold

### Functional
- [ ] <user-visible behavior 1, stated as something a test can assert>
- [ ] <behavior 2>
- [ ] <behavior 3>

### Quality gate (mirrored by `gate` in the loop config)
- [ ] typecheck passes with zero errors
- [ ] lint passes with zero errors
- [ ] all tests pass; coverage on new code >= <N>%
- [ ] production build succeeds

### Security (Ultron audit mode must pass)
- [ ] no secrets in source, logs, or client bundle
- [ ] every table with user data has RLS enabled and owner-scoped policies
- [ ] every protected route/action checks auth server-side
- [ ] no high-severity findings in the pre-deploy audit

### Out of scope (do NOT build)
- <thing the loop should not wander into>

## Notes for the agent
<!-- conventions, the stack, where things live, anything that prevents wrong guesses -->
