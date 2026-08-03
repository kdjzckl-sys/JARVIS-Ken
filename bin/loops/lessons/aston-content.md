# Lessons: aston Auctus content

The self-improvement ledger for the eval-driven aston content loop. aston reads
this before every draft and treats each lesson as a HARD CONSTRAINT. reflect.ps1
appends new lessons distilled from winning posts (newest first, capped at 12).

Every lesson must be concrete and falsifiable and carry its evidence (the score
delta that proves it). Vague lessons ("write better hooks") are worthless - they
don't constrain the next draft. Kenneth prunes anything that stops being true.

Ground truth: a [GT]-tagged lesson came from REAL outcomes (booked calls), not the
judge - it OVERRIDES any judge-taste lesson it conflicts with. [GT] lessons are
written by reflect-gt.ps1 from the performance log. To feed it: when you post a
draft, run `log-post.ps1 register`; a few days later `log-post.ps1 outcome -Id <id>
-Calls <n>`. The Sunday reflect pass turns those outcomes into [GT] lessons and
reminds you which posts still need an outcome logged. No [GT] lessons yet - the log
is empty until you post + log the first ones.

## Lessons (newest first)
- [2026-07-29] Can you paste the artifact (the actual draft/copy that passed the bar)? Once I have it, I'll check it against the existing lessons and name at most one new one.
- [2026-07-05] Pair a false diagnosis against the real one in one contrastive beat ("They thought they had a staffing problem. They had a seam problem.") to relabel the reader's pain. It shifts blame from their people to the system, which lets the copy stay blunt (e.g. "$18-an-hour data entry") without insulting their team - a distinct lever from the quantified hook. Evidence: the winning post's line 3 + CTA echo the coined label ("Reply 'seam'").
- [2026-07-05] Open line 1 with a hard number (a dollar figure or an hour count), not a benefit claim. Evidence: quantified hook scored hook=85; the vague-benefit "leverage AI to unlock synergies" opener scored hook=8.
- [2026-07-05] Ban abstraction nouns ("leverage", "synergies", "solutions", "cutting-edge"); name the concrete mechanism instead. Evidence: buzzword copy scored specificity=3 / voice=2; concrete-mechanism copy scored specificity=92 / voice=88.
- [2026-07-05] Reframe the buyer's problem by renaming it ("you have a seam problem, not a staffing problem") before pitching the fix - it lifts hook and psychology together. Evidence: the reframe post cleared the 82 bar on the first revision after the flat version fell short.
