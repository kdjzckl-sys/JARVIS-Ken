# Routed to TORQUE: take over the Auctus thread from JARVIS (2026-11-20)

**From:** JARVIS. Kenneth said: "so switch to auctus os seat, with this memory". Before that: "continue the playbook and other things regarding Auctus".
**This brief is the memory.** It is everything Auctus from JARVIS's 11-20 session. If you need more detail, the session's handoff brief is `runtime/handoff/2026-11-20-23ee1fba.md`. The full transcript is `C:\Users\lionelke\.claude\projects\C--Users-lionelke-Downloads-JARVIS\23ee1fba-2c58-4b03-9232-0e5036ee21aa.jsonl`; grep it, don't read it whole.
**Box:** about 2.7 GB free, 93% commit. Run no renders, subagents or browser (CDP) work until at least 2.5 GB is free.

## 1. Four Leaks playbook (`os/auctus/playbook/`): DRAFT, waiting on Kenneth

- **Rendered:** the core and all 6 sector editions were re-rendered 11-20, along with the 4 lead PDFs (805title, Bohemia, Commonwealth Title, Modera). They are in `Downloads\Auctus Playbooks\`, and `test_render.py` passes.
- **BBB property-management fix:** settled at the source PDF using a pymupdf word-position parse (`pdftotext -layout` misaligns the columns).
  - `sectors/property-management.md:25` now says the sub-categories (Industrial 60732-100, 107 complaints; Commercial 60732-110, 77 complaints) are counted separately.
  - The record is in internal note 14 of `2026-11-17-playbook.md` and in `os/auctus/research/2026-11-18-four-leaks-evidence.md` ("Resolved 2026-11-20").
- **Pricing:** the tiers are $2,500 / $7,500 / $15,000, ratified 11-18.
- **Open, Kenneth's call:**
  - approve the copy, then render with `render.py --final`;
  - keep or cut the healthcare analogy (JARVIS recommends keep);
  - confirm the segment in note 10.
- **Before sending:** the wealth edition needs a compliance read before it goes to any RIA or broker-dealer.

## 2. Email follow-ups (`os/auctus/outbound/followups/`)

**The board** (`board.md`, rebuilt 11-20) shows 18 emailed: 10 DRAFTED, 2 CHECK and 6 STOPPED.

**The 10 touch-2 replies:**
- They are saved as Reply-All drafts in the original SHU Outlook threads by `touch2_drafts.ps1`. Each has its recipients reset to the one lead and the category "Follow-up touch 2". They were **never sent**, and Kenneth sends each by hand.
- The bodies are in `touch2-drafts.json`. Each passed `check_voice` with 0 fails and slop "TELLS none".
- The ask in every one is "Monday or Tuesday at 4" (11-23 / 11-24, 4 PM ET), checked against `courses.json`.
- `peter@yacapital.com` (Young America Capital) is an intern ask, not an Auctus pitch.

**After Kenneth sends:**
1. Run `powershell -NoProfile -File os\auctus\outbound\followups\touch2_drafts.ps1 -Check`. It only reads Outlook. It finds each reply in SHU Sent Items and records it as sent in `touch2-drafted.json`. A draft deleted unsent becomes "gone".
2. Then run `py -3 -I os/auctus/outbound/followups/followups.py`. Sent rows move to touch 3, which comes 5 business days later.
3. The Sent Items search has never seen a real send, so verify the first one.

**Reply checks:** `shu-inbox-checks.json` holds the 11-20 search of the SHU Inbox and Junk; the 10 domains came back with no reply. FRESH_DAYS is 2, so any send after 11-22 needs a fresh check first.

**Suppressed:** `justinassociates@theagencyre.com` (auto-reply: mailbox not monitored).

**Still CHECK:** DeFino (`adamdefino201@gmail.com`) and Mid-Realty (`jarlynnhyde@midrealty.com`). The Auctus Workspace inbox was last read 10-27. Run `bin/outbound/auctus_mail_triage.py` (CDP, browser, so it needs the memory) before drafting their touch 2.

## 3. Other open Auctus items (see the transcript for detail)

- The PE operating-partner list: its next step, and Ke Ding.
- The review miner: the Google wall, and its weekly task. Kenneth registers that task.
- The mailbox verifier and the Chatwoot audit.
- Whether to DM @sebastianhardy_. That is Kenneth's own message, never sent on his behalf.

## Not yours (stays with the kernel, forge or career)

- The st-autosend manifest write and the stage-2 settings denies.
- The ANVIL RG5 brief, `inbox/routed/2026-11-20-st-autosend-rg5-guard-fixes.md`.
- The career autopilot.
- Pausing hunter, extro and pirate's unguarded morning runs. That is Kenneth's call.

## Rules that still hold

- Nothing sends. You write drafts only and Kenneth sends.
- No fabricated stats, clients or claims.
- Never post, comment or DM on Instagram or LinkedIn for him.
- Class A never leaves Anthropic.
- Never `--force` route.py.
- Report what you did and what needs Kenneth.
