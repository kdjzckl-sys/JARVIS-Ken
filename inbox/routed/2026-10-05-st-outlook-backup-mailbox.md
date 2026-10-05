# Routed brief: SHU Outlook as the backup S&T mailbox

**Routed:** 2026-10-05, JARVIS → OUTCRY
**Kenneth's words:** "let gpt handle emails, it should be able to route emails to my outlook account and send them if a limit has been hit on my account" → scoped down to: "I want the outlook back up for S&T outreach only"

## What the seat should do

Add the SHU Outlook mailbox (`kenneth.lionel@student.shu.edu`, UPN `lionelke@shu.edu`) to the S&T line as a second drafting target. Today `bin/network/st_line.py` puts drafts only in kenneth.lionel73@gmail.com.

1. **`st_line.py outlook`**, a sibling of the `gmail` stage, going through the **same gate** (`os/career/outreach/gate.py`). A message that doesn't clear the gate doesn't reach either mailbox. The CDP drafter writes into Outlook web (outlook.office.com) Drafts and stops there.
2. **Failover:** `gmail` falls over to `outlook` when the Gmail drafter fails (account check fails, sending-limit banner, CDP error), or when Kenneth passes `--mailbox outlook`. The failover reason is logged per message.
3. **One send ledger across both mailboxes.** `sync` reads Sent from **both** mailboxes so `mark_sent.py` records the send no matter which one it went out of. Dedupe on the contact slug, so the same banker never gets two first touches from two addresses. Every row records the `mailbox`, which gives learn.py a mailbox feature.
4. **Tests** in `os/career/outreach/test_outreach.py`: gate parity between the two stages, cross-mailbox dedupe, and failover on a simulated Gmail failure.

## UPDATE 2026-10-05: the limit Kenneth actually hit (read this first)

Kenneth scheduled about 60 S&T emails for today in kenneth.lionel73@gmail.com, and most now say a limit has been hit. That isn't Gmail's ~500/day quota. It's Google's abuse throttle. At the time of writing, `st_line status` shows 83 in-gmail drafts, while the whole CRM has only 42 **verified** addresses (127 are pattern, 41 have none). So a large share of today's batch went to guessed addresses. The 09-30 sent-history showed a 20% bounce rate. Bounces plus near-identical bulk mail is the usual trigger.

This changes the build:
- **Never fail over on a Gmail sending-limit or abuse error.** That error means the *content or addresses* got flagged. Moving the same batch to SHU Outlook moves the flag onto the university account. Exchange Online restricts outbound-spam senders, and then Kenneth's school mailbox, which recruiters and career services use, can't send. Fail over only on transport faults (CDP, login, the drafter itself).
- **No pattern-tier address may reach the Outlook lane.** Verified only.
- **Add a per-mailbox daily cap**, about 20 a day each, and spread them out, so a 60-message day can't happen again.

## Hard constraints (unchanged)

- **Drafts only. Kenneth sends by hand.** Kenneth's original ask said "send them". S&T auto-send is not ratified: the 2026-09-28 autosend decision covers cruise/Auctus only. If he wants it, it goes to `/decide` first and the seat doesn't build it.
- **No GPT or any third-party model drafting.** Contact data is Class A (§8). Drafting stays where it is.
- **Auctus never uses this mailbox.** It's a university account. Fail closed if the lane isn't S&T.

## Known / unknown

- The M365 connector is signed in as this account but is **read-only** (Mail.Read, no Mail.ReadWrite or Send). It can't create drafts, so the path is CDP on a logged-in browser profile, the same way Gmail drafts are made today.
- **Unknown:** whether any browser-use profile is logged into SHU Outlook. Probably not: `profiles.json` lists kenneth-lionel73 and kdjzck-l. It likely needs a new `shu` profile and a one-time `run.py --login shu` by Kenneth (SHU SSO + MFA). Don't try to automate the MFA step.
- **Unknown:** whether SHU's tenant enforces a per-day send cap below Gmail's. At this lane's volume (170 contacts total) neither cap binds. The real "limit" Kenneth is hitting may be something else, so ask him what he saw before engineering around a cap.
- Sent-history 2026-09-30: SHU Outlook Sent (286 items) holds no banker outreach yet, so there's no prior SHU-sent cohort to dedupe against.
- This is worth more than a backup: the school is the channel in this lane (project_st_recruiting_lane), and a .edu sender is the clearest student signal there is. Surface whether the SHU account should be the **primary** sender, but let Kenneth make that call.

## UPDATE 2 (2026-10-05): the hold leaked

A local read of the mailbox found that 23 of today's S&T sends came from `st-emails.held.json`, the drafts held on 2026-09-30 because their addresses are guessed. The hold was only a file. The Gmail drafts it was meant to stop were already in the mailbox, so they got scheduled and went out. All 9 "message blocked" bounces (JPM, Citi, Lazard, PGIM, Nuveen, Nasdaq, Santander, LongTail, Provable) are pattern addresses. **A hold has to reach the mailbox:** delete the draft, or label it HELD, when a contact is held. The Outlook lane must not repeat this. Resend plan: `areas/network/outbox/2026-10-05-resend-plan.md`.

## UPDATE 3 (2026-10-05): Kenneth changed the rule, and this supersedes "drafts only" and "never fail over on a limit"

`decisions/2026-10-05-st-outlook-backup-auto-send.md`: the SHU Outlook backup now **sends** S&T email automatically when Gmail can't, and that includes a Gmail sending-limit error. Build the send step into `mailbox_cdp.py` / `mailroute.py` under that decision's guardrails:
- S&T lane only, and verified addresses only;
- 15 a day on SHU, weekdays 09:00–16:00 ET, at least 20 minutes apart;
- a receipt written before each click, then a reconcile against Sent;
- KILLSWITCH on any NDR or any Microsoft restriction notice;
- one ledger across both mailboxes.

Gmail stays draft-only. **Before the first live send:** hand the send path to Ultron for an audit. Then Kenneth adds a single permission allow rule naming the one script. Don't edit `.claude/settings.json` yourself.
