# 11 S&T first touches in Kenneth's E-Club format (2026-10-26)

> **OWNER CHANGED 2026-10-27, on Kenneth's ask: all 11 are now drafts in SHU Outlook (kenneth.lionel@student.shu.edu Drafts),
> signed "Best, / Kenneth Lionel". Send from Outlook only and do NOT use SEND-GMAIL.html. If any of these already went out
> from kenneth.lionel73@ Gmail, delete that person's Outlook draft. After sending: `py -3 bin/network/mark_sent.py <ids> --mailbox outlook`.**

## v2, 2026-10-27 00:30 (OUTCRY). This supersedes the format notes below.

Rewritten after ANVIL's handoff (os/forge/routed/2026-10-26-outcry-st-autosend-built.md): v1 was 0/11 auto-eligible,
and 9 of 11 were REWRITE on the batch gate. v1 is kept at os/career/outreach/pack-backups/.
- **Intro:** "I'm a sophomore at Seton Hall studying Mathematical Finance." The name is gone, so the signature adds it
  once; the sender refuses 0 or 2. The co-VP line is out until you confirm it
  (os/career/outreach/confirmed-claims-ASK-2026-10-27.md).
- **Personal paragraph:** each one carries a verbatim 5-word fact from the contact file's sourced sections, or two anchors.
- **Ask:** worded differently in each email (Mon/Wed/Fri plus "work around your schedule" kept). The fixed
  "I'd love to hear more about your journey" line is gone, because it put every email over the shared-text cap.
- **Claims cut:** "I built a model of the Fed's reaction function", "I've started two companies of my own",
  "I've read about credit analysis". Also fixed: subjects over 7 words, "in between", "Not many", "shift", and "role"
  (CastleOak's no-positions rule).

| Check (all 11) | v2 result |
|---|---|
| os/career/outreach/gate.py, as one batch | SEND on every draft; shared text 13.5-18.7% (cap 25%) |
| os/forge/st-autosend/run.py check | 11/11 eligible (the pin is still withheld, so nothing auto-sends) |
| /slop | 0.0 clean |
| send_day lint + claim detector | clean |
| Words | 76-83 |

**One owner:** these ids are left off send-day/SEND.html (bin/career/send_day.py `gmail_pack_owned`). Send them from
SEND-GMAIL.html only.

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
