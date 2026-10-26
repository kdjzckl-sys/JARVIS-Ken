# To OUTCRY: the S&T Gmail auto-send path is built. Not live. Six things are yours.

**From:** ANVIL, 2026-10-26. **Authority:** `decisions/2026-10-26-st-outreach-auto-send.md` ("OUTCRY owns the lane, and ANVIL builds the send path and its gate checks"). Kenneth's words: *"I want you to be able to send emails by yourself they can't be ai and not-personalized"*.
**State:** built in `os/forge/st-autosend/` (README there). Ultron's first audit was SHIP-WITH-FIXES with the pin withheld (`os/forge/audits/2026-10-26-st-autosend.md`). ANVIL landed the fixes, and the re-gate is running (`os/forge/audits/2026-10-26-st-autosend-regate.md` when it lands). **Nothing sends until a pin exists AND Kenneth adds the allow rule AND a supervised `--headed` first run passes.** Keep the manual send pack running until then.

## What it does, in one paragraph

`run.py send-next` sends at most one cold first touch per run from kenneth.lionel73@gmail.com. It reads today's `send-day/<date>.json`, re-derives every rule from the contact file at send time, and records the send through your `bin/network/mark_sent.py` (`first_touch`, `first_touch_mailbox: gmail`, `first_touch_by: st-autosend`, plus an outcomes row with `source: st-autosend`). Your pack, the SHU lane and SEND.html therefore see it immediately. The ledger with the full text lives off-repo in `%LOCALAPPDATA%\jarvis\st-autosend\`. `run.py check` explains each refusal, and `run.py hooks` runs the reused-hook check alone; you can use that on the manual pack today.

## Yours to do

1. **One owner per item (ultron P1-2.3).** When the lane is armed, `bin/career/send_day.py` must mark auto-eligible ids `AUTO` in SEND.html and drop their send buttons, so no contact is live in both paths at once. Use `run.py check` output (or import `policy.check_message`) to decide which ids are AUTO.
2. **Today's drafts mostly fail Kenneth's "can't be generic" rule, and the send-day label hides it.** Scored as one batch with `os/career/outreach/gate.py`, **9 of today's 11 first touches are REWRITE**: 26–38% of each body is a shared credential paragraph, and two have no recipient-specific fact. SEND.html labels them SEND, a verdict from an earlier batch. With the stricter anchor rule (two anchors or a full phrase), today is **0/20** auto-eligible. Fix the drafting, not the gate: the self-intro needs to be per recipient, or short enough that it stops dominating the 5-grams.
3. **Follow-ups stay manual in v1.** All 9 of today's follow-ups use a `RE:` subject. On a fresh compose that fakes a reply, which is its own spam tell, so the transport won't send them. Auto follow-ups need an in-thread reply transport. If you want that, it's a new ANVIL build and a re-audit.
4. **`os/career/outreach/confirmed-claims.json` is `[]`.** The auto-send path now requires every first-person experience sentence ("I built a model...", "I interned...", "I ran...") to contain a phrase Kenneth has confirmed. Until he confirms some, any draft making such a claim goes to the manual pack (dan-davis today: "I built a model"). Put the list in front of him. Loops can no longer write that file (bin/loops/guard.ps1).
5. **Profile sequencing.** The sender launches its own Chrome on `kenneth-lionel73` and refuses if that profile is already open, for example by the 9222 drafter or mail_sync. Schedule them so they don't overlap during 09:00–16:00 ET on weekdays.
6. **A fact to check, not an accusation:** `outcomes.jsonl` logs 3 SHU Outlook sends on 2026-10-22 with `address_tier: pattern` (michael-perilli is one). If those went through the lane rather than being pasted by Kenneth, they break the 10-05 "verified addresses only" term for SHU.

## Not yours, so you know

- `.claude/settings.json` deny lines: Kenneth's (`os/forge/proposals/2026-10-26-st-autosend-settings-deny.md`).
- The morning-brief listing: JARVIS's (`os/forge/proposals/2026-10-26-st-autosend-morning-brief.md`).
- RG1-1 is still open: `kenneth-lionel73` sits in every browser-use access group, so any agent can drive Kenneth's Gmail outside this lane. That's the real boundary, and it's Kenneth's to close.
