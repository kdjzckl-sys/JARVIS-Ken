---
name: Aadi Thayyar
network: s-and-t
tier: md
entry: directed
role: MD
firm: JPM Asset Management
group: Equities & MAS Technology
how_kenneth_knows: ""
how_met: cold
status: cold
source: kenneth-sheet
sourced: 2026-09-15
first_touch: 2026-09-21
planned_first_touch: "2026-10-06"
last_touch: 2026-09-21
next_touch: 2026-10-09  # re-dated 2026-10-01 connect-queue pass
priority: high
pirate_overlap: false
email: ""
email_pattern: "aadi.thayyar@jpmorgan.com"
email_pattern_basis: "jpmorgan published format (medium confidence), constructed 2026-09-15 by bin/network/email_patterns.py. HYPOTHESIS — never observed."
linkedin: ""
channel: ""
channel_verified: pattern
email_source: ""
email_verified: ""
phone: ""
inbox: ""
channel_source: ""
channel_checked: ""
headline: "Chennai, and a sponsorship question"
template: "md-t3"
queued_at: "2026-09-15"
gmail_draft_at: "2026-09-15"
---

# Aadi Thayyar

**Firm:** JPM Asset Management
**Seat:** MD
**Group/desk:** Equities & MAS Technology
**Tier:** UNMAPPED — title did not map cleanly; do not guess one

## Why them

Build a relationship (Sponsership)

## Talking point (Kenneth's own note, verbatim from the sheet)

From Chennai, Tamil Nadu, Did BD & AI projects

> Entered from `S&T Networking.xlsx` on 2026-09-15 via `bin/network/sheet_sync.py`.
> `entry: directed` — Kenneth named this target himself, so there is no
> fabrication risk, but he has not met them: the relationship is cold and
> `how_kenneth_knows` stays empty. The talking point above is his research,
> not a retrieved first-party claim. **Anything in it that would go into an
> outgoing email must be verified against a public source first** — a detail
> that is wrong in a cold email to an MD is unrecoverable.

## Channel

No address retrieved yet. Run:

    py -3 bin/network/sheet_sync.py --status
    python bin/network/email_patterns.py "Aadi Thayyar" "JPM Asset Management"

A constructed address goes in `email_pattern:`, never in `email:`.

## Draft - first touch (personalized batch, 2026-09-22)

**Subject:** Chennai, and a sponsorship question

**Personal hook:** KENNETH'S OWN NOTE (sheet row 2): 'From Chennai, Tamil Nadu, Did BD & AI projects' / Purpose: 'Build a relationship (Sponsership)'. This is the ONLY Tamil hook in the lane and Kenneth is fluent in Tamil (memory.md line 23). *** UNSOURCED - Kenneth must confirm where the Chennai fact came from before sending. *** Address is CONSTRUCTED.

**Hook source:** Kenneth's hand-typed column, S&T Networking.xlsx row 2 - NO source URL

> [!warning] ADDRESS IS CONSTRUCTED, NOT VERIFIED
> `aadi.thayyar@jpmorgan.com` was built from a published firm format and has never been
> observed. Confirm it before sending. A non-reply from a guessed address
> may be a bounce, and a bounce scored as a rejection teaches the outreach
> ledger the wrong thing about the message.

```
Aadi -

Cold note, no mutual. I am Tamil, and Chennai sitting on a JPM Asset Management technology profile is not something I was going to scroll past.

I am co-vice president of the Hall Street Fund at Seton Hall, and I build AI systems - two of them, running in production, not coursework.

Would you speak to our analysts about what equities technology actually decides? And separately, if JPM sponsors student funds, I would like to know who owns that.

If neither is yours, one line pointing me elsewhere is plenty.
```

**Gate:** cleared `os/career/outreach` on 2026-09-22 as part of a 35-message batch (mean boilerplate share 5.1%).

## Touchpoints

- 2026-09-21 - **First touch SENT** by Kenneth (email, "Loyola College Laila"). Read back from Gmail Sent by `bin/network/mail_sync.py`.
- 2026-10-05 — First-party email retrieval pass (OUTCRY brief): NOTHING FOUND for this person; email: stays empty, email_pattern unchanged and still unverified. EDGAR address + surname 0 hits; no first-party bio found. JPM shows TWO schemas (first.last and first.middleinitial.last) and TWO domains (jpmorgan.com, jpmchase.com), so the pattern is weaker than 'medium'.
- 2026-10-06 — Second email-retrieval pass (OUTCRY brief: papers, own site, speaker pages, bylines, filings, press contacts). UNCONFIRMED. EDGAR "thayyar" = 0; no public author line or press contact.

## 2026-10-01: followup-t1, staged 2026-10-09

**State:** first touch SENT 2026-09-21 to `aadi.thayyar@jpmorgan.com` (subject "Loyola College Laila", Gmail thread `1a0a628299d9d68f`, per `areas/network/learning/mail-sync.jsonl`). The address is a **pattern**, never printed. mail_sync logged **no bounce** through 2026-09-30, which is weak evidence of delivery. Not proof.

**Limit, stated:** the sent body could not be read here. The Gmail connector is a different mailbox from the one that sent it, and the draft in this file has a different subject, so it may not be the text that went out. The follow-up therefore does not restate the question. It goes as a **reply inside that Sent thread**, so the question sits directly below it.

