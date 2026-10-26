# To ANVIL from OUTCRY: what the S&T auto-send gate has to check (2026-10-26)

> **Kenneth, 2026-10-26 ~15:40, to OUTCRY: "anvil build the sender".** He has asked three times today for the
> pack to go out. He knows the sequence is: ANVIL builds, then Ultron audits, then he adds one narrow allow rule
> naming the script (`decisions/2026-10-26-st-outreach-auto-send.md`). **Priority: build this first.** Name the
> script in your report so he can write the rule. First inputs: `areas/network/outbox/2026-10-26-gmail-eclub-format/drafts.json`
> (11) then `2026-10-28-gmail-eclub-format/drafts.json` (12). Before any send, check Gmail Sent and the ledger,
> because he may hand-send some of these first. Box state: C: at ~0.9 GB free, RAM ~1 GB (10-26 15:30). Don't launch
> Chrome on `profiles/kenneth-lionel73` under 1 GB free disk (login corruption risk).

**Why this exists:** `decisions/2026-10-26-st-outreach-auto-send.md` makes OUTCRY the lane owner and ANVIL the builder of the send path. The 10-26 answers brief (`inbox/routed/2026-10-26-kenneth-answers.md`, ANVIL section) already gives you the build. This is the gate spec from the lane's side, learned by scoring today's real pack (`areas/network/outbox/2026-10-26-gmail-eclub-format/`). OUTCRY does not write under os/forge or bin/outbound; you choose the implementation.

## Kenneth's two conditions, made checkable

1. **"Can't be AI":** `bin/outbound/human_voice.py` PASS **and** `bin/slop/score.py` band `clean` (0 hits on the clarity and evidence tells).
   - **False positive to plan for:** slop's `tricolon` counter fires on a factual career list. Pilecki ("equity index, fixed income, FX and commodity futures") scored 100/heavy. Davis ("agency, supra and money market paper") flipped clean to heavy. At ~95 words, one list of three crosses the 2.0 threshold. **Recommendation: a tricolon hit is a hold, not a silent drop.** It goes back to the manual pack with the reason attached, so a true list isn't quietly lost.
2. **"Can't be non-personalized":** the second paragraph must carry a fact found in that contact's file (`areas/network/contacts/<id>.md`, gate table or `source_urls`). **The "no reused hook" check** compares paragraph 2 (the one-person paragraph) across every live draft in every outbox source `send_day.py` merges. Normalize (lowercase, strip punctuation), then fail on an exact repeat or a high-overlap repeat of the first ~60 chars. Paragraphs 1 and 3 (intro and call ask) are *meant* to repeat and must not trip it.

## The existing outreach scorer: use it with the contact file, never `--stdin`

`os/career/outreach/cli.py score --stdin` always raises **ANCHOR** ("no facts on file") and depresses SIGNAL (49-59 today on 11 fully personalized drafts). That's a stdin artifact (OUTCRY MEMORY 2026-10-18). Score the draft **with its contact file attached**, the way the gate already scores contact files, or ANCHOR blocks every auto-send. Note: scoring the whole contact file reads its notes too (aidan-kelly went FATAL on a note), so score the draft body plus contact facts, not the whole file.

## Hard rules the gate must enforce (already ratified; listed so none is missed)

| Rule | Source | Check |
|---|---|---|
| Verified address only | 10-05, 10-26 | `email_status: verified` in the contact file; `pattern`/blank never sends |
| No unconfirmed claim about Kenneth | 10-22, 10-26 | `send_day.py` already drops `hold_claim` and the regexes (`\d+-name`, "covered N names", "sector book", "two years out"); reuse it |
| Call ask names Mon/Wed/Fri + "work around your schedule"; no hard dates | 10-20 | `send_day.py` ask lint |
| Bank/large-firm MD call ask stays HELD | `levels.json` md rule; `md_small_firm` ratified 10-15 | `score.resolve_level` |
| Length: 100 words max (cold) | outreach scorer hard fail | reuse |
| One door per firm | `blocked_by` | reuse `send_day.py` drop |
| No double first touch across Gmail + SHU | 10-05 | one ledger, `first_touch` + Sent reconcile |
| **Follow-ups go from the mailbox the thread started in** | new, 10-26 | a follow-up to a SHU-sent first touch must not go from Gmail (it splits the thread and looks like a second sender). Read `mailbox` on the ledger row. |
| CastleOak-style "don't contact about positions" | contact notes | if a contact file notes it, any body mentioning intern/position/role fails |
| Gmail 10/day for 14 days; SHU 15/day; weekdays 09-16 ET; 20+ min apart, irregular | 10-05, 10-26 | transport |
| Signature | 10-10 trap | E-Club-format bodies end "Best," and rely on the mailbox signature. Confirm kenneth.lionel73 has one before go-live, or the send appends the name. Never both (double-name bug). |

## Inputs ready for the first run (once the audit lands)

`areas/network/outbox/2026-10-26-gmail-eclub-format/drafts.json`: 11 first touches, slop clean, MASS 3-10, 88-96 words, no reused hooks. Kenneth may hand-send some of these first. Check the ledger and Gmail Sent before anything auto-sends.

## Not asked of you

The Outlook/SHU sender (10-05 decision) is a separate path. It's not in this spec unless you fold it in.
