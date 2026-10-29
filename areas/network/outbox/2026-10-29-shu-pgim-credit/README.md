# PGIM credit: 5 emails + 5 LinkedIn notes (built 2026-10-29, extro + OUTCRY)

Kenneth (10-29): "send connections to 5 people that work in that space at pgim and email 5 people". "That space" is
PGIM Public & Private Credit, the program behind the closed sophomore externship. No draft mentions the externship
or the HireVue.

> **OWNER: SHU Outlook Drafts (kenneth.lionel@student.shu.edu).** The 4 verified emails were saved there 10-29 ~16:10
> via Outlook COM, signed "Best, / Kenneth Lionel" (recipients and bodies checked on the server copy). The interim OWA
> page is retired (`SEND.RETIRED-2026-10-29.html`), so don't use it: one owner per person. Hausle is NOT in Drafts.
> **Nothing sends.** After sending: `py -3 bin/network/mark_sent.py <ids> --mailbox outlook`.

## Emails (`drafts.json`)

| Person | Seat (pgim.com bio) | Address | Status |
|---|---|---|---|
| Florence Chan | ED, Securitized Products research (non-U.S. securitized credit) | florence.s.chan@pgim.com | verified (bio mailto), IN SHU DRAFTS |
| Brent Huggins | Senior Director, Direct Lending (Windhill CLO, private credit BDC) | brent.huggins@pgim.com | verified (bio mailto), IN SHU DRAFTS |
| Ty Bowman | ED, Power group (Private Capital, Dallas) | ty.bowman@pgim.com | verified (bio mailto), IN SHU DRAFTS |
| Elise Moulinier | ED, Direct Lending (Continental Europe sponsor coverage, Paris) | elise.moulinier@pgim.com | verified (bio mailto), IN SHU DRAFTS |
| Maxwell Hausle | Credit analyst, U.S. IG Credit Research (utilities) | maxwell.hausle@pgim.com is a GUESS | **HELD**: pattern only, verified-only rule |

| Check | Result |
|---|---|
| `gate.py`, all 5 as one batch | SEND 5/5 |
| `/slop` | 0.0 on all 5 |
| `run.py check` | 4/5 eligible (Hausle: pattern-held address) |
| MD gate | none held: every ED and Senior Director maps to `vp` in levels.json aliases |
| `send_day` supply | this pack is NOT counted (send_day counts first touches from `*-gmail-eclub-format` packs only). 10-29 read: 33 ready vs floor 40 |

**No verified 5th email exists on pgim.com (extro, 10-29 ~16:30).** extro swept 345 bio pages across every pgim.com
sitemap. Only 34 bios print an address, and the only non-MD credit people among them are the four above. Everyone
else who prints one is an MD/Head/Partner or on the sales side. Non-MD credit staff with good seats but no printed
address: Omari Douglas-Hall (Principal), Darren Ku (VP, EM corporates, Singapore), Gianluca Consoli (VP, European
LevFin, London), Richard Kus (Principal), Yi Ming Oh (Associate). The batch stays at 4 verified emails unless you
hand-send Hausle's pattern address or another first-party source turns up.

## LinkedIn (`LINKEDIN.md`)

Five notes of at most 200 characters, sent by hand: John Maxwell, Johnny Mak and Scott Motta (all three Seton Hall
alumni, so they use your alumni opener), plus Koushiki Bose and Jordan Rosenhouse (already cold in the CRM).
**Rosenhouse is `blocked_by: michael-gormally.md`**: your call, see LINKEDIN.md.

## Before you send

- **Michael Gormally's follow-up is due today (10-29)** and sits in SHU Drafts as an in-thread reply
  (`outbox/2026-10-29-followups/`). You emailed him at PGIM High Yield on 10-22 and he hasn't replied. Send it with this batch.
- Ten new PGIM doors at once is a deliberate exception to the CRM's one-door-per-firm habit. The teams differ
  (securitized, direct lending, power, IG, LevFin, EM debt, multi-sector, CLO), so no two notes land on the same desk.
- Elise Moulinier is in Paris and Ty Bowman in Dallas. Their drafts already name the time difference.
