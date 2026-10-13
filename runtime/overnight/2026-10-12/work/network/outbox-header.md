# S&T new targets: 2026-10-12 overnight batch (status: for-kenneth-review)

**Nothing here is queued or sent.** These join the ~100 S&T and E-Club drafts already waiting for your review.
This batch has no path to a mailbox by design:

- The 21 contact files carry the draft under `## Proposed draft (for Kenneth's review: NOT queued)` and have **no**
  `headline:`. `bin/network/st_line.py queue` only picks up a `## Draft` heading plus a headline, and its output
  (`st-emails.json`) is what the SHU Outlook auto-send path reads. Checked: `py -3 bin/network/st_line.py queue --dry-run`
  would queue 52 existing contacts and **0 of these 21** (re-checked after all 21 were built).
- **To approve one:** in its contact file, rename the heading to `## Draft`, add the `headline:` line the file names,
  and run the normal queue. One at a time is fine.

## What the batch is

- **21 verified (target 20).** Every address is printed on the person's own employer page and was re-fetched and
  matched tonight (`work/network/verify_emails.py`). None was guessed. Two are Cloudflare-protected and were decoded from the page's own bytes.
- **Sourcing reality:** 11 research passes, ~500 firm sites. Boutique sell-side bios now mostly print a phone, a
  web form or `info@`, and almost never a person's address. ETF issuers print only desk aliases. The surface that still yields is **small and mid-size
  buy-side managers** (13 of 21) plus a few regional dealers (8 of 21). Few of these are in NY/NJ. Northeast firms
  with printed emails were either already in your CRM or don't print them. Per-surface blockers are in
  `runtime/overnight/2026-10-12/work/network/st-*-blocked.md`.
- **Seniority mix:** 3 analyst, 3 associate, 4 VP, 5 director, 6 MD. Juniors are dated first because they reply
  more. MDs get a question and no meeting ask (your 09-29 hybrid rule). Non-MDs get a 15-minute ask with two named
  weekdays one week after the proposed send.
- **Gates:** `bin/outbound/human_voice.py` 21/21 pass. `os/career/outreach/gate.py` 21/21 cleared (boilerplate 0–12%).
  Three drafts were first held on ANCHOR (no firm-specific fact) and fixed by naming the firm. Masterson's firm name
  ("Bradley, Foster & Sargent") trips a false positive on the word "Foster", so his note anchors on "Hartford".
- **Dates:** Nov 10 → Dec 18, then Jan 5–6 2027. One new note per weekday, only on days already carrying ≤2 S&T
  touches. Skipped: Nov 4 (The Journey), Nov 13 (Baruch conference), Nov 25–27 (Thanksgiving), Christmas week. No
  offered call day falls on a holiday. October is full (6–9 S&T touches a day through 10-29). If a send slips,
  re-date the two weekdays inside the note.
- **Held, not drafted:** Jim McCourt (Meeder). The printed title is "Director, Advisory Services", and trading is one
  duty in his bio, so it isn't a trading seat. Near misses with an email but no bio, or a bio but no email, are in the
  brief (`JARVIS/wiki/raw/agents/extro/2026-10-12-rooms-list.md` §4) if you want to relax a gate yourself.
- **One door per house** is held throughout. Same-firm alternates are named in each contact file's Notes and were not sourced.

## The drafts (in proposed send order)

