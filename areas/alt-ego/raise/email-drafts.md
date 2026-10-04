# Alt. Ego cold outreach drafts

Drafted 2026-10-03 by bugatti. **Nothing here has been sent and no Gmail drafts exist.** Kenneth sends by hand.

Two checks before any of this goes out:

1. **The Brotherhood sentence has to match the build.** The master email describes Brotherhood using Kenneth's July spec: invite-only houses, an Inner Circle of friends, progress visible to people who know you. If peer confirmation of commitments isn't shipped in the beta, don't say "confirm". The draft uses "see whether you followed through" so it stays true either way. Re-read it against the live app.
2. **`{{traction}}` stays empty until week-1 numbers exist.** The beta opens Mon 2026-10-05. The fund wave sends after Mon 10-12, once there are 7 days of data. Program applications (speedrun, YC, PearX, DRF, Z Fellows) can go earlier with variant A.

---

## Master email (78 words with signature, before slots; about 120 filled with variant B and one personalization line. Trim the personalization if it runs over.)

**Subject:** Alt. Ego: {{subject_hook}}

> Hi {{first_name}},
>
> I'm Kenneth, a math-finance student at Seton Hall building Alt. Ego.
>
> Self-improvement apps are solo: a journal, a coach, a streak nobody sees. Alt. Ego shows you who you are (Astra), turns it into a daily plan (Higher-Self), and puts you in an invite-only house of friends who see whether you followed through (Brotherhood).
>
> {{traction}}
>
> {{personalization}}
>
> I built it myself and I'm raising {{round_and_size}}. Can I send a two-minute demo?
>
> Kenneth Lionel
> Alt. Ego: Chasing Greatness · {{demo_link}}

**Subject hook options:** "student-built, {{N}} users in week one" (only if N is real) / "self-improvement, but your friends can see it" / "{{D7}}% D7 on a friends beta".

### `{{traction}}` variants

**A. Before numbers exist (program applications only, never the fund wave):**
> We opened a friends beta on October 5. I'll have week-one activation and D7 retention on {{date}} and will send them either way.

**B. After week one (fund wave):**
> Week one, friends-only beta: {{N}} signups, {{activation_pct}}% finished Astra, {{D7}}% D7, {{houses}} houses formed.

**C. If the numbers are weak, send them anyway:**
> Week one: {{N}} signups and {{D7}}% D7. That's lower than I want. The drop-off is at {{step}}, and I'm shipping {{fix}} this week.

Rules for this slot: only numbers you can export from the database. Use no "users" claim that counts invites rather than signups, and no percentages on a base under 20 unless you show the base ("6 of 11"). An investor who later finds an inflated number drops you, and their partners hear about it.

---

## Personalization lines (tier A)

Each line rests on the `thesis_fit_evidence` column of `vc-targets.csv`. Paste it into `{{personalization}}`.

| Target | Line |
|---|---|
| a16z speedrun | You backed Momo as a self-care companion that lives with you. Alt. Ego takes the same daily loop and adds the friends who'll notice if you skip it. |
| Y Combinator | Status showed people want a gamified identity online. Alt. Ego is the version tied to what you actually did offline. |
| PearX | This year Pear backed Kindroid and two Yale students building Series. I'm a student founder in the same lane, building the self-improvement version. |
| Dorm Room Fund | DRF backed Cadoo, where people put money behind a fitness goal and the app checks it. Brotherhood applies that idea to the whole person, with your friends doing the checking. |
| Z Fellows | Cory backed Friend early. My bet is that the companion that wins pushes you back toward real people, and that's what Brotherhood does. |
| Contrary | You backed Hallow, which proved people will turn a daily practice tied to who they are into a habit. Alt. Ego does the same for people whose identity isn't one tradition. |
| LAUNCH | You backed Fitbod. Alt. Ego builds a plan that covers more than the workout, and your friends can see whether you did it. |
| Founders, Inc. | You backed Joon, a game that gets kids to do real-life tasks. Alt. Ego runs that loop for 18 to 24 year olds, with friends in the role parents play in Joon. |
| Bain Capital Ventures | Your Tomo post called the one-to-one relationship the moat. I'm betting on the group: Tomo is one-to-one, and Brotherhood is your friends holding you to it. |
| USV | You were in Status, a network where the status is made up. Brotherhood is a network where status comes from what you actually did. |
| Khosla Ventures | Tolan proved people will pay for an AI that knows them. Alt. Ego uses what it learns about you to push you toward people. |
| Slow Ventures | Clubhouse and Hinge were both bets that small rooms beat big feeds. Brotherhood is a small room for people trying to get better. |
| Banana Capital | You were early in BeReal and Bee. Alt. Ego sits between them: a profile built from what you actually do, shown only to people who know you. |
| Weekend Fund | You backed Function Health, which turned knowing yourself into something people pay for. Astra does that for personality and drive. |
| Forerunner | Glossier made the community the product. Brotherhood does that for people trying to become someone. |
| Founder Collective | WHOOP and Levels both bet that people pay to measure themselves. Alt. Ego measures the part they can't: who you are and whether you're living like it. |
| Inspired Capital | You backed Saturn for students. Alt. Ego starts on campus too, and I'm building it from inside one. |
| Uncork | Hallow showed that a daily practice tied to identity can become a habit and a business. Alt. Ego is that practice for people who don't share one tradition. |
| Notation | You backed Chill Pill for Gen Z peer support. Brotherhood is peer accountability for the same generation, built around goals rather than crises. |
| Courtside | You backed Future for coaching plus accountability. I train five days a week, and Alt. Ego takes that model beyond the gym. |
| Torch Capital | Your site says you back AI that changes how consumers operate. Alt. Ego changes how someone operates day to day, and their friends keep them honest. |

Check before sending:

- **Inspired:** confirm hello@inspiredcapital.com and hello@inspired.com before you pick one. Both appear on their site.
- **Banana:** the address comes from Turner's own instruction ("my first name @ this domain"), not from a mailto on the page.
- **Khosla and USV:** these are general inboxes. Expect a low reply rate. Rabois on X is the second path.

---

## Follow-up sequence

Send each follow-up as a reply in the same thread so the first email stays visible. Add one new fact each time. "Just bumping this" doesn't count.

**Follow-up 1 (day 6 or 7 after the first send):**

> {{first_name}}, one update since I wrote: {{new_fact}}. Two-minute demo is here if useful: {{demo_link}}.
>
> Kenneth

`{{new_fact}}` should be one number that moved, like D14 retention, houses formed, or invites per active user. If nothing moved, wait for something that did.

**Follow-up 2 (day 14, last one):**

> {{first_name}}, last note from me on this round. {{latest_metric}}. If it's not a fit, a one-line no helps me a lot, and if you know someone who backs {{category}} at this stage, I'd take the intro.
>
> Kenneth

Stop after follow-up 2. If they write back later, start again then.
