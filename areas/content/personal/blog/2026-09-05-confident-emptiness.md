# Confident emptiness

*Long-form companion to LinkedIn post 2 of 3. On eight months building a personal operating system, and the three bugs that taught me more than any of the features.*

I run two companies, a 3.9 GPA, an internship, and a training block. The expensive part was never switching between them. It was that the four I wasn't touching kept running as open tabs in my head, and a background tab costs you attention whether or not you look at it.

So I spent the last eight months building the thing that closes them.

JARVIS is my operating system: 1,345 commits, 34 agents, 15 autonomous loops, a voice orchestrator, a cockpit, and a second brain of 413 pages that everything reads from before it answers. Agents source leads, triage email, watch competitors, draft outreach, run a weekly review, and score decisions against kill conditions I set when I made them.

Almost none of the hard part was intelligence. It was constraints.

Three of the worst bugs I've shipped had nothing to do with a model being wrong. In each case every component worked and every log read normal, while the system as a whole did nothing.

## One: the store that was never written to

There's a learning loop in the content lane. Post something, log the outcome, and a reflection pass turns real results into lessons the next draft inherits. Built and cron-scheduled.

Its ground-truth store sat at zero bytes for months.

Not a discipline problem, which is what I assumed for about ten minutes. The registration script read a flat file at `areas/content/auctus/drafts/post.md` that nothing in the pipeline ever wrote, while the loop's own gate counted reels in a completely different directory. Two content systems that had never touched each other. On top of that, the API action that marks a piece as posted existed and had never once been called.

The consequence is what makes it worth writing down. Every lesson in every content ledger — and there were plenty, all well-written — was the model grading its own writing with zero market signal behind it. A loop that improves against its own judge compounds craft, not results. It just gets more confident, at greater length.

The fix was to make registration a side effect of marking something posted, in the one place a human actually clicks, rather than a separate step that depends on remembering. The rule I wrote down afterward: when a learning loop looks healthy, check that its ground-truth store has bytes in it before you trust anything it produced.

## Two: the outreach lane that never sent

A relationship CRM, four desks, agents sourcing contacts daily and drafting messages in my voice for me to approve and send.

Standing numbers when I finally audited it: 145 contacts sourced, 140 through the completeness gate, 91 with a draft written, 57 clearing the research bar, 4 verdicts ever recorded, 1 queued. Zero sent. For the life of the system.

The diagnostic tell was one empty column. `last_touch` was blank on all 145 files, and so was `first_touch`. Every date in the CRM was a plan and never an observation. The 202 logged "touchpoints" were the agent recording that the agent had found somebody. The system was measuring its own activity and calling it a relationship.

Which means reply rate and warmth weren't merely unbuilt. They were uncomputable, because not one interaction had ever been observed. That's the structural gap against a real CRM, which pulls email and calendar automatically and scores strength off actual recency.

Then I went looking at the surface where sending happens, and found three defects stacked on the send path.

The worklist didn't scroll. A missing height class on one container meant 7,444 pixels of rows rendering into an 861-pixel frame — 121 of 135 contacts unreachable by scroll and by keyboard both, because scroll-into-view silently no-ops in a container that doesn't scroll.

The draft pane showed editorial notes instead of messages on eight contacts, because the parser picked the longest blockquote in the file. LinkedIn notes cap at 300 characters while the annotations above them run to four figures, so the rule was reliably backwards on the channel that carried half the drafts.

And a retired draft, kept for the diff, hard-blocked the live draft underneath it — on rows one and two of the worklist. The two most overdue contacts on the board, both with finished, within-limit messages ready to go.

None of those is a big bug. All three sat between a finished message and a sent one.

## Three: the gate that reported green on code that didn't compile

A commit in one of my repos shipped with the message "Gate verified → EXIT:0." The code in it did not typecheck. Two real type errors, in two files, in the diff.

TypeScript's incremental build cache is the mechanism. With a warm `.tsbuildinfo`, `tsc` decides it can skip the changed files and reports clean. The gate ran, the gate passed, the gate was lying, and the commit message recorded the lie in git history where it will outlive me.

That gate wrapper ran nightly against every automated build in the system. Everything it green-lit before I caught it now carries an asterisk I can't retroactively remove.

The follow-on find, weeks later in an unrelated audit, was that one of those `.tsbuildinfo` files was itself tracked in git. The stale cache wasn't a local artifact. It was checked in, distributed, and would poison a fresh clone.

## The shape they share

None of these is a model failure. No LLM hallucinated. In all three cases a deterministic system reported success while doing nothing, and it reported it in exactly the register a working system uses.

That is the real failure mode of automation, and it does not get better with a better model. A better model makes it worse. The output stays plausible for longer before anyone thinks to check.

So most of what I've built since is boring on purpose. Every decision gets a kill condition and a date, and a script buckets them by whether the check date has passed, so a bet nobody looked at surfaces itself. The decision log is append-only. You supersede; you don't edit. A decision revised in place is a decision you can no longer learn from, because the version that was wrong is gone. And anywhere a model wasn't earning its cost, there's a deterministic check instead.

One more, learned the expensive way: check the instrument before you blame the worker. That outreach gate posted a nine-day failing streak reading "drafts today: 0" while drafts were being written normally. The parser only counted a marker at column zero, and the agent had been indenting it under a bullet. The streak was the ruler, not the work.

Autonomy is easy to demo. It's expensive to trust.

---

**Sources.** Counts: `git rev-list --count HEAD` (1,345), `.claude/agents/` (34), `bin/loops/configs/` (15), `JARVIS/wiki/pages/` (413). Ground-truth store: memory `project_ground_truth_seam_never_fired`. Outreach funnel, the empty `last_touch` column, and the three board defects: memory `project_network_crm_dashboard` (2026-08-28 pass). False-green gate: memory `project_false_green_gate_tsbuildinfo`. Column-zero gate marker: same CRM memory, 2026-09-02 entry.
