# SHU Outlook redraft, 2026-11-09 (status: loading into Drafts; nothing sends)

Kenneth, 2026-11-09: "draft all the s&t recruiting workbook people on my outlook and redo the drafts already there, do research on the people before drafting the email."

**Nothing sends.** Drafts land in kenneth.lionel@student.shu.edu Drafts through Outlook web's own compose + autosave. Kenneth sends each by hand.

## Scope (roster.json)

449 S&T CRM contacts. In scope: **209** = 59 existing drafts redone + 4 follow-ups redone + 1 stray draft + 145 new. Out of scope: 192 with no email anywhere, 42 already emailed (no second cold email), 7 who replied. Not touched: 6 E-Club sponsorship drafts, the PGIM HireVue note, the empty iOS stub.

## How each draft was built

Research agent per batch of 12-13 (BRIEF.md): seat re-verified on a first-party page fetched today, one true detail quoted from a page actually fetched (never a search snippet), address verified first-party or left blank, draft in Kenneth's 10-20 style, scored with `os/career/outreach/cli.py`. Then `assemble.py` gates the whole set: exact sign-off, banned phrases (no "I'm a sophomore" opener, no "Your bio says", no dashes, no "quick call"), human_voice per-message tells, hook/question unique across the set, and full-body unique within each firm.

Note on sameness: Kenneth's identity line and Mon/Wed/Fri ask repeat across drafts by design; the gate checks the hook + question for reuse, and full bodies only among people at the same firm.

## Old drafts (decision for Kenneth)

Each redone person now has TWO drafts in Outlook: the old one (dated 10-14 to 10-30) and the new one (dated 2026-11-09). The new one is the one to send. Deleting the old ones is Kenneth's call: in Outlook, Drafts, sort by date, select everything before 11-09 except the E-Club and PGIM HireVue items, Delete (they go to Deleted Items and stay recoverable). JARVIS can do this on request.

## Read before sending (wave 1, from the research reports)

- **Not re-verified today (site blocked fetches):** Alan Greco (Ramirez, 403; last first-party read 10-22, hook is his 2022 Bond Buyer quote), Fernando Paez Gonzalez (BBVA research site 403; seat and address from the 10-22 browser read), Justin Dillon (J W Korth behind a JS challenge; open his page in a browser first).
- **Seat changed:** Gabe Russell is now Vice President (research) at Roberts & Ryan; draft written for VP.
- **Hooks replaced because the old ones didn't hold up:** Kimberly Unger (Human UPtions / school list not on any page; now NASD attorney to STANY CEO), Gideon Pell (NY Life CRO claim not on Baruch pages; now Imperial maths + ERM), Jessica Rabe ("13,000 feet" skydiving line not on her page; dropped), Rob Fine ("1991" and the Descap buyer dropped; two Brean bios disagree).
- **Addresses held as recorded, not re-read today:** Amy Raymond (page obfuscates it), Hitesh Mittal (from BestEx's 2020 SEC letter), Sander Gerber and Tyler Gellasch (CRM first-party sources), Ryuta Makino (Gabelli mailto is script-rendered).
- **Follow-ups with no address on file:** Matthew Raskin, Michael Gormally, Michael Perilli. The 10-22 emails went to pattern guesses and have not bounced. Best path: open the sent 10-22 email in Sent Items and reply there, pasting the new text, so it threads. Their new drafts have a blank To.
- **Same firm, send one at a time:** PGIM (Elise Moulinier, Florence Chan, Brent Huggins, Ty Bowman), NY Fed (Owen Engbretson + others in later batches), Wells Fargo (Azhin Abdulkarim + Jackie Benson later), Noble, Gabelli. One door per firm still stands as OUTCRY's rule: send the most relevant person first and wait for a reply or a week.
- **Skipped:** Ivan Sirotkin ("Baruch IMG to BNP"): FINRA shows an investment-banking seat at Wells Fargo, not S&T at BNP, and no email on file. The old draft is wrong on the facts.
- **Non-S&T seats in scope:** Autumn Qiu (public finance), several equity research associates (Hovde, Craig-Hallum, Needham, Zacks). Drafted as markets-adjacent; Kenneth decides whether to send.

Waves 2-3 (145 new contacts) append below as they land.

## Files

`roster.json` (who and why), `batches/` (research input + per-batch reports), `drafts/<id>.json` (draft + evidence + score), `gate.md` (gate result), `load-plan.json` / `queue.json` (what loads), `loaded.jsonl` (what is confirmed saved in Outlook), `assemble.py`, `chunk.py`.
