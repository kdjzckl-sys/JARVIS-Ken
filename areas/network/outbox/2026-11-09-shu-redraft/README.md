# SHU Outlook redraft, 2026-11-09 (status 2026-11-10: restyled to the Oct 20 shape, syncing into Drafts; nothing sends)

Kenneth, 2026-11-09: "draft all the s&t recruiting workbook people on my outlook and redo the drafts already there, do research on the people before drafting the email."

Kenneth, 2026-11-10: "sync drafts, the ones I already sent please dont draft them on my outlook email and i want them to be like the emails i sent out for the oct 20 event but keep it brief"

## 2026-11-10 restyle (read this first; the sections below describe the 11-09 build)

- **Already emailed, never drafted.** Mailbox truth, not the CRM (the CRM still shows these as `cold` with no `last_touch`): every SHU Sent Items message 09-15 to 11-09 (191) checked against `to` / `guessed_address`; Gmail sent is empty for 120 days. Skipped with `skip_reason` "already emailed": Jodie Gunzberg (11-04), Chris Droussiotis (11-04, Unity advisor email), Larry Tabb and Lauren Steiner (10-22), and the four follow-ups whose first email went 10-22 (Laurie McMullen, Matthew Raskin, Michael Gormally, Michael Perilli). None was in Outlook. The CRM `last_touch` for these is still blank: OUTCRY's to fix.
- **Shape** (from his Sent Items "Betting odds and beer sales" + "811 tickets", 10-20): `Hi <First>,` / identity line + ONE plain statement about them / call ask + closer / `Best,` `Kenneth`. About 65 words. No question in the body, no Mon/Wed/Fri, no signature block.
- **How it is built:** `restyle.py`. Four agents wrote one line per person from that person's own `hook` / `evidence` only (`restyle/BRIEF.md`, `restyle/lines-*.json`, each agent note copied to the draft's `line_note`). The identity line, ask and closer rotate through his own wordings, and colleagues at one firm always get different ones. The pre-restyle body is kept in each draft's `body_v1`. Hand fixes: `setline.py` (line) and `fix.py subject` (subject), both logged.
- **Closer:** the founder line ("I'm also a founder myself, working toward sustainable income now and building companies down the road...") is swapped for a desk line ("I'm working toward a seat on a markets desk, so your perspective would mean a lot."). To use his exact founder line: `py -3 restyle.py build --closer founder`, `py -3 assemble.py`, then re-sync.
- **Gate:** `assemble.py` now expects `Best,\nKenneth`, 35-90 words, and judges sameness on the line about the person (identity / ask / closer repeat by design). v1 gate kept as `assemble.v1.py`. 179 pass, 9 held (unconfirmed seats, unchanged), 21 skipped.
- **Outlook sync:** the 58 drafts already in Outlook are rewritten IN PLACE (`editor.js`: Drafts-list row click, body replaced, Outlook's own "Draft saved", record in `edited.jsonl`); the other 121 load as new drafts (`loader.js`, record in `loaded.jsonl`). The editor runs in a fixed 1400x900 iframe because a small or minimized window puts Outlook in single-pane mode, where an open draft hides the list. Outlook's CSP blocks fetching the queue from localhost, so queues are pasted with a count + character check.
- **Subjects changed** because the new body no longer asks a question, or the subject named something the evidence didn't back: Owen Engbretson, Christopher Gerne (both already in Outlook: subject still to change there), Edward Zychowicz, Robert Teeter, Beck Pierce, Stephen Liberatore, Jordan Rosenhouse (evidence shows three PGIM seats, not four), Reha Tutuncu, Michael Chizmar (CooperNeff not in evidence), Pavel Vaynshtok (Florham Park not in evidence), Mayank Saxena ("After the panel" implied he attended).
- **Lines that rest on thin evidence** (agent notes, in each `line_note`): read before sending, notably Matthew Raab (evidence is about his CEO; line now claims only that), Gareth Davies / Molly Kramer / Richard Zobkiw (FINRA dates only), Robert Torres (signature block only), Amy Reichard, Helene Sing (held), Kevin McPartland and Joseph Saluzzi (fetch-tool summaries).
- **Scorer gap, not a draft problem:** `os/career/outreach/cli.py` does not recognize "I'd love to get on the phone ... to hear more" as an ask and scores it "no ask detected". The phrasing is Kenneth's own.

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

## Waves 2-3 (145 new contacts), finished 2026-11-09 evening

- **Research done for all 18 batches** (batch 18's agent stalled when the laptop slept, after writing all 10 drafts; no batch-18 report).
- **Guessed addresses:** of ~118 pattern-only people, **0 could be verified first-party** (pages show no address, an obfuscated one, or only a generic/media inbox). Their drafts have a **blank To**; the guess is in each JSON's `guessed_address`. Find the address yourself (LinkedIn, a reply, a mutual) before sending; never send to a guess.
- **Held out of Outlook (seat not confirmed today):** Michael Burgio (Gabelli), Annie Seelaus (R. Seelaus), Devin Fitzgerald (no first-party match, common name), Helene Sing (only page places her at BNY Mellon, not JPMC), Matthew McNeilly (HSBC DCM, LinkedIn-only), Sang Han, Oscar Gaspar Alvaro Simon and Patricia Lopez Barrera (BBVA QIS; bbvacib.com blocks fetches), Julia Grugan (Santander registration ended 9/23).
- **Skipped on purpose:** Ivan Sirotkin (IB at Wells, not S&T), Anselmo Reyes and Jason Wong (AmeriVet sold to Mischler; not listed there), Edward Cerny (SHU Regent: Advancement or intro only), Patrick Gordon (you skipped him 10-16), Stephen Colantoni (speaks at SHU Real Estate Club; thank-you after, not a cold note), Cate Clancy and Joseph Bracco (nothing ties them to JPMC), Mark Janiak (Stillman mentor: go through the program), Shoaib Khan (public pension director: CRM says no cold note), Jennifer Jordan and Jody Parker (no current seat found).
- **Fixed by JARVIS:** Adam Dukoff's draft said you source M&A deals "at an internship now"; you confirmed 10-01 that Acquisition Network is past, so it now says "sourced ... this year". Julian Togelius: his own "terrible at math" line is now attributed to his post "Math and me", not put in the subject. A few subjects shortened and two flagged words replaced; every edit is logged in the draft's `jarvis_edits`.
- **CRM door blocks the agents recorded (drafted anyway; send in order):** NY Fed (7 people: one at a time), Santander (5), BBVA (several), PGIM (Gormally first), Lazard AM (Savastano/Ortner first), Roberts & Ryan (Gabe Russell first), Hovde (Coohill first), Noble (Gomes first), Gabelli (Makino), Craig-Hallum (Raab first), Palisade, First Manhattan, Royce, Belle Haven (Beneventine or Falcon Gimenez, not both), WisdomTree, STANY-sequenced names (behind Kimberly Unger), Comptroller's office (5). Several are also Hall Street Fund (pirate) asks: Cheryl Glory, Jamal Cummings, Juan Sebastian Agudelo; don't hit them twice.
- **Warm or special:** Chris Droussiotis (SHU professor, warm: office hours may beat email), Troy Prince (org inbox), Aidan Kelly (confirm the GSAM profile shows Seton Hall before sending; common name).

## Load status

- **36 confirmed in Drafts** (mailbox count matches `loaded.jsonl`), newest Kimberly Unger, 2026-11-09 18:51.
- **The laptop slept on battery overnight (Modern Standby until 08:35) and Outlook web signed out**, which stopped the loader. 151 passing drafts remain to load; the loader resumes from `loaded.jsonl` once Outlook is signed back in.

- **2026-11-10:** all 58 loaded drafts confirmed in Drafts before the restyle; in-place rewrite started 10:25 (`edited.jsonl`), then the 121 new ones load automatically.

## Files

`roster.json` (who and why), `batches/` (research input + per-batch reports), `drafts/<id>.json` (draft + evidence + score + `body_v1` + `line_note`), `gate.md` (gate result), `load-plan.json` / `queue.json` (what loads), `loaded.jsonl` (what is confirmed saved in Outlook), `edited.jsonl` (loaded drafts rewritten in place), `assemble.py` (+ `assemble.v1.py`), `chunk.py`, `restyle.py`, `restyle/` (line-writer brief, inputs, lines), `setline.py`, `fix.py`, `show.py`, `loader.js`, `editor.js`.
