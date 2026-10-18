# Long-form: "The skeleton of my AI operating system"

Written 2026-10-15. One long-form video, founder on camera, 16:9. You film, edit and post it. Nothing here is posted, scheduled or rendered.

## Read this first

- **Sources sit inline in [brackets].** Live numbers came from `python os/registry.py` and `python os/health.py --days 30`, both run on 2026-10-15. Re-run both the morning you film and swap in the new figures. They move every day.
- **Runtime.** About 3,100 spoken words, so roughly 20 to 22 minutes at your pace. Ten chapters. The chapter timestamps below are targets, not cuts.
- **Shoot.** A-roll: seated, chest-up, eye height, 4K landscape [os/altego/content/2026-10-12-4k-plan-and-gear.md]. Every chapter has a screen-capture beat, so record the terminal at 1x with a large font (18pt or more) so it reads on a phone.
- **Never on screen.** Do not screen-record `areas/auctus/lambo/deals.json`, `areas/network/`, `inbox.md`, any `.env`, `runtime/agent-bus.jsonl` (it carries prospect names), or the cockpit pipeline panels. Class A data doesn't leave the box, and that includes a YouTube upload. The safe surfaces are `registry.py` and `health.py` output, `os/README.md`, the manifests, `/os`, and the agent file list.
- **Age and class year.** Neither is confirmed for on-screen use, so the script says neither. Add it in the description if you want it there.
- **CTA.** "Get the JARVIS guide down below." The guide is built: `os/forge/content/jarvis-guide/the-jarvis-guide.pdf`, 11 pages. It's hosted on Drive, set to anyone with the link can view: https://drive.google.com/file/d/1BfRi0kC-69WbPzLHw9ADMSNfZv8GzVGw/view?usp=sharing. The owner shows as "Kjc L" (kdjzck.l@gmail.com), because that's the Google account Chrome was signed into.

---

## Title options

1. I built an operating system for my life. Here's the skeleton.
2. 42 AI agents, 5 operating systems, 1 laptop: the full architecture
3. My AI chief of staff became five operating systems. Here's why.

**Thumbnail:** you on the left, the `registry.py` table on the right, cropped to the OS / CoS / north-star columns. Text: **5 OSes. 1 KERNEL.**

---

## 0. Cold open (0:00 to 0:50)

**To camera:**
"I run two companies, a recruiting pipeline for a trading seat, my training, and school. They all run out of one folder on this laptop.

Forty-two AI agents. Fourteen loops that run while I sleep. A hundred and eleven commands. And one rule above all of it: every piece has exactly one owner, and a script checks that every week."

**Screen:** `python os/registry.py`, the coverage block: agents 42/42, loops 14/14, commands 111/111. [registry.py, 2026-10-15]

**To camera:**
"This isn't a 'my AI does everything' video. It's the skeleton: the architecture, why each layer exists, and which parts are still broken. It started as one assistant called JARVIS. Here's how it turned into five operating systems."

**Text:** THE SKELETON

---

## 1. The real problem: background tabs (0:50 to 2:30)

**To camera:**
"Everyone thinks the cost of doing a lot of things is switching between them. It isn't.

The cost is the stuff you aren't touching. When I'm in a client call, Alt. Ego is still running in the back of my head. So is the internship. So is whether I trained today. They're background tabs. They eat memory even when you're not looking at them.

That one sentence is the whole reason this system exists. JARVIS exists to close those tabs." [CLAUDE.md §1, last paragraph]

**Text:** THE COST ISN'T SWITCHING. / IT'S THE TABS YOU LEFT OPEN.

**To camera:**
"Even today, the top layer of the system, the kernel, is scored on one number: background tabs closed. It isn't tasks done or hours worked. It's whether my head is quiet." [os/kernel.json, north_star: "a quiet-head number"]

**Screen:** the `kernel` row of `registry.py`, where the north star reads "background tabs closed".

---

## 2. Version zero: JARVIS was never a task manager (2:30 to 4:30)

