# Decision: site subscribers get The Bottleneck by email, sent automatically

Date: 2026-11-22
Status: active (the code is built and switched off until the setup steps pass)
Decided by: Kenneth, in the TORQUE seat on 2026-11-22: subscribers "should get an email notification about the signup and the newsletters when they publish". That quote comes from TORQUE's asks file (`os/auctus/2026-11-21-asks-for-jarvis.md`, item 4), which Kenneth handed to JARVIS directly on 2026-11-22. Not convened at `/board`. It is his call, and this file records it.
Supersedes, **for people who subscribed on the site only**:
- "Nothing auto-sends. Every channel agent drafts; the send verb is Kenneth's." (`os/auctus/os.json`, hard_rules);
- "The email send to the 176 stays manual, forever. Nothing in `bin/newsletter/` touches a mailbox. Do not add that." (`areas/auctus/newsletter/README.md`).

## What could not be resolved

**Ultron hasn't passed it.** `/api/subscribe` is a public endpoint holding a mail key, so CLAUDE.md section 6 applies. The brief is `os/auctus/routed/2026-11-22-ultron-resend-forms.md`. Steps 3-6 of the setup wait for its PASS.

**The kill thresholds are noisy at a small list.** At 0.3%, one spam complaint trips the kill until there have been about 334 sends. Count it across all sends to the check date, not per issue, or one complaint on an early issue ends the lane.

**The postal address is residential.** Every issue email carries the address in `bin/outbound/gate.config.json`, which is Kenneth's home address by his choice on 2026-10-19. Subscribers are the public, so a PO box or virtual mailbox would stop publishing it. This doesn't block the decision.

## The call

Two sends go out without per-message approval:

1. **Signup confirmation.** `/api/subscribe` adds the person to the Resend segment "The Bottleneck" and confirms to them once the domain is verified (`CONFIRM_SUBSCRIBERS=1`).
2. **Each new issue.** `bin/newsletter/send_issue.py`, called by `ship-tuesday.ps1` after each publish, emails the issue to the segment. It sends only an issue dated in the last 3 days, and each issue only once.

## What still binds

- **Subscribers only.** The segment holds only people who subscribed on the site. The 176-address prospect list (`send-list-2026-08-26.csv`) is not a subscriber list. It is never imported, and its send stays manual.
- **CAN-SPAM.** Every email carries an unsubscribe link and the postal address.
- **Nothing else changes.** Cold outbound stays on its own gate (`decisions/2026-09-28-auctus-email-auto-send.md`). Every other channel still drafts only.
- **Setup:** `os/auctus/site/2026-11-22-resend-setup.md`. The forms answer "not switched on yet" until it is done.

**Kill condition:** the spam-complaint rate goes over 0.3%, or the bounce rate goes over 2%, measured across all subscriber sends.
**Kill check:** 2027-02-28
