# Routed brief: build the S&T Outlook backup SEND step (the rule changed)

**Routed:** 2026-10-05, JARVIS → OUTCRY
**Kenneth's words:** "lets change the rule where we can automate it, no this is only for the S&T back up". Given three options, he picked **"Outlook backup auto-sends"**, then said "continue the work on this."
**Authority:** `decisions/2026-10-05-st-outlook-backup-auto-send.md`. Read it first. It supersedes the drafts-only rule for the SHU backup only.

## What changes in what you built at 12:01

Your `os/career/MEMORY.md` 10-05 line and `mailroute.py` say that a Gmail limit/abuse error **halts both mailboxes and never fails over**. **That no longer holds.** On a Gmail limit or transport fault, verified S&T items now fail over to SHU and **send**.

## Build

1. **`mailroute.py`:**
   - a Gmail limit or transport fault leads to failover;
   - `DAILY_CAP` for SHU sends is **15** (Gmail drafting can keep 20);
   - add a pacing rule: weekdays 09:00–16:00 ET, at least 20 minutes between sends, irregular minutes;
   - the verified-only and S&T-lane checks stay fail-closed;
   - add a KILLSWITCH file check, plus `trip()` on any NDR or any Microsoft "restricted/blocked sender" text.
2. **`mailbox_cdp.py`:** a `send-outlook` command. The current `_assert_no_send()` should cover only the draft path, so split the send step into its own small module (for example `bin/network/outlook_send.py`). That way the single permission rule can name one script.
   - Per message: re-run the gate and the verified check, then check the account (SHU signed in), that there is exactly one To chip matching the address, and the subject.
   - Write the CLICKING receipt **before** the click; it counts as sent forever (the 09-28 send_cdp P1-1 pattern).
   - Click Send, then reconcile against Sent. If it can't be confirmed, mark it UNCONFIRMED and never auto-retry.
   - Pass `--live` explicitly; the default is a dry run.
3. **Ledger:** `mark_sent.py` records SHU sends with `mailbox: outlook`. There must never be a double first touch across the two mailboxes.
4. **Tests:** failover on a limit error, the cap, the window, verified-only, the lane, and receipt-before-click. Extend your existing suite.
5. **Update your MEMORY.md line** so it reflects the new rule. Don't edit the decision file.

## Then

- **Hand off for audit:** route the send path to **Ultron** with `--from OUTCRY` before any live send. This is required (§6).
- **Report to Kenneth what needs him:**
  - (a) a one-time `login-outlook` on the `shu` profile (SSO and MFA, which he does by hand);
  - (b) a single allow rule in `.claude/settings.json` naming only the send script, which he adds after Ultron passes it. Don't edit settings.json yourself.
- **First live run:** one message to an address Kenneth names, supervised.

## Known

- The Rizzo and Willer bounces read "Message rejected" with support.google.com/mail/answer/69585, so Google refused them before they left and the banks never saw them.
- Of the 41 failures on 10-05, 31 were limit errors, 9 were Google rejections, and 1 was not-found. Details: `areas/network/outbox/2026-10-05-resend-plan.md`.
- Verified S&T emails waiting on this lane: toby.shea@moodys.com, ty@healthymarkets.org, rbacon@castleoaklp.com. Their bodies were extracted to the JARVIS session scratchpad. Re-extract from Sent; don't depend on the scratchpad.
