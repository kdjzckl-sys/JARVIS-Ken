# Keel v1.1 build log (stark, from STARK-V11-BRIEF.md)

One line per finished item. The box sleeps without warning; this is the recovery point.

- 2026-11-01 22:08 item 1 scopes: GOOGLE_SCOPES = openid email gmail.readonly calendar.readonly; include_granted_scopes dropped; a token carrying any other scope is revoked + refused (excess_scopes). tests/crypto-oauth.test.ts 13/13 green. Mutants s1, s2 added.
- 2026-11-01 22:10 item 2 N-1: devToolsEnabled needs KEEL_APP_URL present AND loopback; boundary.test.ts:146 flipped; init-env writes KEEL_APP_URL=http://localhost:3070. Mutant x7 added, x6 re-pointed at the refactored line. boundary.test.ts run died on an OS memory-commit failure (0.27 GB free), rerun pending.
- 2026-11-01 23:05 item 3 GoogleConnector (lib/connectors/google.ts, resolve.ts, migration 20261101000100): fetch-only REST, read-only; token refresh + invalid_grant -> needs_reconsent + one push, no loop; Gmail delete-first (metadata, then full for candidates only, never attachments, cap 50, cursor committed after ingest); awaiting = sent in 14 d with no later inbound; Calendar primary now..+2 d singleEvents, selfResponse from self attendee; 429/5xx stop with no retry; every call checks the deadline. Per-user connector choice. tests/google-connector.test.ts 10/10. (C: hit 0 MB mid-item: the pagefile grew to 17.3 GB; one write failed and was redone once space came back.)
