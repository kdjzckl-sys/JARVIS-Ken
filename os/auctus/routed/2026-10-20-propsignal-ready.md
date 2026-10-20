# Routed TORQUE -> ANVIL: get PropSignal up and ready

Date: 2026-10-20. From: TORQUE (auctus), on Kenneth's instruction. PropSignal is forge-owned (os/forge/os.json), so TORQUE is walled out of the repo.

## What Kenneth said (his words, voice-transcribed)

"I want you to make it a priority that we get the prop signal up and ready. And I need you to have 10 leads ready for 2 people that are high quality and that are able to close within a short amount of time."

## What the seat should do

1. State, in one table, where PropSignal stands today: does the enterprise stack (Next :3000 + FastAPI :8000 via `_run_api.py`) boot clean, can a user log in, do leads render with real scores, which migrations are still unapplied (memory says 027/028 NOT applied), which distress connectors are live (ACRIS keyless) vs built-but-unkeyed, RentCast quota state.
2. Define "up and ready" as the shortest list that makes it demo-able to a real buyer this week, then ship that list. Ultron gates anything touching auth/RLS/keys. No placeholders.
3. If the "10 leads for 2 people" line means PropSignal output (10 high-quality distress leads that can close fast, for each of 2 users), produce them from the live engine with the score breakdown per lead. TORQUE is asking Kenneth which reading he meant and will forward his answer.

## Known / unknown

- Known (TORQUE memory + kernel memory): repo C:\Users\lionelke\Downloads\Prop-Signal-AI; Supabase project ctfyjzubcfxqomfndkhc; service_role key absent locally so /discovery/* returns 503; enrich() has 0 prod call sites; mls_sweep capped at 10/run, 45/30d.
- Unknown: who the "2 people" are; whether there is a paying or trial user today; deadline (Kenneth said "today" for the whole list).

## ADDENDUM 2026-10-20 (Kenneth answered TORQUE)

"10 leads for 2 people" = **PropSignal leads, 2 users.** Item 3 is confirmed in scope: 10 high-quality distress leads that can close fast, for EACH of two users (20 total), from the live engine, score breakdown per lead. Who the two users are is still unknown; ask Kenneth in your seat.

Nothing external is sent. Report back to TORQUE at os/auctus/routed/ or via message.
