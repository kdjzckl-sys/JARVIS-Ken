# 11 S&T first touches in Kenneth's E-Club format, for kenneth.lionel73@ Gmail Drafts (2026-10-26)

**Kenneth (10-26):** "paste the draft emails in kenneth.lionel73@ and send them out in my outlook email make sure the format is similar to my emails out for the entrepeneurship club because they are personalized."

**Nothing here sends.** `decisions/2026-10-26-st-outreach-auto-send.md` holds every auto-send until ANVIL's send path passes an Ultron audit. Kenneth clicks Send on each one.

## What changed from the 10-22/10-26 versions

The structure now follows `areas/network/campaigns/STYLE-eclub-speaker-email.md`:
1. Who he is, in one line (Mathematical Finance sophomore, Seton Hall, co-VP of the Hall Street Fund).
2. One paragraph only that person could receive, using the same verified first-party hook as before.
3. The ask, as a question.
4. His E-Club call line, adapted: "I'd love to hear more about your journey," plus Mon/Wed/Fri and "work around your schedule" (10-20 rule).
5. Ends "Best," with no name, the way the E-Club emails did, because the mailbox appends the signature. **Check at load:** if kenneth.lionel73's compose shows no auto-signature, add "Kenneth Lionel" under "Best,".

The cold S&T gate's 100-word hard cap wins over the E-Club 110-170 length, so these run 88-96 words.

## Checks (2026-10-26, scratchpad score_pack2.py)

| Check | Result |
|---|---|
| `/slop` | 0.0 clean on all 11. Pilecki and Davis first tripped the "tricolon" counter on lists of three or more; both were cut to two items. |
| Outreach MASS (cap 40) | 3-10 |
| Length (cap 100) | 88-96 |
| Reused opening hook | none |
| Remaining flag | ANCHOR only. This is the known `--stdin` artifact: the scorer can't see the contact file. SIGNAL 49-59 drops for the same reason. |
| Claims | Only school, major, year, co-VP of HSF (confirmed on record 10-22) and the Fed model (true). None of the three held coverage claims appear. |

## Not in this batch, on purpose

- **The 7 follow-ups** (Teti, Vazquez, Bradbury, Fritz, Barker, Shea, Kmetyk) stay in **SHU Outlook**. They reply to threads that started from kenneth.lionel@student.shu.edu, and the same follow-up from a Gmail address would split the thread. Their cards are in `send-day/SEND.html`.
- **Mackintosh, Cuadrado:** held by the bank-MD call-ask gate (Kenneth's call).
- **CastleOak (Davis):** the careers page says not to contact employees about positions. The email never mentions one. Keep it that way.

## Loading (blocked 2026-10-26 14:45: C: at 0.17 GB free)

Gmail drafting runs over headless CDP on profile `browser-use-agent/profiles/kenneth-lionel73` (port 9222, `bin/network/mail_sync.py launch()`). Launching Chrome with almost no disk space risks corrupting that profile's login, so wait for C: > 1 GB. Recipe: OUTCRY MEMORY 2026-10-02 / 2026-10-10 (compose via `?view=cm&fs=1` prefill, insertText not insertHTML, verify in Drafts).

## After Kenneth sends

`py -3 bin/network/mark_sent.py <ids> --mailbox gmail` for these 11. These go out from Gmail. The 10-16 rule "all S&T through SHU" is superseded for this batch by Kenneth's 10-26 instruction and the 10-26 decision, which makes Gmail the primary S&T mailbox.
