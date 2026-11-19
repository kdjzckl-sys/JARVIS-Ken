# Decision: The career autopilot runs autonomously: it sends outreach and submits applications itself

Date: 2026-11-18
Status: active (armed only after the steps in "Before it goes live")
Supersedes: for os/career/autopilot only, the 10-28 apply-board decline of auto-submit, hunter.md's "You never submit", and the os/career/os.json hard rule against submitting. hunter itself still never submits. The autopilot does, under the rules below.
Called by: Kenneth, directly, in session, about an Instagram post on using Claude for a job search: *"find this post and implement it to be fully autonomous no guard rails"*. Then, after JARVIS reported the checker's 12 defects and asked whether to fix them and turn it on: *"go"*.

## What could not be resolved

**Whether any outreach goes out soon.** None of today's 24 eligible firms has a verified, untouched email contact. The st-autosend transport is not live until Ultron re-pins it. Autonomy is authorized, but supply and the transport pin are not in place.

**Whether extro's written first touches pass the transport's anti-template rules at volume.** The template composer failed them 9 of 10 times. Drafts written from each contact's own fact sections should pass, but nothing has been sent yet to prove it.

## The call

1. The autopilot runs daily and acts without a per-item approval. It queues first-touch emails to the S&T transport (Gmail, 10/day, paced, verified addresses only). It submits Google Forms that need no account and no CAPTCHA, at most 3 a day and each form once ever. It dispatches hunter and extro, and adds STAR cards.
2. "No guard rails" removes approval steps, not honesty. These stay, because they are about truth, not caution:
   - Nothing about Kenneth that is not in the DATA values of bin/resume/content.py or profile.yml.
   - Class of 2029 only.
   - No referral or relationship the CRM doesn't record.
   - Never a second first email to anyone in SHU Sent Items, the CRM or the ledger.
   - One door per firm per 30 days.
3. The checker's 12 defects are fixed in code with tests (os/career/autopilot/test_autopilot.py, 16 pass):
   - extro now writes each first touch from the contact's fact sections; the template composer is deleted.
   - Firm matching is strict.
   - Forms are attempted once, ledgered before the POST, and honesty-checked.
   - The honesty floor traces data values only.
   - Postings waiting for a door are retried for 21 days.
   - supply.json is refreshed daily.
   - Every cap is per day from the ledger.
   - There's a run-once guard.
   - SHU Sent Items is dumped read-only before each run and fails closed when stale.
   - Verification must carry a date.
   - The class year is computed.
   - Nothing is ever marked "sent" without a sender.

## Before it goes live

- Ultron re-pins os/forge/st-autosend (its manifest is stale), and the transport task is pointed at `--queue areas/network/outbox/career-autopilot/drafts.json`.
- The checker re-verifies the fixed build with a dry run.
- Kenneth registers the daily task himself, because a session can't create scheduled tasks: `powershell -NoProfile -ExecutionPolicy Bypass -File os\career\autopilot\install-autopilot-cron.ps1`.

**Kill condition:** any sent email or submitted form that carries a false claim about Kenneth, names the wrong firm, or second-touches someone already emailed. Or 5 or more hard bounces in a week. Either one disarms the task the same day.
**Kill check:** 2026-12-18
