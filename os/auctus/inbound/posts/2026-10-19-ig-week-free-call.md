# Instagram @auctussystemsandops: week of 2026-10-19 (bio link + three reels)

DRAFT ONLY. Kenneth posts every reel by hand. Nothing schedules or publishes.

- **Asset id:** `ig-bio-free-call-w43` (the bio link; each reel keeps its own `/posted` id from os/auctus/content/2026-10-09-reel-shortlist.md)
- **Budget:** 15 minutes a day, no more. Instagram has 12 Auctus posts on record and 0 replies (os/auctus/inbound, 10-06). Expect no bookings from it this week. It runs because the reels are already rendered and licence-clean, and an empty feed hurts anyone who checks the handle after a call invite.
- **CTA:** free 20-min call, link in bio.

### BIO (set Monday morning, before the first reel)

Name field: Auctus Systems & Ops

Bio:
> Software that does the work, run by the person who built it.
> Owner-run businesses, any industry. NY · NJ · CT first.
> Free 20-min calls on Fridays and Saturdays ↓

Link: https://auctussystemsops.com/?utm_source=instagram&utm_medium=bio&utm_campaign=ig-bio-free-call-w43

(Kenneth 10-18: the bio link goes to the NEW site, replacing the old link. Set it only AFTER the site branch is pushed, or it shows the old page. The homepage passes the UTM through to its booking button, so bookings from the bio stay attributed to `ig-bio-free-call-w43`. Instagram's API can't edit a bio, so this is a manual change in the app: Edit profile → Links.)

No price. Not "automation agency". Not "websites".

### THE THREE REELS (from the 10-09 shortlist, already re-rendered on FLUX)

| Day | Reel | Upload from | Caption file |
|---|---|---|---|
| Mon 10-19 | #3 "Your radon test cleared. The invoice didn't." | `os/auctus/content/reels/renders/auctus-your-radon-test-cleared-the-invoice-acd899/reel.mp4` | `os/auctus/content/reels/03-radongap.md` |
| Wed 10-21 | #4 "Your survey wrapped. Billing is still guessing." | `os/auctus/content/reels/renders/auctus-your-survey-wrapped-billing-is-still-d83857/reel.mp4` | `os/auctus/content/reels/04-surveylog.md` |
| Thu 10-22 | #6 "Your shoot wrapped. The invoice never shipped." | `os/auctus/content/reels/renders/auctus-your-shoot-wrapped-the-invoice-never-f76ea8/reel.mp4` | `os/auctus/content/reels/06-shootgap.md` |

**Two changes when pasting each caption:**
1. Swap the hashtag `#opsautomation` for `#smallbusinessowner`. The positioning rule is never "automation" as the label.
2. Add one line above the hashtags: `Free 20-minute calls this Friday and Saturday. Link in bio.`

**The keyword outro problem (unchanged from 10-09):** each reel's outro promises "the trigger, the match rule, and the agent that runs it" to commenters. None of that exists. Anyone who comments the keyword gets this reply instead (Kenneth, by hand, a DM):

> Thanks for the comment. I haven't packaged that one as a download yet. Here's the one-page version of where I'd start: https://auctussystemsops.com/tuesday-test?utm_source=instagram&utm_medium=dm&utm_campaign=course-tuesday-test. If you'd rather look at your own billing with me, I have free 20-minute calls this Friday and Saturday, and the booking link is on that page.

### LOG

After setting the bio:
```
python os/auctus/inbound/inbound.py posted ig-bio-free-call-w43
```
After each reel (from the shortlist file):
```
/posted auctus --id <reel-id> --draft os/auctus/content/reels/<NN-keyword>.md --platform instagram
```