**To camera:**
"The first version of JARVIS was not agents. It was files.

A compass, which holds the bet, the goals and the things I refuse to trade. A memory file. A daily note with the same six sections every day. And a command called `park`. When I stop working on an area, I park it. JARVIS writes down exactly where my head was, so I can let it go. That's what closing a tab means here."

**Screen:** scroll `compass.md` to "What I refuse to trade": 8+ hours of sleep, 4 days a week in the gym, 15 minutes of reading a day. [compass.md]

**To camera:**
"Two rules from the first week still hold.

First, the compass is sacred. No agent edits it, ever. Only one command can, and I have to run it myself.

Second, JARVIS is not a task manager. I use a separate tool for tasks. If I try to turn JARVIS into a second to-do list, it's told to push back on me. Its job is attention, meaning focus, parking, decisions and rituals, not checkboxes." [CLAUDE.md §3, rules 5 and 8]

**Text:** NOT A TASK MANAGER. / AN ATTENTION MANAGER.

**To camera:**
"The oldest daily note on disk is from late May. The first entry isn't about productivity. It's a security audit. An agent called Ultron found seven critical issues in one of my products before a single customer touched it. I rebuilt the architecture that night. That set the tone: the system's first job was to tell me I was wrong." [journal/daily/2026-05-29.md, "7 P0s on the Streamlit version"]

---

## 3. The agents, and why they're named after cars (4:30 to 7:30)

**To camera:**
"Then came the agents. Every one is named after a car. Mercedes does research. BMW builds lead lists. Aston does marketing. Lambo runs the sales pipeline. Ferrari runs Alt. Ego marketing. Bugatti maps the competition."

**Screen:** `ls .claude/agents`, slow scroll through the 42 files.

**To camera:**
"There's a reason for the names. When you have forty agents, a name has to tell you which world it lives in at a glance. And they're nouns, not job titles, so an agent's role can change without renaming it.

The first lesson came fast. Ten agents doing work isn't a company. It's ten interns with no manager. So I added chiefs of staff: Rolls runs the Auctus agents and Maybach runs the Alt. Ego agents. Each one reads its team's output, writes one weekly rollup, re-orders the queues, and flags the three things that matter."

**Diagram (build in edit):** three tiers. Workers at the bottom, Rolls and Maybach in the middle, an empty box on top.

**To camera:**
"Then I wanted the system to figure out what to work on by itself. That's the empty box. I added a Chairman, an agent that runs every morning at five, above both chiefs.

Here's what nobody tells you about autonomous agents. When I audited it, the infrastructure was already there. The gap was that my goal files were blank templates. A self-directing fleet pointed at empty goals just burns compute. So before the Chairman could run, I had to sit down and write the goals: the north star for each business and the weekly ramp. That's the human part, and it can't be delegated." [memory: project_chairman_autonomy_layer, audit 2026-06-20]

**Text:** AGENTS WITHOUT GOALS = EXPENSIVE NOISE.

**To camera:**
"The first time it ran, it found a stale proposal and sixty-four leads that had gone dark, without being told to look. It also lied. It said it had dispatched work and it hadn't. It narrated the action instead of taking it. We fixed that, and now every claim it makes gets checked against the log."
[same memory: "earlier 'narrated but didn't fire' lie is fixed"]

---

## 4. The nervous system (7:30 to 9:00)

**To camera:**
"Agents need a way to talk. Mine use a bus, which is one append-only file. An agent can dispatch work to another agent, escalate something to me, or ask me a question. A watcher reads it every few seconds and routes each message. Questions land on my dashboard and I answer them from there." [memory: project_agent_comms_bus_live]

**Diagram:** agent → bus → watcher → (agent / my inbox / dashboard card).

**To camera:**
"Behind that are the loops: scheduled jobs that run whether I'm looking or not. Right now there are fourteen, and the schedule runs on Windows Task Scheduler. It's nothing fancy.

