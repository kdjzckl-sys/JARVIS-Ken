# Goal: 5-7 posting-ready Alt. Ego reel concepts drafted each week
owner: ferrari
verify: midas
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/content-drop.ps1 -Min 5` exits 0
status: active
review: weekly

North-star this serves: **grow the Alt. Ego IG to 100k+.** Follower growth itself
is market-driven and Kenneth posts manually (faceless, never automated) — the loop
owns only the supply side: a full week of high-quality concepts, posting-ready.

"Posting-ready concept" = hook + script/caption + shotlist/visual direction +
format, in the drop folder, on-brand (premium / cinematic / minimal, dark, finance-
native, no talking-head). ferrari decodes what's working on a target account, midas
ships each concept to posting-ready across IG / TikTok / YT Shorts.

Drop folder: `areas/alt-ego/marketing-stack.md` queue + `JARVIS/wiki/raw/agents/midas/`.

- [ ] >= 5 posting-ready concepts in the week's drop (gate; aim 7)
  <!-- 2026-06-29: ferrari produced 7 concepts (areas/alt-ego/ferrari/2026-06-29-alt-ego-headline-rewrite-concepts.md). Gate still SHORT (1/5 files in wiki/raw/ within 7d). BLOCKER: guard.ps1 protects wiki/raw/ in agent-loop context — brief can't land in wiki/raw/agents/ferrari/ without Kenneth moving it manually or adjusting guard config (JARVIS_GUARD_PROTECTED env var or exempt the ferrari output path). Gate needs 4 more files in wiki/raw/agents/ferrari/ or wiki/raw/agents/midas/ within the 7-day window. -->
- [ ] Each has hook + caption + shotlist + format
- [ ] Each on-brand (dark / cinematic / faceless / finance-native)
- [ ] Mix of formats, not 5 of the same template
- [ ] Last week's post-mortem fed back into this week's hooks
