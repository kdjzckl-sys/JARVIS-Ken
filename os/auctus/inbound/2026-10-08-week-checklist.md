# Auctus marketing, week of 10-08 (Kenneth's checklist)

You post every one by hand from your personal LinkedIn. Each post's text and first comment are in `areas/content/auctus/drafts/2026-10-06-li-personal-bottleneck-01-06.md`. Paste the post, paste the first comment and pin it, then run the one command.

| Day | Post | CTA | Right after posting |
|---|---|---|---|
| Thu 10-08 | 01 The 46% | read issue | `python os/auctus/inbound/inbound.py posted li-bottleneck-01-the-46-percent` |
| Sat 10-10 | 02 The 179 | free call | `python os/auctus/inbound/inbound.py posted li-bottleneck-02-the-179` |
| Tue 10-13 | 03 The Filing Clock | read issue | `python os/auctus/inbound/inbound.py posted li-bottleneck-03-the-filing-clock` |
| Thu 10-15 | 04 The FARE Act Year | DM "WEEKS" | `python os/auctus/inbound/inbound.py posted li-bottleneck-04-the-fare-act-year` |

- Missed 01 tonight? Post it Fri 10-09 and run the command that day with no date. Logging a day late? Add `--date YYYY-MM-DD`.
- Before 04: open streeteasy.com/blog/fare-act-six-months-market-impacts in your browser and check whether $5,454 is still StreetEasy's figure or $5,862 has replaced it. The fleet can't reach the page (Cloudflare).
- When anyone DMs, comments with intent, or books, ask "what made you reach out?", then: `python os/auctus/inbound/inbound.py log --channel linkedin-personal --firm "<firm>" --asset <post id> --how "<their words>"`
- To see what's pending at any point: `python os/auctus/inbound/inbound.py queued`

## Open calls already on your list

1. **Site patch. Apply before Tue 10-13, 7am.** ship-tuesday pushes the newsletter that morning, and after that the patch may need regenerating. It's 4 git commands, then Vercel → Analytics → Enable. Checked 10-08: it applies cleanly to site HEAD f73f1e2 (20 files). Steps: `os/auctus/inbound/site-patch/README.md`.
2. **NYAMB, $250, Tue 10-27.** Send `os/auctus/inbound/rooms/nyamb-email.txt` (it confirms a non-licensed consultant can buy the affiliate ticket), then register. If you go, post 07 becomes "I'll be at NYAMB" on Thu 10-22.
3. **MBANJ membership, $35.11.** Join this week if you want the 10-14 2pm webinar.
4. **Headline (the A/B/C).** OUTCRY's final, the school-first version, is in `os/auctus/inbound/2026-10-07-linkedin-profile-draft.md`. Paste it by hand while the posts are sending people to your profile, or overrule it.
5. **Free-call decision: FILED** (`decisions/2026-10-07-auctus-free-call-and-reminders.md`). Still yours from its rollout: create the Calendly "Where AI fits: 20 min" event with the 3 required questions, and rotate the token (`os/auctus/inbound/market/2026-10-07-free-call-rollout.md`). Then TORQUE swaps one line in `bin/auctus/booking.py`.
6. **Issues 12 and 13 are staged** in `bin/newsletter/staging/`. Approve, edit or swap by 10-27. Nothing goes into ISSUES until you say so.
