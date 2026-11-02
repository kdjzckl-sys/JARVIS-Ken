# Pitch Council verdict: Keel (run 2026-10-29, votes cast 2026-11-01)

Chair: ANVIL (non-voting). Count: `tally.py` (tally.json in this folder). Pitch: PITCH.md (2026-10-29 14:18, unchanged). Fact pack: FACTS.md (clerk, 46 sources, 8 UNSOURCED).

## 1. Unresolved (what the council could not settle, and what would)

1. **Whether any founder other than Kenneth wants this.** No founder has seen the prototype. PITCH.md's "what they do today" is UNKNOWN, and no founder conversation is logged (graham, bezos, andreessen, hoffman). The council has never met a customer, and customers outrank it in both directions (COUNCIL.md §1). **What settles it:** the test five seats converge on, run by hand at $0: 10 named founders or solo execs with no human EA, not friends of the project, each walked through the prototype. Count how many ask to keep using it, ask when it ships, or offer to pay (graham, thiel, bezos, jobs, andreessen all set a version of this; their pass lines run 3-5 of 10).
2. **How universal the "already shipped" competition really is.** Every seat leans on ChatGPT Pulse, Google CC and Copilot in Outlook already doing "push, not prompt". FACTS.md records them as narrower than the votes read: Pulse is a Pro preview (no Plus rollout confirmed), Google CC is in Labs early access, and Copilot's agentic Outlook needs Frontier enrollment plus a $21/user/mo Copilot Business add-on (FACTS lines 35-42, 115, 200-202). Fyxer ($30-50 list, ~$7.9/user/mo realized, 180,000+ users) and Cora ($20) are shipping and priced (FACTS 15-16, 29). The direction holds; the "same buyer, same price, today" claim is partly overstated. **What settles it:** a current availability check of those three, desk work.
3. **What Keel costs to serve.** The only measured number is JARVIS's ~$1,970/user/mo (musk, hoffman), and that is the precursor, not Keel. Keel v1 pins claude-haiku-5-5 for triage and claude-sonnet-5-5 for drafts behind a $25/mo budget guard that records spend, but no real inbox has run through it. **What settles it:** the token log from any real-inbox run (musk's falsifier: at or under $10/user/mo on 3 non-Kenneth inboxes).
4. **Whether a vertical cut changes the answer.** jobs: the pitch "dropped the vertical, the one cut that would make the moment Keel's own." The last vertical (NJ title & settlement) failed its Phase-0 gate 0 of 12 (registry, 2026-09-14), and no replacement has been named.
5. **How independent seven PASS votes are.** All seven seats run on one model and read one fact pack. A unanimous room is the case COUNCIL.md §1 warns about, and an error or framing in FACTS.md would carry into all seven votes at once. This verdict is strong on "the pitch as written does not survive"; it is weak evidence about the market itself. Only item 1 can fix that.

## 2. The call

**KILL, 0-7.** INVEST 0, PASS 7, VOID 0, quorum met. 4 of 7 was needed. Not close: five seats at HIGH, two at MEDIUM. A split this wide skips round 2 (COUNCIL.md §4 step 6).

**Procedure disclosure.** COUNCIL.md §4 step 4 dispatches the seven seats in parallel. This run ran them **one at a time** (RAM floor plus Kenneth's one-subagent rule, 10-29). Isolation came from sealing, not timing: each `r1-<seat>.md` was hashed, moved byte-exact into `.sealed-2026-10-29/` before the next seat ran, then hashed again (pre = post every time). All seven were unsealed together at 19:13 on 11-01 and re-checked against their seal-time hashes (7/7 equal) before tally.py ran. Every seat was also told not to read any `r1-*.md`, the sealed folder, or `v1/`, which was built after the pitch. Seal hashes (sha256): graham 459dd0bd…, thiel a7e0c35c…, bezos 1da9a590…, jobs ccbc0b9a…, andreessen 4416dc79…, hoffman d52464fb…, musk 200620b9… (full values in os/forge/2026-10-29-keel-council-status.md). The restate check passed: all seven restatements describe the same product (a $20-50/user/mo push queue of drafted replies, calendar moves and nudges for founders and solo execs with no human EA, approve/hold/kill, nothing sent without a tap).

## 3. The 14-day test

Not applicable (GREENLIGHT only). The convergent test in §1 item 1 is what would reopen it.

## 4. Votes

- **graham: PASS, HIGH.** No named user wants this urgently. The persona is invented, Fyxer/Cora/Google CC/Copilot ship the same morning push, every channel Kenneth has pointed at founders returned zero, and his own pushed JARVIS queues go uncleared.
- **thiel: PASS, HIGH.** No secret and no small market to own. Push-with-approval already ships to the same buyer at the same price (Cora, Fyxer, the inbox owners). It builds none of the four monopoly sources, and the pitch drops the repo's one secret-shaped claim, that horizontal assistants compete with free.
- **bezos: PASS, HIGH.** The launch press release has nothing new for the customer: "every assistant waits for you to ask" is contradicted by shipped products, 4 of 5 prototype cards are things those tools already do, the invoice card needs a connector the pitch leaves out, and there is no customer to quote.
- **jobs: PASS, MEDIUM.** The core moment reads in under 30 seconds, but its value rests on five hardcoded drafts nobody has tested. Without the vertical it is a horizontal queue on top of inboxes whose owners already ship drafts and reschedules.
- **andreessen: PASS, MEDIUM.** The category is real and growing, but nothing shows it pulling Keel rather than Fyxer and the platforms. The buyer segment is unsized, the leader realizes ~$7.9/user/mo against Keel's $20-50, and there is no waitlist and no founder conversation.
- **hoffman: PASS, HIGH.** No channel for the first 100 users, every channel in Kenneth's record converted at zero, no network effect or built-in virality (drafts go out under the user's name), and the margin to buy growth is unmeasured, while competitors already own distribution.
- **musk: PASS, HIGH.** No cost advantage at $20-50: Fyxer, Cora and Copilot sell there and Google bundles it. The human-EA price gap is already taken, and the only measured cost of the system being productized is ~$1,970/user/mo with no plan to close it.

