---
description: Stark adds caching where it earns its keep — edge/CDN, query, or in-memory — with an explicit invalidation strategy designed first. The hard part is invalidation, so that's where it starts.
---

# /cache [path]

Caching is the fastest way to speed a surface up and the fastest way to serve someone stale or someone else's data. The cache itself is easy; invalidation is the part that bites. Point this at an expensive path and Stark adds the right layer of caching with invalidation designed before the cache exists, not bolted on after the first stale-read bug.

## Read

- The slow/expensive path (from `/perf` if it's been profiled) and how fresh its data actually needs to be.
- Existing caching in the repo (Next.js data cache/ISR, edge, any query or in-memory layer).

## Steps

1. Dispatch `stark` (`[build]`) with the path and its freshness requirement.
2. Stark names, **first**, the invalidation: what's cached, the key, the TTL, and exactly how it's busted when the underlying data changes.
3. Stark picks the layer (Next.js data cache / ISR, edge/CDN, Supabase query, in-memory) and implements it with invalidation wired in the same change — never deferred.
4. Stark verifies both directions: a cache hit returns the correct value AND a mutation invalidates it (no stale read survives a write).

## Rules

- Invalidation is designed before the cache, not after. A cache without an invalidation story is a stale-data bug on a timer.
- Never cache per-user or private data in a shared/edge layer — that's a cross-user leak. If the boundary is fuzzy, route it to Ultron `/audit`.
- Correct-but-slow beats fast-but-wrong. Only cache once the freshness contract is explicit.
- No fabrication — show a real hit and a real post-mutation invalidation, not a claim of correctness.
