# A lead list is not a pipeline

*Long-form companion to LinkedIn post 1 of 3. Every number here is checkable against the repo; sources at the bottom.*

I spent this summer as a business development intern at WOW Brand, a New York podcast studio. The job was guest acquisition: find New York small-business owners worth an episode, and get them to say yes.

When I arrived, the team was prospecting by hand from a pool of 61 names, using a template that got personalized in the first line and nowhere else. The obvious read is that outreach was the problem — the copy, the subject line, the follow-up cadence. That's the part of the funnel everyone can see, so it's the part everyone blames.

It wasn't the problem. Most rows in that pool were a company name and a general phone number, with no person on the other end of them. You cannot personalize your way out of not knowing who you're calling, and no amount of subject-line testing will fix a record that never identified a human being in the first place.

## The gate

I moved the work upstream and put a gate on the front of the pool. Three fields, all required.

The first is a named owner. Not "ownership," not "the management team." A person.

Second, a direct line to that person — not the front desk, not a general inbox three people share.

Third is what I'd call a sourced hook: one specific, verifiable detail about the business that's worth opening a call with, and that you could only know by having looked.

Miss any of the three and the record gets cut. Not padded, not enriched later, not flagged for review. Over the New York automotive rebuild alone, roughly twenty records went in the bin on exactly this basis — no findable owner name, a business that turned out to be an operator group rather than a shop, one that was out of geography entirely.

The gate is harsh on purpose, for a reason that took me a while to say out loud. An unqualified lead isn't worth less than a qualified one. It's worth less than nothing. Working it consumes the same slot in the day and produces the same optimism on the dashboard, then returns nothing at the end. Five hundred rows where four hundred are unreachable is a worse position than a hundred that all are, because the bigger number lies to you about how much work is left.

Where it landed: 61 verified owners to 1,192, each carrying an individually researched outreach packet — invite email plus phone-booking script, written off that owner's real hook instead of a merge field.

## The bug worth telling another intern about

The nightly sourcing pass carried an exclusion list, so it wouldn't re-source a business already in the pool. Sensible. It also wrote its output by replacing `leads.csv` with the batch it had just produced.

Individually fine. Jointly catastrophic. An exclusion list *guarantees* that every lead already in the pool is absent from the next batch, and replace-on-write then makes the batch the pool. So every night the system deleted everything it had ever done and kept only the last four hours of it.

That ran for four weeks. Nothing errored. The lane looked alive — it fired nightly, sourced new owners, wrote packets. Its one visible symptom was a quality gate that had started failing, 32 verified against a floor of 40, which reads like a sourcing problem rather than a data-loss problem. Meanwhile 251 finished outreach packets sat on disk with no lead attached to them.

Fixing it took carry-forward on merge plus a test that fails when a prior lead goes missing from the merged output. Recovery was less elegant: 211 rows pulled back out of git history, another 120 reconstructed from the headers of the orphaned packets. The pool went 38 to 331 to 355 in a single repair session, then kept climbing.

Two things I took away.

An accumulator that nobody tested for accumulation is a replacer. The word "merge" in the filename was carrying the entire weight of a guarantee no one had checked.

And a failing metric gets read as a quality problem long before anyone reads it as a plumbing problem, because quality is what we know how to have opinions about. That gate printed 32/40 for a month. Every reasonable interpretation of the number was wrong.

## What I'll claim and what I won't

1,192 verified owners, 1,192 packets. Sourcing and packaging. Not bookings.

I don't have a booking number and I'm not going to imply one — building the front of a pipeline and converting it are different jobs, and the second gets measured somewhere I don't own. What I will defend is why the first one is worth doing properly. It's the only part of outreach where effort compounds. Research done on a business holds; a phone number verified in July is still verified in October. Compare that to a clever subject line, which is worth exactly one send and then expires.

Which is the whole lesson. Personalization is a research cost, not a writing cost. You pay it before the message exists or you don't pay it at all, and the message is just where everyone tries to fake it.

---

**Sources.** Role and dates: `bin/resume/content.py` (WOW). Pool growth, the three-field gate, packet contents, and the merge bug with its recovery counts: `areas/internships/wow-brand/state.md`, entries 2026-07-08 through 2026-08-04. Current pool: `areas/internships/wow-brand/leads.csv` (1,192 rows) and `areas/internships/wow-brand/outreach/` (1,192 packets).

**Not claimed:** no bookings, meetings, or revenue. The repo records sourcing and packaging, not outcomes.
