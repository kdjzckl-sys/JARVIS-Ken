# Fri 10-30: 18 S&T first touches, E-Club format v2 (built 2026-10-27, OUTCRY)

> **OWNER CHANGED 2026-10-27, on Kenneth's ask: these 18 are now drafts in SHU Outlook (kenneth.lionel@student.shu.edu
> Drafts), not Gmail. Send them from Outlook only and do NOT use SEND-GMAIL.html, or people get two emails.** Placed through
> desktop Outlook COM (save only, never send): 12 created, and 6 older 10-15 drafts to the same people (Gerne, Santangelo,
> Mittal, Rabe, Gunzberg, Saluzzi) overwritten in place, so there's one draft per person. Each one ends "Best, / Kenneth Lionel"
> (Outlook adds no signature to these). After sending: `py -3 bin/network/mark_sent.py <ids> --mailbox outlook`.

Rebuilt from `send-day/rewrite-queue.json` (35 drafts the batch gate had sent back) under the v2 rules in
`../2026-10-28-gmail-eclub-format/README.md`: the SAFE intro, a verbatim 5-word fact run from the contact file, a
different ask and closer per email, and no claims about you beyond school, year and major. **Nothing sends.** Open
`SEND-GMAIL.html` on Friday and press Send on each one yourself.

## Checks (2026-10-27)

| Check | Result |
|---|---|
| `os/career/outreach/gate.py`, this pack as one batch (one send day) | SEND 18/18; shared text 8.6-21.2% (cap 25) |
| `send_day.lint` + claim detector | clean 18/18 |
| `/slop` | 0.0 on all 18 |
| `os/forge/st-autosend/run.py check` | 10/18 eligible; 8 held on the MD rule (below). Auto-send still off: no ANVIL re-pin. |
| Words / subject | 63-84 words; subjects 3-7 words |

**Batch-size caveat.** The gate's shared-text share depends on batch size. Mon 11 and Wed 12 pass alone (max 18.7% and 24.0%)
but only 14/23 together (max 34.7%). Every pack is gated as its own send day, which matches what `send_day` gates.
Scored with Mon + Wed + Fri as one batch of 41, 14 of the live 23 flip. Keep packs per send day.

## Your call: 11 MDs (10 marked `send_day` "MD GATE - your call", plus Buddy Harding)

They're drafted and clean, but each one asks an MD for a call, and these firms aren't in the ratified small-firm-2027
universe (levels.json `md_small_firm`, 10-15). They don't count toward the floor until you clear them:
buddy-harding (Carty), hitesh-mittal (BestEx), jessica-rabe (DataTrek), jodie-gunzberg (InFi), joseph-saluzzi (Themis),
phillip-price (SAMCO), keener-billups (Wiley Bros.), kory-kirshenbaum (Mesirow), matthew-casamassima (Roth),
kevin-mclaverty (Penserra), bill-mingione (Bancroft). Most of these shops are well under 500 people, but nobody has checked
headcount, so OUTCRY did not add them to `firms-ranked.json`. Send them by hand if you're fine with an MD call ask.
`run.py` and `send_day` also disagree on three (Casamassima, McLaverty, Mingione): eligible on one, MD-gated on the other.

## Supply after this pack

`send_day.py --gate`: **30 ready vs floor 40 (SHORT 10)**. Clearing the MD gate on the pack's MDs takes it to ~40.
Buddy Harding's source draft (not this copy) still fails `send_day`'s lint, so he isn't counted even then.

## One owner

These ids are now in a `*-gmail-eclub-format` pack, so `send_day` leaves them off SEND.html. Only one BBVA door is used
(Fernando Paez Gonzalez); Onisiforou and Rama Curiel stay in the rewrite queue.

## After sending

`py -3 bin/network/mark_sent.py <ids> --mailbox gmail`
