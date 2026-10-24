# TORQUE status + follow-ups, Fri 2026-10-23

Measured this session. Nothing was sent, posted, or changed outside os/auctus and areas/auctus.

## P0: every booking link is dead
- `calendly.com/kenneth-lionel73/strategy-call` returns `event_type_deleted` from Calendly's public booking API. The only live event is **"Free 20-minute call"**: `calendly.com/kenneth-lionel73/free-20-minute-call`.
- The dead link is still in: the live site (3 links on `/`), the Linktree, `bin/auctus/booking.py` BOOK_BASE (which the newsletter, site patch and leak calculator all read), the 7 emails sent 10-20, and 162 drafts/files in os/auctus, areas/auctus, bin/auctus and bin/newsletter.
- 10-23 UPDATE: BOOK_BASE fixed + 146 unsent files relinked by TORQUE; site routed to ANVIL. Original fix order: (1) BOOK_BASE + rebuild [DONE]; (2) the site ships through ANVIL's runbook; (3) Kenneth fixes the Linktree by hand; (4) re-render the unsent outboxes.

## Calendly
- MCP token: still **401 invalid**. The token fix did not go through.
- Free-call slots via the public API: Sat 10-24 all 13 open, Fri 10-30 10 open, Sat 10-31 all 13 open. That means **0 bookings** on the free-call event for those days. Same-day Friday slots are hidden by the minimum-notice setting, so today can't be read.
- Google Calendar (kdjzck.l@): classes only, no Auctus calls through 11-06.

## Instagram
- Bio link = `linktr.ee/AuctusSystemsandOps`, **not** the site. The Linktree "Website" tile goes to `grow-smarter-3.emergent.host` (the OLD site), and its Calendly tile is the deleted event. The page data also contains affiliate/shop tiles (ARMRA, CLEARSTEM, JLab and others).
- Fix: set the bio to `https://auctussystemsops.com/?utm_source=instagram&utm_medium=bio&utm_campaign=ig-bio-free-call-w43` (10-18 decision), or repoint the Linktree tiles. After that, run `inbound.py posted ig-bio-free-call-w43`.
- 29 posts, 25 followers. The newest post is from April. **0 of the 13 reels are posted.**

## Issue 08 ("the 12 percent")
- Site page: **LIVE** (`/newsletter/the-12-percent`, 200).
- Email to the list: **not sent.** The queue row `nl-08-the-12-percent-email` is still `queued` and the list has never been emailed. The send sheet is at `os/auctus/inbound/posts/2026-10-22-nl-08-send-sheet.md`, and its booking link must be fixed first (P0).
- LinkedIn post `li-bottleneck-08`: **not posted** (queued). It still carries the stale July numbers.

## Outbound results
- Email: 7 SENT 10-20 (w43-followup batch). 3 FAILED and were never delivered (Lette, Del Forno, MIG; "body did not land in the editor"). **0 sends since 10-20.** About 108 send-ready drafts are still waiting.
- Replies: unknown. The sender mailbox kenneth@auctussystemsops.com lives in the walled `kenneth-auctus` profile, which TORQUE can't read by design. Kenneth checks it.
- LinkedIn: the 24 Mon-batch invites were hand-sent 10-20. Acceptances are unknown (only the app shows them). The Tue/Wed/Thu batches have no record of being sent.

## Follow-ups (Kenneth's verbs)
1. **Today:** check the auctus inbox for replies from the 7: E&V Hoboken/JC (lisa.troyano@), Hauss & Dwell, DeFino, Hudson Digs, EXIT Urban Living, Costanza, Mid-Realty. Any reply goes to lambo.
2. **Today:** check LinkedIn for accepts among the 24 (list in `areas/auctus/apex/2026-10-19-send-order.md`, Mon table). Each accept gets its `drafts/` first-touch DM, sent by hand.
3. **Once the link is fixed:** re-send the 3 failed emails.
4. **Tell TORQUE** which of the Tue/Wed/Thu LinkedIn batches went out, so they get logged.
5. **Tue 10-27** (5 business days, no reply): the next touch on the 7. Per the no-context-free rule, it has to reference the 10-20 email's specific angle (templates B-second-office / C-pulse / B-crm-double-entry / B-lease-up / A-nar-46).

## CRM updated (areas/auctus/lambo/log.csv)
- +24 `linkedin-invite-sent` rows (2026-10-20, apex:manual).
- +3 `email-send-failed` rows (2026-10-20, cruise:autosend).
