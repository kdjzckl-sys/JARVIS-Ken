# 2026-10-15: Auctus cold email sends from kenneth@auctussystemsops.com, warming up at 5–10/day

**Decided by:** Kenneth, directly, in session on 2026-10-15. It was not convened at `/board`. The call is reversible within a day (flip `sender_identity` back), so it is below the board's jurisdiction floor.
**Supersedes:** the sending mailbox and the daily cap in `2026-09-28-auctus-email-auto-send.md`. Everything else in that decision still binds: auto-send is allowed, the human-voice rule applies, and so do CAN-SPAM, provenance, suppression and pacing.

## The call

Auctus cold email moves from `kenneth.lionel73@gmail.com` to the Google Workspace mailbox **kenneth@auctussystemsops.com**. Kenneth's words: *"setup the mailbox … first warm up the email today and send out 5-10 emails a day then we can work on volume."*

- `bin/outbound/gate.config.json`: `sender_identity` is `kenneth@auctussystemsops.com`, `sender_profile` is `kenneth-auctus` and `daily_cap` is `10`.
- `send_cdp.py` now reads its Chrome profile from `sender_profile` and no longer uses a hardcoded path. The profile must be a bare slug; anything else is refused.
- The `kenneth-auctus` browser-use profile is registered in `browser-use-agent/profiles.json` with **no access group**. `run.py --as <agent>` therefore cannot hand it to any fleet agent. Only `send_cdp` launches it. This partly closes Ultron R-1 (2026-09-28) for the new mailbox.

## Domain state on 2026-10-15 (checked by DNS)

- MX goes to `smtp.google.com`.
- SPF is `v=spf1 include:_spf.google.com ~all`.
- The Google DKIM record (`google._domainkey`) is live.
- **DMARC is missing.** It must be added before the first send. Add it in Cloudflare as `_dmarc` TXT `v=DMARC1; p=none; rua=mailto:kenneth@auctussystemsops.com`.
- Resend DKIM and the `send.` subdomain belong to the client portal's transactional mail. They are separate from this lane and must stay that way.

## Risk accepted

This is the company's **primary** domain, with no warmed history. A spam-complaint spike would hurt the portal and client mail on the same domain. The usual practice is a secondary sending domain. Kenneth chose the primary domain at low volume. The cap is the mitigation, so raise it only through the review below.

## Still blocking the first send

1. **`physical_address` is still null.** CAN-SPAM requires it, and the gate denies everything until it is set. A PO box or registered-agent address is fine.
2. **The `kenneth-auctus` profile is not yet signed in.** Kenneth signs it in himself (`python run.py --login kenneth-auctus`). `send_cdp` refuses any batch where Gmail is signed in as a different address.
3. **DMARC record** (above).

## Ramp

Send 5–10 a day for weeks 1–2, on weekdays only. Raise to 20 a day at the review if it passes, then to 30–40.

**Kill condition:** pause the lane and hold the cap if any of these happen: bounce rate above 3%, any spam complaint, a Google Postmaster or DMARC report showing spam-rate failures, or 0 replies after 60 sends.
**Kill check:** 2026-10-29