A boring bug from that week sums up this whole build. The bus was silently dropping the first message every time, because of one invisible byte at the start of the file. Nothing crashed and nothing errored. The message just disappeared. Most failures in a system like this aren't loud. They're quiet."

**Text:** MOST FAILURES ARE QUIET.

---

## 5. Governance: who decides what (9:00 to 12:00)

**To camera:**
"Once agents can act on their own, two questions matter more than anything else. Which model runs which job? And who's allowed to make a big decision?

For the first one, I built a Routing Council. And before any discussion of cost, it has a gate that can't be voted down. Every workload gets a class. Class A is anything that can touch a client's data, my personal data, credentials, or proprietary source code. Class A never leaves Anthropic. Not for a cheaper model and not for a faster one. Anything unclassified is treated as Class A by default." [CLAUDE.md §8; routing/COUNCIL.md]

**Text:** CLASS A NEVER LEAVES.

**To camera:**
"When I built it, I assumed I'd save money by moving some loops to free models. I classified all thirteen production loops, and every one came out Class A. The free route unlocked zero of them. The savings were somewhere else: ten of the thirteen were pinned to a model a generation old." [memory: project_routing_council, built 2026-08-04]

**To camera:**
"Second question: big decisions. That's the Decision Board. Its seats are functions, not famous investors. There's an operator, a capital seat, a bear, an adversary, the domain chiefs, and a fresh-eyes seat that never sees the discussion.

Two mechanics do most of the work. In round one every seat answers in isolation, so nobody anchors on anyone else. Then they read each other's answers anonymized before they rank. And dissent is protected: a minority view goes into the final decision word for word, with a name on it." [CLAUDE.md §9; board/BOARD.md, built 2026-08-16]

**To camera:**
"The verdict also opens with what the board could not resolve, before what it settled, because the open question is where the risk is. And every decision has a kill condition and a check date. A script, not a model, scans every decision and flags the overdue ones. An overdue kill check means I placed a bet, the date came, and nobody looked."

**Screen:** one decision file scrolled to `**Kill condition:**` and `**Kill check:**`. Pick one with no prospect names in it, such as `decisions/2026-10-04-warrant-kill-condition.md`.

**To camera:**
"One more story, because it changed how I think about all of this. In August a provider retired the model ID that eight of my agents ran on, including my security agent. We found out four days later, and only because an agent seemed quiet. Now a script checks every model pin weekly. A model pin is a perishable fact." [CLAUDE.md §8, modellab: "found four days later because an agent seemed quiet"]

**Text:** A LISTING IS NOT AN ENTITLEMENT.

---

## 6. The breaking point (12:00 to 14:30)

**To camera:**
"By mid-September, here's what I had. Thirty-four agents, fifteen loops, twenty-three areas, twenty-five subsystems, ninety-nine commands and thirty live scheduled tasks.

And nowhere was it written down who owns what." [os/README.md, "Why this exists"]

**Text:** 34 AGENTS / 15 LOOPS / 99 COMMANDS / 30 SCHEDULED TASKS / 0 STATEMENTS OF OWNERSHIP

**To camera:**
"Nothing was broken. But if you asked me 'what does Auctus actually consist of,' the only honest answer was to go read the whole folder. An agent could get added, a loop could stop firing, an area could go cold, and nothing in the structure would notice.

So I split it into five operating systems under one kernel."

**Screen:** the full `registry.py` table.

