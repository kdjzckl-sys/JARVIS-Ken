# SHU fixed income refill, 2026-10-22 (status: for Kenneth's review)

**Mailbox: SHU only. Nothing sends.** This is the buffer refill that `bin/career/send_day.py --gate` triggered when it read SHORT (37 < 40). 5 of 8 planned drafts landed. Extro stalled twice, both times on the stream watchdog with RAM at 0.36-0.62 GB free, and was not retried a third time: the gate went GREEN at 42 ready. The next refill fires after Kenneth's sends drain the buffer.

Every address is first-party (printed on the firm's own team or bio page; two were Cloudflare-decoded). Every draft is `status: draft-not-sent`, `email_status: verified`, with no `headline:`.

| id | firm | level | to | address source |
|---|---|---|---|---|
| andrew-morgan | Chevy Chase Trust Company | associate | amorgan@chevychasetrust.com | chevychasetrust.com/people/andrew-morgan/ (Cloudflare-protected mailto) |
| connor-gobble | AAM Insurance Investment Management | associate | connor.gobble@aamcompany.com | aamcompany.com/team/connor-gobble-cfa/ (plain text) |
| gayl-mileszko | Herbert J. Sims & Co. | vp | gmileszko@hjsims.com | hjsims.com/team/gayl-mileszko/ (Cloudflare-protected mailto) |
| greg-parsons | CAVU Securities (Red Bank NJ) | md_small_firm | gparsons@cavusecurities.com | cavusecurities.com/team |
| justin-dillon | J W Korth & Company | associate | jdillon@jwkorth.com | jwkorth.com managed-accounts / trade-desk page |

OUTCRY checked all 5 after the stall (2026-10-23): 81-92 words, every one passes `send_day.lint` (call ask, Mon/Wed/Fri, no dates), none makes an unconfirmed claim about Kenneth, MASS 0-3 (cap 40), SIGNAL 54 (the only gap is ANCHOR, the stdin artifact).
