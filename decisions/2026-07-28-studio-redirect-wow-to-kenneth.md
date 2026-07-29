# Decision: the video/edit-spec engine serves Kenneth's brands, not WOW Brand

**Date:** 2026-07-28
**Status:** accepted
**Driver:** Kenneth, direct instruction — "the video editing for wow brand instead create that for me"

## The call

The content-intelligence + edit-spec engine built on `wow-cockpit` branch
`feat/podcast-studio` is **redirected to Kenneth's own brands** (Alt. Ego +
Auctus). It now lives in `jarvis-ui` at `/studio`.

## What actually moved

The five compute libraries — `spec.ts`, `hooks.ts`, `profile.ts`, `ingest.ts`,
`safeFetch.ts` (~1,400 lines) — were **already pure and framework-free**: no
Supabase import, no Next.js import, no `user_id` outside the type file. They
copied over verbatim. Only the edges changed:

- `types.ts` — rows scoped by `brand` (`"altego" | "auctus"`) instead of `user_id`.
- `store.ts` — new. Flat JSON under `areas/studio/<brand>/`, atomic writes with a
  rename retry, BOM-tolerant reads. Replaces the Supabase tables.
- API routes + UI — new, under `app/api/studio/` and `components/studio/`.

## Why flat files instead of Supabase

The WOW original was Supabase-backed. Three hours before this decision, the
2026-07-28 repo restore deleted every gitignored file, including the WOW
cockpit's `.env.local` — and the cockpit started returning
`{"error":"Supabase not configured"}` on `/api/leads` while 36 verified leads and
203 packaged invites sat on disk two directories away.

**A tool that needs a secret to show you your own notes is a tool that breaks.**
Kenneth's studio stores its corpus as vault files, works with zero credentials,
and cannot be taken out by a lost key.

## What is NOT changed

- The WOW work is **not deleted**. Branch `feat/podcast-studio` on `wow-cockpit`
  stays as-is (8/9 checklist items done, Ultron audit outstanding). If WOW ever
  wants it, it is there.
- `goals/wow-podcast-studio.md` moves to `paused` — it is no longer a stream the
  overnight loop should spend iterations on.
- The WOW **guest-acquisition** cockpit is untouched and still Kenneth's
  internship deliverable. Separate product, separate goal.

## Honest limits carried over unchanged

These were true for WOW and are true here — they are physics, not TODOs:

- **No ASR.** The builder consumes an existing transcript (SRT/VTT with real
  timestamps, or raw text with clearly-estimated ones). It never invents one.
- **No rendering.** Output is the plan — EDL, SRT, styled captions, titles,
  platform variants, thumbnail brief. Remotion or a human makes the MP4.
- **No Instagram API.** IG captions and metrics are pasted; nothing is scraped.
- **Heuristic by default.** Profile derivation, hook scoring and spec building are
  deterministic with no key. A model key upgrades quality; it never gates.

## Supersedes

Nothing. `goals/wow-podcast-studio.md` is paused rather than deleted, and its own
record of what was built stays valid for the WOW branch.
