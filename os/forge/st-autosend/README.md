# S&T Gmail auto-send (built by ANVIL for OUTCRY, 2026-10-26)

Authority: `decisions/2026-10-26-st-outreach-auto-send.md` (Kenneth: *"I want you to be able to send emails by yourself they can't be ai and not-personalized"*). OUTCRY owns the lane. ANVIL built the send path and its gate checks. **Ultron audits before the first live send. Until then nothing sends**, and the manual pack (`areas/network/outbox/send-day/SEND.html`) stays the path.

## What it does

`run.py send-next` sends **at most one** first-touch email per run from kenneth.lionel73@gmail.com, and only when every check below passes **at send time**. The queue is today's `areas/network/outbox/send-day/<ET date>.json`. Nothing in that file is trusted: every rule is re-derived from the contact file, the outcomes ledger and this lane's own ledger.

| Rule (decision) | Where | Check |
|---|---|---|
| Can't read as AI | `policy.check_message` | `bin/outbound/human_voice.check_voice` empty; batch sameness ≤ 30% vs live drafts and auto-sent history; **full** slop lexicon (ai_tell **and** clarity) has 0 hits |
| Can't be generic | `policy.personal_anchors`, `hook_reuse` | opening paragraph names a distinctive anchor from **this** contact's file (firm field excluded, anchors shared with another live recipient excluded); the opening hook is not identical to, doesn't share its first 7 words with, and doesn't share >25% of its 4-grams with any other live draft or any auto-sent email |
| Verified addresses only | policy | `to` == the contact file's `email:`, file marks it verified, it isn't the pattern guess, `blocked_by` empty |
| Claims must be true | policy | id not in `send-day/supply.json` `held_claims` (unreadable file = deny all) |
| gate.py on every send | policy | `os/career/outreach/gate.score_queue` verdict SEND **on today's batch**. It fails **closed** here; gate.py itself fails open by design for manual sends |
| No double first touch | policy + ledger | no `first_touch` / `first_touch_mailbox` in the contact file, no outcomes row (either mailbox), no ledger row |
| Replies go to Kenneth | policy + transport | status must be `cold`; any `replied_at` denies; live Gmail search for any mail ever received from the address = HOLD (positive control first) |
| 10/day | ledger | counted from CLICKING/SENT/UNCONFIRMED rows. **Stays 10 after day 14**: a raise is Kenneth's next call |
| Human pacing | policy + ledger | weekdays 09:00–16:00 ET; ≥ 20 min since the last click; next slot = +20 + U(4,41) min, never on a :x0/:x5 minute |
| One ledger | ledger | hash-chained JSONL in `%LOCALAPPDATA%\jarvis\st-autosend\` (outside the auto-pushed repo); CLICKING is written **before** the click; Sent is the fact afterwards; an OS lock allows one run at a time |
| Morning brief lists every send | `run.py digest` | recipient, subject, full text; also written as `digest-<day>.md` in the state dir after each send |
| Kill condition | `run.py killcheck` + transport | a sending-limit notice in 24 h → KILLSWITCH; > 2 bounces in the first 40 (> 5%), then > 5%; 0 replies after 60. A mailer-daemon notice in 24 h holds the run |

## Scope cuts in v1 (deliberate)

- **Follow-ups stay manual.** The transport composes a new thread, and a `RE:` subject on a new thread fakes a reply, which is itself a spam tell. On 10-26 all 9 follow-ups in the queue carried `RE:`. Enabling them needs an in-thread reply transport and a re-audit (`FOLLOWUPS_ENABLED = False`).
- **No SHU failover from this path.** The 10-05 SHU backup is OUTCRY's lane (`bin/network/mailbox_cdp.py`), which drafts only and has never been verified live. A limit notice here kills the lane. It never moves the batch to SHU (mailroute rule 4).
- **The reply guard is address-only.** A domain-wide search would hold every Morgan Stanley send because of recruiting auto-mail. "One door per firm" is enforced upstream by `blocked_by`.

## Measured on the real queue, 2026-10-26 (dry, no browser)

**1/20 eligible.** All 9 follow-ups fail (the v1 cut, plus `RE:` colon and subject length). 9 of the 11 first touches score REWRITE in the outreach gate *when today's batch is scored together*: 26–38% of each body is a shared credential paragraph, and two have no recipient-specific fact. The send-day page labels them SEND. That label comes from an earlier batch and disagrees with gate.py today (OUTCRY finding). 5 more fail "address not marked verified", 2 are pattern guesses, 2 are MD-gate, and 2 reuse a 7-word opener.

## Going live (in order, none of it done)

1. Ultron audits this directory plus the gates it imports (`MANIFEST.json` lists them) and writes, in `os/forge/audits/`, the line `st-autosend-pin: <digest> SHIP`. Any later edit to any pinned file, **including TORQUE's human_voice.py or OUTCRY's gate.py/score.py**, changes the digest and stops live sends until re-pinned.
2. Kenneth adds one permission allow-rule naming this one script, and sets `ST_AUTOSEND_ALLOW=1` for the task only.
3. A scheduled task (weekdays, every 10 min, 09:00–16:00 ET) runs `<browser-use venv python> os/forge/st-autosend/run.py send-next --live`. The pacing lives in the ledger, not the task.
4. The kenneth-lionel73 Chrome profile must be **closed**: the transport launches its own Chrome on it and refuses if it's open (the 9222 drafter). OUTCRY has to sequence the drafter and the sender.

## Commands

```
python os/forge/st-autosend/run.py check [--summary]   # eligibility, per message, with reasons
python os/forge/st-autosend/run.py hooks               # reused-hook check alone (usable on the manual pack today)
python os/forge/st-autosend/run.py status
python os/forge/st-autosend/run.py digest [--day D]
python os/forge/st-autosend/run.py killcheck
python os/forge/st-autosend/run.py manifest [--write]
python os/forge/st-autosend/test_st_autosend.py        # 49 tests; 24/24 mutants killed (scratchpad mutate_st.py)
```
