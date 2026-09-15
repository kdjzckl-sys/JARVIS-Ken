# LinkedIn post: how I built JARVIS, and how to build your own
# Drafted 2026-09-15. Manual post. Do not auto-publish.

I run a consulting business, a second startup, a full course load, an internship and two sports.

The expensive part was never switching between them. It was that the four I was not touching kept running as open tabs in my head.

So I built a chief of staff. 34 agents, 98 commands, 15 loops that run unattended overnight. Here is the architecture, and how to build one shaped to your work instead of mine.

Start with one file, not an app.

Mine is a single markdown file the assistant reads before every substantive answer. Who I am, how to talk to me, what is off limits. Ten operating rules. One of them is "this is not a task manager," because the first version tried to be one and I ended up with two task systems and trusted neither.

Split short-lived state from long-lived knowledge.

Two stores, one rule for sorting them. If deleting it in 30 days would be a relief, it is attention state: today's focus, what I parked, where an area stands. If deleting it would be a loss, it is knowledge: sources, people, concepts. Attention is 60 daily notes. Knowledge is 424 linked pages. Mixing the two is what makes a second brain rot into a folder nobody opens.

Make agents functions, not personalities.

Each one owns a surface. Lead research. Pipeline KPIs. Security audit. Email triage. Training. The names are not the point. The point is that "look into this" routes to something with a narrow tool set and a written scope, instead of one general assistant guessing what you meant.

Define done as a command that exits 0.

Every overnight loop has a gate: a real command that has to pass before the loop is allowed to call itself finished. A model saying "looks good" is not a gate. That one change is what took this from a demo to something I let run while I sleep.

Decide what never leaves, before you are picking models.

Every workload carries a sensitivity class. Anything that can contain client data, personal detail, credentials or product source is Class A, and Class A never routes to a third-party model, for any cost saving, from any part of the system. Unclassified defaults to Class A. If you write that rule after you have wired everything up, you will not enforce it.

Nothing sends.

It drafts every email, every message, every post. I send them. That is not a limitation I am planning to remove.

Every decision carries a kill condition and a date to check it.

Both written into the decision the day it is made. A weekly script reads them all and reports the ones past their check date. A bet nobody looked at again is not a decision, it is a hope.

Where to actually start: one file, one week of daily notes, and one job it does end to end. Mine was the morning brief. Everything above got added because something broke without it, which is the only good reason to add any of it.

Reply "JARVIS" and I will send you the skeleton: the file structure, the ten rules, and the three questions that decide which of your own work belongs in it first.