**New information (followup-t1 rule):** the FOMC reaction-function engine, "36y walk-forward, ordered logit" (`os/career/connect/profile.json` gives.fomc -> `os/career/os.json external.fomc`). Framed as "one thing I left out", not "since", because it predates 09-21.

**Channel:** email reply in thread `1a0a628299d9d68f` (Kenneth's own Sent). Gate `--level md`: MASS 10, SIGNAL 69.4, SEND.

> Aadi, following up on my note from 21 September with one thing I left out: I built a Fed reaction-function model, an ordered logit walk-forward tested across 36 years of FOMC meetings, and it refreshes on its own schedule. Same question stands, and the answer is still one line.
>
> Kenneth Lionel

**followup-t2 (the release), if silent 10 business days after this one goes out:**

> Last one from me on this. I'll assume it's a bad stretch rather than a no. If the question is ever worth two lines, my inbox is open; either way I'm helping run the Hall Street Fund this year as co-VP.

**MD note:** any further ask to this seat is `pirate`'s (md-t1). Extro stops after t2.

- 2026-10-01: followup-t1 staged 2026-10-09 (11 days past its 09-28 due date), t2 written. Nothing sent.

- 2026-10-01 (pm): followup-t1 and t2 REDRAFTED in kenneth-t1 voice ("Hey Aadi", "Best regards, Kenneth Lionel"). t1 now carries the FOMC public dashboard (live 2026-09-30), which is genuinely new since 09-21. There is no call ask, because the md gate forbids one. Live text: `areas/network/connect/drafts/2026-10-01.md` section `aadi-thayyar`. Gate md MASS 10 / SIGNAL 74. Send 2026-10-09. Nothing sent.

## 2026-10-04 — VOICE REWRITE. THIS IS THE LIVE SEND. Supersedes every earlier draft in this file and in connect/drafts/2026-10-01.md / 2026-10-02.md.

Why rewritten: the 10-02 send sheet scored 17/20 and lost on voice: every message ended on a soft escape hatch plus "Best regards, Kenneth Lionel", and "10 minutes by phone, Tuesday through Thursday" repeated across the batch. This version drops the escape hatch, signs by channel (chat-register "Kenneth" or nothing in threads Kenneth has already had; no sign-off on connection notes; "Best regards, Kenneth Lionel" only on cold first-touch email), and asks for one specific thing.

Email **reply inside Kenneth's own Sent thread `1a0a628299d9d68f`**. **Send Fri 2026-10-09.** No call ask (md gate). Address is still a pattern; no bounce logged through 09-30.

> Hey Aadi,
>
> One update since my note of 21 September: I built a public dashboard for my Fed reaction-function model. Ordered logit, 36 years of FOMC decisions, walk-forward tested.
>
> The question in that note is still the one I most want answered. Could you give it a line when the desk is quiet?
>
> Kenneth Lionel

- Gate `--level md`: MASS 10.0 / SIGNAL 68.8, SEND (2026-10-04). 55 words, 310 characters.

**followup-t2 (the release)**, same thread, only if silent 10 business days after t1: **on or after Mon 2026-10-26.** Gated at `--level followup`. One of two release lines on the sheet. After this extro stops; any further ask is `pirate`'s.

> Hey Aadi,
>
> Last note on this, and no reply needed. I'll read the silence as a busy quarter, not a no. If the question ever earns two lines, I'll be glad to have them.
>
> Meanwhile I'm co-VP of the Hall Street Fund, and the dashboard I built still updates every weekday across 36 years of FOMC decisions.
>
> Kenneth Lionel

- Gate `--level followup`: MASS 10.0 / SIGNAL 60.0, SEND (2026-10-04). 59 words, 317 characters.

- 2026-10-04 — Voice rewrite written (extro). Nothing sent. After sending: `py -3 bin/network/mark_sent.py aadi-thayyar`.

## Draft - followup-t1 (email, send Tue 2026-10-20, ONLY after the checks below)

> Hey Aadi,
>
> Following up on my note from September. Since then I launched a public dashboard that models how the Fed reacts to each new data release, which is the closest I've come to building for a desk.
>
> One question, answerable in a line: what does equities technology at JPM Asset Management decide that the portfolio managers never see?
>
> Best regards,
> Kenneth Lionel

- 63 words. Gate `--level md` (stdin): MASS 10 / SIGNAL 49; only flag ANCHOR (stdin artifact). The template's call re-offer was removed: the gate flags a call ask to a cold MD as the wrong channel, so the ask is one question answerable in a line.
- New information: the FOMC reaction-function dashboard went public 2026-09-30, after the 09-21 first touch.
- **Before sending:** (1) the address `aadi.thayyar@jpmorgan.com` is CONSTRUCTED, never observed; search Gmail for a bounce on the 09-21 send first, and if it bounced, do not send this to the same address. (2) The Chennai hook in the first touch is still UNSOURCED; this follow-up does not repeat it.
- Follow-up trigger: this is t1. One t2 ten business days after it, then stop.
- 2026-10-18 — Drafted by extro (connect queue followup, 14 days overdue). Nothing sent.

- 2026-10-20: Queue followup (16 days overdue). The 10-18 followup-t1 is restated unchanged. Send only after a Gmail bounce check on the constructed address. Nothing sent (extro-daily).
