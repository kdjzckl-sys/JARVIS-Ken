# The Skeleton
### Sent on reply "JARVIS" — the personal chief-of-staff build
### Auctus Systems & Ops · Kenneth Lionel · (917) 703-1115

You replied JARVIS, so here it is: the file structure, the ten rules, and the
three questions that decide what of your own work belongs in it first.

Two things before the structure, because they are the parts people skip and then
have to rebuild.

**This is a folder of markdown files, not an app.** No database, no framework, no
hosting. It is plain text in a folder that an AI assistant can read and write. You
can start it today and it will still open in ten years.

**Build it in the order below.** Every part of mine got added because something
broke without it. If you build the whole structure on day one you will have
scaffolding you never fill in, and an empty file teaches the assistant that empty
is acceptable.

---

## PART 1 — The file structure

```
your-name/
  CLAUDE.md            the standing brief. Read before every substantive answer.
  compass.md           what you are actually doing this quarter. Sacred; see rule 5.
  memory.md            durable facts about you and your work.
  inbox.md             the catch-all. Anything unrouted lands here.

  journal/
    daily/YYYY-MM-DD.md    one per day: top 3, blocks, log, wins, open loops
    weekly/YYYY-Www.md     the review

  decisions/
    YYYY-MM-DD-slug.md     one file per consequential call. Append-only.

  areas/
    <area>/state.md        where each area of your life stands right now

  wiki/                    long-lived knowledge: sources, people, concepts
```

**Build order, one per week:**

1. `CLAUDE.md` and one week of `journal/daily/`. Nothing else. Do this for a week
   before adding anything.
2. `compass.md`, once you have noticed which of the daily entries keep recurring.
3. `areas/<area>/state.md` for the two or three areas that keep interrupting you.
4. `decisions/`, starting with the next real decision you make.
5. `wiki/`, last, and only if you are genuinely accumulating knowledge worth
   keeping. Most people do not need it in month one.

**The one structural rule that matters.** Two stores, sorted by one question: *if
this were deleted in 30 days, would that be a relief or a loss?* Relief means it
is attention state — today's focus, what you parked, where an area stands; it
lives in `journal/` and `areas/`. Loss means it is knowledge, and it lives in
`wiki/`. Mixing them is what turns a second brain into a folder nobody opens.

---

## PART 2 — The ten rules

These are the operating rules out of my own `CLAUDE.md`, generalised. Put them in
yours, in your words, and change the ones that are wrong for your work. The point
is not these ten. The point is that the rules exist in writing before you need
them, because every one of them was written after something went wrong.

1. **Read the standing files before answering anything substantive.** Compass,
   memory, today's note. An assistant that answers from nothing gives you generic
   answers confidently.

2. **Never edit a decision retroactively.** Append a new one that supersedes it.
   The value of a decision log is that it records what you believed at the time,
   including when you were wrong.

3. **When in doubt about where something belongs, put it in the inbox** and route
   it later. Ambiguity at capture time is what stops people capturing.

4. **Route anything that spans more than one area to a sub-agent.** Keep the main
   thread clean. A conversation that tries to hold four contexts holds none.

5. **One file is sacred.** Mine is the compass, and only an explicit refresh
   command may modify it. If the assistant can quietly rewrite your definition of
   success, you no longer have one.

6. **If you are working on something and have not declared an intent, get asked
   once.** Then it drops it. Once is a prompt; twice is nagging.

7. **At the end of a real session, get asked what you are still carrying.** The
   cost of a busy life is not switching. It is the areas you are not touching
   still running in your head. Parking them is the whole product.

8. **This is not a task manager.** Keep task state wherever you already keep it.
   Two task systems means you trust neither. I wrote this rule after building the
   second one.

9. **Name what it will not do, and write the reason next to it.** Mine will not invent
   a number to fill a blank. Yours will have its own. Write the reason down, because the rule
   gets tested on the worst day, and future-you under deadline pressure is not a
   reliable judge.

10. **No fabrication.** When it does not know, it says so. When a file is empty, it
    stays empty. An assistant that invents plausible content for a file you never
    filled in has taught you to distrust every file.

**Two more that are not negotiable if the thing ever runs unattended:**

- **Nothing sends.** It drafts every email, message and post; you send them. This
  is not a limitation to remove later.
- **Decide what data never leaves before you pick models.** Classify every workload.
  Anything that can contain client data, personal detail, credentials or source is
  the protected class, and the protected class never routes to a third-party model,
  for any cost saving, from any part of the system. Unclassified defaults to
  protected. Write this rule *before* you wire anything up, because after is when
  it stops being enforceable.

---

## PART 3 — The three questions

Run these against your own work, in order. They decide what the first job is.

**Question 1 — What do you do at the same time every day, badly, from memory?**

That is the first job, and it should be the only job for a month. Mine was the
morning brief. It works because the input is the same every day, the output is
the same shape every day, and you will notice immediately when it is wrong. Do
not start with the most valuable thing. Start with the most repetitive thing,
because repetition is what makes the errors visible.

**Question 2 — What are you carrying that has no file?**

List the things running in your head right now that live nowhere: a client
conversation you have not logged, a decision you keep re-making, a number you
keep recalculating. Each one is an area that needs a `state.md`. Anything you
have re-derived twice is a file you should have written after the first time.

**Question 3 — For each job you want it to do, what command proves it worked?**

If you cannot name one, that job is not ready to be automated — it is ready to be
*drafted* for you and reviewed by you, which is a different and perfectly good
thing. Anything that runs while you sleep needs a gate: a real command that has to
exit clean before the work counts as finished. A model saying "looks good" is not
a gate. This one change is what moved mine from a demo to something I let run
unattended.

---

## What to expect

The first week feels like overhead. Around week three the assistant starts
answering with context you did not have to restate, and that is when it starts
paying. The agents, the loops and the overnight runs are all month-three problems.
They are not what makes it work. The file is what makes it work.

If you build one and want a second pair of eyes on the structure, send me the
`CLAUDE.md` and I will tell you which rule you are missing. That offer is real and
it is free — I want to see what other people's rules look like.

— Kenneth Lionel
Auctus Systems & Ops · (917) 703-1115 · auctussystemsops.com
The Bottleneck: Real Estate, Tuesdays at 7am: auctussystemsops.com/newsletter