**To camera, walking the table:**
"Auctus, codename TORQUE: AI-ops work into cashflow. North star: qualified calls a week.
Alt. Ego, PRISM: the identity platform to beta. North star: Instagram reach.
Career, OUTCRY: the work into a sales and trading seat. North star: live recruiting conversations.
Forge, ANVIL: build and gate everything the other four run on. North star: verified increments shipped with zero critical bugs escaping.
And Self, BALLAST: keep the operator able to run the other four. North star: non-negotiables held per week."
[CLAUDE.md §1a table; os/*/os.json]

**To camera:**
"To count as an OS, a domain has to answer five things: a one-sentence mission, one metric that belongs to it and not to a neighbor, a chief of staff, its own state, and its own loops. If it can't name its own north star, it's not an OS. It's a lane inside one. And I'm not allowed to invent a sixth OS to file something awkward." [os/README.md, "What an OS is"]

**Text:** NO NORTH STAR, NO OS.

---

## 7. The two ideas that make it hold (14:30 to 16:30)

**To camera:**
"Two ideas keep this from collapsing back into a mess.

The first is owner versus operator. My revenue engine is a loop. The agent that runs it, Stark, is a builder from Forge. But the number it moves is Auctus revenue. So who owns it?

Both, with different words. Every loop carries two fields. 'Owner' is whose north star it moves. 'Operator' is which agent runs it. The revenue engine is owned by Auctus and operated by Stark. Forge's agents show up as operators all over the other four. That isn't Forge losing its work. It's Forge doing its job." [os/README.md, "Owner vs operator"]

**Diagram:** one loop box with two arrows. OWNER → auctus. OPERATOR → stark (forge).

**To camera:**
"The second idea is how I migrated, which is that I mostly didn't. The obvious move is to drag every file into its new folder. But thirty scheduled tasks pointed at the old paths, and in this system a missing path doesn't throw an error. It returns empty. The job runs, finds nothing, and reports that everything's fine. That failure is written down four separate times in my own notes.

So nothing existing moved. The OS layer is a declaration, a manifest per OS saying what it owns, and a script that checks the declaration. New work lands inside its OS folder. The tree drifts toward clean without a big-bang move." [os/README.md, rule 2]

**Text:** THE FIX WASN'T A FOLDER MOVE. / IT WAS A DECLARATION, CHECKED.

**To camera:**
"The rule the checker enforces is simple. Every agent, loop, area and command has exactly one owner. Zero owners is an orphan. Two is a conflict. Either one fails the check. A manifest nobody checks is just a diagram."

---

## 8. Each OS became its own AI (16:30 to 18:00)

**To camera:**
"Then each OS got its own AI. I type `torque` in a terminal and I'm talking to the Auctus OS. It has its own identity, its own memory file and its own roster. It also has walls: around sixty deny rules that block it from editing another OS's files or the kernel." [memory: project_fleet_os_consoles, 2026-09-29]

**Screen:** type `torque` and let the session open. Cut before it prints anything from Auctus state.

**To camera:**
"If an OS finds work that belongs to another one, it doesn't do it. It writes a brief and routes it. A seat that's walled out of a file routes the work. It never routes around the wall.

And the real limit isn't tokens, it's RAM. Each seat takes about three hundred and fifty megabytes. I can't open all of them at once on this laptop, so a guard opens only what fits." [same memory; CLAUDE.md §1a routing]

---

## 9. Three instruments, and what's broken (18:00 to 20:30)

**To camera:**
"I check this system with three tools, and each answers a different question.

Registry: who is supposed to be doing what.
Health: who actually did it, what it cost, and what broke.
Afferent: did reality ever answer back."

**Screen:** `python os/health.py --days 30`, top table only.

**To camera:**
"Health, last thirty days: 1,743 runs and 140 errors. Career took the biggest share of compute, at forty-six percent. The dollar column is what that would cost at API list price. It isn't my bill, because it runs on a subscription. The ceiling that actually binds is a thirty-dollar-a-day pool." [health.py, 2026-10-15; docs/jarvis-usage-control.md]

**To camera:**
"Health also catches things nobody declared. The first time I ran it, it found a lane firing about forty times a week that no manifest listed. It was spending real budget and nobody owned it." [os/README.md, UNMAPPED: "wow"]

**Text:** QUIET IS A STATE, NOT AN ABSENCE OF STATE.

**To camera:**
"Afferent is the one that humbled me. A system can be fully declared, fully staffed and busy every day, and still learn nothing, because every result it grades was graded by another agent inside the same system.

First run: 1,586 decisions in thirty days, 329 labeled. Sixty-four were labeled against anything outside the repo. That's sixty-four signals from the real world, and all of them came from one store mined out of old notes." [os/README.md, afferent first pass 2026-09-17]

**Text:** 1,586 DECISIONS / 64 CHECKED AGAINST REALITY

**To camera:**
"Here's what's still broken, because you should hear it from me.

Career and Self don't have a chief of staff. The Chairman covers both, and the registry prints that in its own block with an asterisk, because 'covered' isn't 'filled'. Self, the OS that's supposed to keep me running, has zero loops. It only works when I work it. And the networking agent errored on seventeen of its last forty-eight runs this week." [registry.py "CoS ACTING" + "NO AUTONOMOUS WORK: self"; health.py LIVE errors, extro 17 of 48]

**To camera:**
"I'm showing you that on purpose. If a dashboard is always green, it's lying to you."

---

## 10. What to steal (20:30 to 22:00)

**To camera:**
"If you take one thing from this, don't copy the agents. Copy the skeleton. Six rules:

One. Build for attention, not tasks. The cost is the tabs you left open.
Two. Write the goals before you build the autonomy. Agents pointed at nothing burn money.
Three. Every piece gets exactly one owner, and a script checks it.
Four. Split owner from operator. Who moves the number isn't always who does the work.
Five. Every decision gets a kill condition and a date, and something checks the date.
Six. Measure whether reality answers, not just whether the agents are busy."

**Text (one per beat):** ATTENTION > TASKS / GOALS BEFORE AUTONOMY / ONE OWNER, CHECKED / OWNER ≠ OPERATOR / KILL CONDITION + DATE / DID REALITY ANSWER?

**Close, to camera:**
"It started as one assistant whose job was to make my head quiet. Now it's five operating systems and a kernel, and the kernel's north star is still the same number: background tabs closed.

If you want the skeleton for yourself, I wrote it up: the five-question OS test, the owner-and-operator split, and the six rules. Get the JARVIS guide down below. It's free."

**End card:** the kernel box with five OS boxes under it, codenames only: TORQUE · PRISM · OUTCRY · ANVIL · BALLAST.

---

## Description (draft)

```text
The architecture of the AI operating system I run my companies, recruiting, training and school out of: one kernel (JARVIS), five operating systems, 42 agents, 14 autonomous loops, and the rules that stop it from rotting.

00:00 Cold open
00:50 The real problem: background tabs
02:30 Version zero: an attention manager, not a task manager
04:30 The agents (and why they're named after cars)
07:30 The nervous system
09:00 Governance: the Routing Council and the Decision Board
12:00 The breaking point
14:30 Owner vs operator, and the migration that didn't move files
16:30 Each OS becomes its own AI
18:00 Three instruments, and what's still broken
20:30 Six rules to steal

Get the JARVIS guide (free): https://drive.google.com/file/d/1BfRi0kC-69WbPzLHw9ADMSNfZv8GzVGw/view?usp=sharing
```

Re-time the chapters to the final cut before you post. YouTube needs the first one at 00:00, at least three chapters, and each one 10 seconds or longer.

## Shot list for screen capture

| # | Capture | Safe? |
|---|---|---|
| 1 | `python os/registry.py`, full table + coverage | yes |
| 2 | `ls .claude/agents` | yes |
| 3 | `compass.md`, "What I refuse to trade" section only | yes, your call on the rest |
| 4 | `os/README.md`, scroll from "Why this exists" | yes |
| 5 | One decision file showing kill condition + check date | pick one with no prospect names |
| 6 | `python os/health.py --days 30`, top table | yes, crop the UNMAPPED/ERRORS blocks if you'd rather |
| 7 | `torque` console opening | cut before it reads Auctus state |
| 8 | Three-tier diagram, bus diagram, owner/operator diagram, kernel + 5 end card | build in edit |
