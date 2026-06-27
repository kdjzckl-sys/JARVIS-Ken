# Learning playground

A place to learn things *fast* — by retrieval and drilling, not passive reading.
Speed comes from the method: explain once, then make Kenneth recall it, grade hard,
and bring back whatever he missed. This dir is the persistent memory that makes it
personalized and lets the overnight loop prep it.

## Files

- `deck.jsonl` — the spaced-repetition deck. One card per line:
  ```json
  {"id":"fin-duration-01","track":"finance","q":"...","a":"...","due":"2026-06-28","reps":0,"misses":0,"ease":2.5,"added":"2026-06-27"}
  ```
  Scheduling (simple, model-maintained): miss → `due` = tomorrow, `misses`++, `ease`
  down. Correct → `reps`++, `ease` up, `due` = today + round(reps * ease) days.

- `weak-spots.md` — running log of what Kenneth keeps getting wrong. The tutor reads
  this to focus the session; the overnight loop reads it to build new drills.

- `log.md` — one line per session (date, track, cards seen, hit rate, what to hit next).

## How it runs

- **Daytime (fast):** `/playground [topic]` — the tutor explains → drills → quizzes →
  grades → logs misses → updates the deck. Pass any topic for ad-hoc, or no arg to
  drill what's due + the current track's weak spots.
- **Overnight (slow):** the `ultralearning` goal-loop extends the deck + skill map +
  drills for `current_track` and re-prioritizes from `weak-spots.md`, so the
  playground is loaded and personalized every morning. See `goals/ultralearning.md`.
