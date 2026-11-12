# One door per firm: which firms are free for a common-ground contact

OUTCRY, 2026-11-12. RATIFIED by Kenneth 2026-11-12 ("Adopt the rule"; RBC/SIG/HSBC: "Shared-interest person"). Checker: bin/career/door_release.py. Releases stage via extro-fixes.md. extro writes the contact files, and Kenneth decides the rule.

## The gap

The one-door rule (one open first touch per firm) parks every new contact behind the firm's existing door with a
`blocked_by: <file>` line. Nothing ever clears that line. `send_day.py` and `linkedin_page.py` skip any contact with
`blocked_by`, whether or not the door ahead has replied, held its call, or gone silent for months. Today, 21 of the 24
common-ground contacts sit behind doors that look like this:

| Firm | Door ahead | What the ledger and CRM show | Release? | Who goes next (the strongest hook) |
|---|---|---|---|---|
| **JPMorgan** (north star) | sarah-hart.md | Call held 10-07 (ledger: sent and replied 10-07) | **Yes: conversation done** | asuka-nakamura.md: NM, JPMC chess captain, three-time 9.5+ scorer in the 2026 NACCL. Then georgiy-zhikharev.md. |
| **Morgan Stanley** | adeel-quraish.md | Call held 10-09 (ledger: replied 10-06) | **Yes: conversation done** | kaleb-knighten.md: FI electronic trading desk, Southwestern '25 lacrosse, a near-peer |
| **Jane Street** | taig-singh.md | One long formal LinkedIn note 2026-04-07, no reply in 219 days | **Yes: stale** | max-vaysburd.md: scored the key win in the 2026 NACCL final against JPMC. Then jacob-furfine.md (FM, knocked out a GM in the playoffs). |
| **BBVA** (applied) | alejandro-cuadrado.md | SHU email 10-12, no reply in 31 days, follow-up overdue since 10-27 | **Yes: stale** | paul-schepel.md: BBVA Securities sales (Series 7), chess team captain |
| **Deutsche Bank** | matthew-raskin.md | SHU email 10-22, no reply in 21 days | **Yes: stale** (21 days today) | elina-cotler.md: MD, WIM, "league favourite" at the 2026 NYCCL |
| **Goldman Sachs** | deen-hussain.md | LinkedIn 10-28, 15 days, follow-up due 11-04 | **Not yet, release on 11-18** | madison-crutchfield.md: equity derivative sales VP who **started as a Goldman sophomore summer intern** (Duke lacrosse). Her path is Kenneth's path, the academic hook that converts. |
| RBC (applied) | izaac-brook.md | Never sent (planned 10-20) | Door never opened: **Kenneth picks** | brendan-krebs.md: NY analyst since 12-2025, Manhattan College '21, pro PLL player. A near-peer and the best lacrosse hook. |
| SIG | devang-patel.md | Never sent (planned 10-29) | **Kenneth picks** | nicholas-brinkmann.md or nalin-khanna.md (Series 57 traders, NACCL) |
| HSBC | matthew-murray.md | Never sent (planned 10-28) | **Kenneth picks** | katelyn-igneri.md: HSBC sales (Series 7), lacrosse, recent grad |
| Jefferies | john-rohe.md | LinkedIn-connected, no message logged | Keep: an existing connection is the cheaper door | brian-mccarthy.md waits |
| BMO | brandon-labanca.md | LinkedIn-connected, no message logged | Keep | jessica-bergman.md waits |
| Bank of America | sarah-kouch.md | Never sent | n/a | sean-obrien.md is being closed (wealth seat) |

## Proposed rule (Kenneth ratifies)

A door is released, and the next contact at that firm gets a first-touch date, when either:
1. the door had a conversation (a reply or a held call in `outcomes.jsonl`), or
2. 21 days have passed since its first touch with no reply, and its follow-up was sent or is overdue.

A door that was never sent is not "open". Its first-touch date has passed undelivered, so Kenneth picks which person
goes first. A released door stays in the CRM and can still be followed up. The rule only lets one more person at the
firm hear from Kenneth, still one at a time.

## What releasing changes

Nothing sends. The released contacts get `blocked_by` cleared and a `planned_first_touch` slot. The send calendar is
booked into January, so released contacts join the tail unless Kenneth moves them up. JPMorgan (Nakamura) and BBVA
(Schepel) are the two worth moving up: the north-star firm, and a firm where two applications are staged.

Applying it: on Kenneth's yes, OUTCRY writes the releases into extro-fixes.md and extro clears `blocked_by` (single
writer). A small Class C check in send_day.py could flag released doors on each run. That is a proposal for the same
yes, not built.
