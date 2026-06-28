# Learning playground

A place to learn *anything* fast — by retrieval and drilling, not passive reading.
Speed comes from the method: explain once, then make Kenneth recall it, grade hard,
and bring back whatever he missed. Subject-agnostic — finance, math, CS, a language,
philosophy, business. This dir is the persistent memory that makes it personalized and
lets the overnight loop prep it. The `/learn` HUD renders it as a per-track skill tree.

## Files

- `tracks.json` — the track registry + each track's skill tree. One object per track:
  ```json
  {"track":"finance-fundamentals","title":"Finance Fundamentals","status":"active",
   "skills":[{"key":"tvm","name":"Time value of money","prereqs":[],"hardest":false}, ...]}
  ```
  `status`: `active` | `seeding` (requested from the HUD, not built yet) | `parked`.
  Skill `prereqs` are keys of earlier skills — they define the dependency graph the HUD
  draws and the order the loop seeds cards in. The HUD's "+ new" appends a `seeding`
  track here; the overnight loop builds its skill map + deck, then flips it to `active`.

- `lessons/<track>/<skill>.md` — the taught lesson for each sub-skill. **Teach-first:**
  the `/learn` HUD opens this when Kenneth taps a node, and drilling is the review-after
  step. First-principles, plain language, a worked example, why it matters, a "you now
  know" recap — written assuming near-zero prior knowledge. The `<skill>` filename matches
  a skill `key` in `tracks.json`. The overnight loop writes a lesson before seeding any
  card for that skill; `/playground <topic>` writes one too.

- `deck.jsonl` — the spaced-repetition deck. One card per line:
  ```json
  {"id":"fin-001","track":"finance-fundamentals","skill":"fixed-income","q":"...","a":"...","due":"2026-06-28","reps":0,"misses":0,"ease":2.5,"added":"2026-06-27"}
  ```
  `skill` must match a skill `key` in that track's `tracks.json` entry — it's what lights
  up the right node in the skill tree. Scheduling (simple, model-maintained): miss →
  `due` = tomorrow, `misses`++, `ease` down. Correct → `reps`++, `ease` up, `due` =
  today + round(reps * ease) days.

- `streak.json` — `{current, longest, lastActive}`, bumped once per day on the first
  graded card (from `/learn` or the skill). The HUD shows it; no XP, no leagues.

- `weak-spots.md` — running log of what Kenneth keeps getting wrong. The tutor reads
  this to focus the session; the overnight loop reads it to build new drills.

- `log.md` — one line per session (date, track, cards seen, hit rate, what to hit next).

## How it runs

- **HUD (anytime):** open `/learn` in jarvis-ui — pick any track, see its skill tree
  light up as you master sub-skills, drill what's due. "+ new" spins up a new subject
  (queues it for tonight's loop). Progress, not points: retention, streak, due — no XP.
- **Daytime (fast):** `/playground [topic]` — the tutor explains → drills → quizzes →
  grades → logs misses → updates the deck. Pass any topic (creates the track if new), or
  no arg to drill what's due + the current track's weak spots.
- **Overnight (slow):** the `ultralearning` goal-loop extends the deck + skill map +
  drills for `current_track` and re-prioritizes from `weak-spots.md`, so the
  playground is loaded and personalized every morning. See `goals/ultralearning.md`.
