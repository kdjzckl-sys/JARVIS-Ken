# Three edits for JARVIS (kernel files TORQUE can't touch), 2026-11-21

TORQUE's walls deny all three files. Each is a one-line change.

## 1. bmw's default target (option 2)

**Kenneth said:** "option 2", from os/auctus/site/2026-11-21-leads-vs-site.md: "Aim the leads at the site. Have bmw source firms with 50-999 people or $10M+ revenue."

**File:** `.claude/agents/bmw.md`, line 24.
- Now: "Default target shape unless the request overrides: **$5M-$250M revenue, 25-500 headcount, US/CA, ops-heavy, no in-house AI team**. (For real-estate brokerages, headcount/revenue bands flex down -- a 12-agent brok..."
- Proposed: "Default target shape unless the request overrides: **$10M-$1B revenue or 50-999 people, US/CA, ops-heavy, no in-house AI team** (Kenneth 2026-11-21: aim the leads at the site's mid-market audience). Real-estate brokerages qualify at 50+ agents or 3+ offices."

The matching bands in bmw's scheduled prompt and lanes are routed to ANVIL: `os/auctus/routed/2026-11-21-bmw-midmarket-anvil.md`.

**Worth filing as a decision.** This changes the ICP the whole outbound runs on. Suggested kill check: 2027-01-31. Kill if fewer than 2 qualified calls come from 50-999-person firms by then.

## 2. Sales-school pointers in four agent files

TORQUE wrote these into the agents' own MEMORY.md files on 11-21, then reverted them, because those files are "written by <agent> only". The pointer belongs in each agent file's "Read before" block instead.

| File | Line to add |
|---|---|
| `.claude/agents/maverick.md` | Before a rep: `os/auctus/sales-school/PLAYBOOK.md` and the topic's card; drill = `areas/sales-trainer/library/drills/sales-school.json`. |
| `.claude/agents/lambo.md` | Before scripting a call or answering a reply: `os/auctus/sales-school/PLAYBOOK.md` and `EMAIL-SYSTEM.md`. |
| `.claude/agents/cruise.md` | Before drafting: `os/auctus/sales-school/EMAIL-SYSTEM.md`. Drafts still pass human_voice and the send gate. |
| `.claude/agents/apex.md` | Before drafting a DM: `os/auctus/sales-school/EMAIL-SYSTEM.md`. LinkedIn stays by hand. |

The files these point to fill in as the loop's cards pass. Its first run started 2026-11-21 23:00.

## 4. A decision to file: newsletter email to subscribers

**Kenneth, 2026-11-22:** subscribers "should get an email notification about the signup and the newsletters when they publish".

This is a standing exception to "nothing auto-sends", for people who subscribed on the site only:
- `send_issue.py` broadcasts each newly published issue to the Resend segment;
- `/api/subscribe` sends a confirmation;
- the prospect list is never included.

The decision file also supersedes "email send stays manual, forever" in areas/auctus/newsletter/README.md for subscribers. Setup: `os/auctus/site/2026-11-22-resend-setup.md`. Suggested kill check: 2027-02-28. Kill on a spam-complaint rate over 0.3%, or a bounce rate over 2%.

## 3. The manifest line for the sales school

**File:** `os/auctus/os.json`, `scheduled_tasks`. Add `"JARVIS-WF-torque-sales-school"` after `"JARVIS-WF-torque-funding-apply"`. The task was installed on 2026-11-21 at 22:04, on Kenneth's "approve".

## Done (JARVIS, 2026-11-22)

All four landed on Kenneth's hand-off.
1. `.claude/agents/bmw.md` default band is now $10M-$1B or 50-999 people. Decision: `decisions/2026-11-21-auctus-icp-midmarket.md` (kill check 2027-01-31). The ANVIL brief for the scheduled prompt and lanes is still open.
2. The sales-school pointers are in maverick (its "Read this before every session" block), and in lambo, cruise and apex (a new "## Read before" block under AGENT-HOME, which survives `homes.py`). Each one says to skip a file that doesn't exist yet, because PLAYBOOK.md, EMAIL-SYSTEM.md and drills/sales-school.json aren't on disk.
3. `os/auctus/os.json` now lists `JARVIS-WF-torque-sales-school` (the task is installed and was running at 2026-11-22 ~01:00).
4. Decision: `decisions/2026-11-22-newsletter-subscriber-email.md` (kill check 2027-02-28). `areas/auctus/newsletter/README.md` now carries a superseded-for-subscribers note under "stays manual, forever". The manifest's hard_rules line "Nothing auto-sends" was left as written. It's now contradicted by two decisions (cruise 09-28 and this one), so TORQUE should reword it to name the exceptions.
