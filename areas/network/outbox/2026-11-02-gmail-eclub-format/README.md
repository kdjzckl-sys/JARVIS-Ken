# Mon 11-02: 9 S&T first touches, v2 format (built 2026-10-27, OUTCRY)

> **OWNER: SHU Outlook Drafts (kenneth.lionel@student.shu.edu).** All 9 are there now, signed "Best, / Kenneth Lionel".
> 7 were created; 2 older 10-15 drafts (Pell "Maths degree to chief risk officer", Freeman "The philosophy minor under the
> 4.0", which carried an unconfirmed claim) were overwritten in place. There's no Gmail send page. After sending:
> `py -3 bin/network/mark_sent.py <ids> --mailbox shu`. **Nothing sends.**

The last non-MD contacts in `send-day/rewrite-queue.json`, rebuilt under the v2 rules (SAFE intro, a verbatim fact run,
a different ask and closer per email, the firm named): 2 analysts (Makino/Gabelli, Kerr/Zacks), 3 faculty (Pell/Baruch,
Freeman/Rutgers, Kolm/Miami), 1 economist (Shulyatyeva/Conference Board), 3 recruiting inboxes (Loop, Siebert Williams
Shank, Stifel).

| Check | Result |
|---|---|
| `gate.py`, as one batch | SEND 9/9, shared text 9.2-15.8% |
| `send_day` lint + claim detector, `/slop` | clean, 0.0 |
| `run.py check` | 6/9 eligible; the 3 recruiting inboxes are manual (generic inbox, not a verified personal address) |
| `send_day.py --gate` after this pack | 39 ready vs floor 40 |

Freeman's draft says plainly that Road to Wall Street "is built for Rutgers students", so it doesn't ask to join.
Kerr's file has a soft title (Zacks prints none), so the draft names no title.
