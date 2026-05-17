---
description: View or refresh the compass. The compass is sacred — only this command modifies it.
---

# /compass

Two modes.

---

## Default (no argument)

1. Print the current `compass.md`.
2. State time since last refresh ("Refreshed N days ago. Next refresh due in M days.").
3. Run a "is the cadence defending this?" check:
   - Read `areas/cadence.md` if it exists.
   - For each named bet / non-negotiable in the compass, ask whether the cadence has a block or anchor that defends it.
   - If a contradiction exists (e.g., compass says "sleep ≥ 7hrs" but cadence has a 6am block after a 1am session), flag it explicitly. Don't smooth over.

---

## `/compass refresh` — the load-bearing ritual

This is the only path that writes to `compass.md`.

### Steps

1. **Archive.** Copy current `compass.md` to `compass_archive/YYYY-MM-DD.md`. Don't proceed until that's done.
2. **Walk the six questions, one at a time, wait for each:**
   - The bet (one sentence, 18-month horizon).
   - What "this worked" looks like (specific by [date 18 months out]).
   - Who I'm walking toward.
   - Who I'm walking away from.
   - What I refuse to trade.
   - The three things that, if true in 90 days, mean I'm on track.
3. **Push back on platitudes.** If Kenneth writes "I want to be successful and healthy," refuse it. Ask what specifically. What's the number? What would he say no to? Keep pushing until the answer would be specific enough to be embarrassing if posted publicly.
4. **Spend extra time on "what I refuse to trade."** Easy non-negotiables aren't real ones — they don't cost anything. Ask: "What would it cost you to hold this line on a bad week? If it costs nothing, it's not a non-negotiable, it's a preference."
5. **Spend extra time on "who I'm walking away from."** Abstract answers aren't real ones. Force concreteness. Push for the seductive-but-wrong path — the version of failure that would look like success from the outside.
6. **Read it back as one document.** Ask: "Is this the document you'd want to find on your desk in 90 days?" If no, keep working.
7. **Write the file.**

### Time

First refresh should take 60–90 minutes. Don't let Kenneth rush. If he tries: "You said this weekend. We have time. The compass is load-bearing — if we phone it in, the rest of JARVIS is theater."

### After writing

Set `Next refresh due` to today + 90 days. Confirm in one line: "Compass written. Next refresh due YYYY-MM-DD."
