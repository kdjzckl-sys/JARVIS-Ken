---
description: Stark wires Supabase Realtime — live subscriptions/presence into the UI — with RLS-respecting channels, clean teardown, and an optimistic-update path.
---

# /realtime [what]

Live data is where leaks and memory bugs hide — a subscription that ignores RLS broadcasts other users' rows, and one that never unsubscribes leaks on every mount. Point this at a live feature (a feed, presence, a live counter, collaborative state) and Stark wires the subscription into the UI: RLS-respecting channels, clean teardown on unmount, and optimistic updates reconciled against the server.

## Read

- Existing realtime usage in the repo (channels, the subscribe/unsubscribe pattern).
- The RLS policies on the tables being subscribed to — Realtime respects RLS, so verify the policy actually scopes what's broadcast.

## Steps

1. Dispatch `stark` (`[build]`) with the live feature and the table(s)/events it watches.
2. Stark builds: the subscription in a client component, channel filters scoped to what the user may see, **teardown in the effect cleanup** (no leaked subscriptions), and reconnect handling. Optimistic UI where it improves feel, reconciled with the authoritative server state.
3. Stark verifies RLS scopes the broadcast — a user must not receive a row they can't read. (This is a security point — if the policy is fuzzy, route it to Ultron `/audit`.)
4. Stark runs it — opens two sessions, confirms updates propagate and that one session can't see the other's private rows.

## Rules

- Realtime respects RLS — verify it, don't assume. A subscription is a read path with the same exposure as a query.
- Always tear down on unmount; handle reconnect. A leaked subscription is a real bug, not a nicety.
- Optimistic updates must reconcile — never let the client's guess become the source of truth.
- If the channel touches data with any privacy boundary, route the RLS scope to Ultron.
- No fabrication — show the two-session propagation + isolation check.