Seat-cited sources outside FACTS.md (hoffman: Growth Unhinged and Indie Hackers on Fyxer's growth, Every on bundling Cora) were not re-verified by the chair. No vote hinges on them alone: the same Fyxer and Cora facts are in FACTS.md with sources.

## 5. Protected dissent

None. All seven seats voted PASS, so there is no minority position to carry. The two MEDIUM seats (jobs, andreessen) are not dissents. Their reservations are in their own files, unedited.

## 6. Opportunity cost (chair, non-voting)

Drafted 2026-10-29, before any seat voted, from compass.md and FACTS.md §5. Updated 2026-11-01 only where a fact moved.

- **The compass names two companies, and Keel is neither.** compass.md: Alt. Ego is the biggest bet and Auctus the cashflow engine (the refresh was due 2026-09-18, so the ranking is stale, but it's the only ratified one). On 2026-08-28 Kenneth placed Keel as "a project, not a company… must not compete with the first for hands" and logged "Decided against a third company." The 10-29 move to forge as a standalone venture reverses that without a decision file. If Keel grows past a test, that reversal belongs in `/board`.
- **Both north stars read zero in the week of the pitch** (chairman 10-27, FACTS §5): Auctus at 0 qualified calls/wk against 15, and Alt. Ego halted with 0 posts during its application windows (speedrun 10-30, YC 10-31, raise 11-01, ERA 11-02, per FACTS §5; not re-checked here).
- **What has already been spent, and what hasn't.** After the pitch, Kenneth ordered a v1 (installable PWA, works while he's away, Approve = really send behind a flag). Phases 1-2 are done: built, tested (109/109, 41/41 mutations), and ultron SHIP at f6bb24ed (fake executor only). That is sunk. What is not yet spent: the Google OAuth client, the real Gmail/Calendar executor and its gate (G1-G15), vision's compliance pass, and Kenneth's 7-day self-test.
- **What the self-test can and cannot prove.** Kenneth on his own account proves the plumbing and his own pull. It is not the projects/keel.md Phase 1 gate ("ONE operator who is not Kenneth… 5 of 7 mornings unprompted for 4 straight weeks"), and graham reads his record of uncleared JARVIS queues against it. v1/BRIEF.md has been corrected (2026-11-01) so it no longer calls the self-test the Phase 1 gate.
- **Chair's read:** the cheapest disconfirming evidence is the §1 item 1 walkthrough with 10 named founders, using the static prototype that already exists. It costs about 2.5 hours of Kenneth's calls and $0, against every remaining v1 phase. Building further before one non-Kenneth founder has asked for it is the order the council voted against.

## 7. Kill condition / kill check

**Kill condition:** fewer than 3 of 10 named founders or solo execs with no human EA (not friends of the project), each shown the prototype, ask to keep using it, ask to run it on their own inbox, or offer to pay $20+/mo.
**Kill check:** 2026-11-28

(This lines up with the existing registry kill check of 2026-11-28 in projects/keel.md. Registry stage: `research`. `tally.py --apply` would move it to `parked`; the chair did NOT run it, because it collides with Kenneth's 10-29 v1 order.)

**Kenneth's call, 2026-11-01 (AskUserQuestion): HOLD, run the founder test.** Don't park. v1 is frozen after phase 2: no Google client, no real executor. The verdict is recorded in the registry with `applied: false`, stage stays `research`, and the kill check above replaces the old one. Kit and log: `os/forge/ventures/keel/founder-test/TEST.md`. 3 or more of 10 reopens the build; fewer than 3 by 2026-11-28 means `tally.py --apply` (parked).

**Kenneth, later the same session (2026-11-01):** unfroze v1 for a drafts-only personalized build: founders connect their own Gmail + Calendar, and nothing sends. It runs alongside the calls, which start now on the static link. The kill check is unchanged. The chair recorded the council's cheapest-test advice before the change, and Kenneth chose to run both. jobs's and musk's falsifiers both ask for exactly this evidence (a real inbox), so if founders use it, the build answers part of what the council left open.
