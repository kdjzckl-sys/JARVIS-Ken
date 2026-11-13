# Live site: call-hours copy diff (PROPOSED, not applied)

Repo: `C:\Users\lionelke\Downloads\Auctus Website New`, branch `main`, file `index.html`. Pushing is publishing, so this waits for Kenneth's yes.

The new hours come from Calendly, which Kenneth changed on 2026-11-12: Mon-Fri 12-5pm and Sat 3-5pm ET, 12h minimum notice. The same Fri/Sat text is also on `feat/book-landing`, `feat/grey-blue-landing` and `feat/landing-at-root`. Those only matter if one of them gets merged.

| Line | Now | Proposed |
|---|---|---|
| 17 (og) and 25 (twitter) | `A free 20-minute call, Fridays and Saturdays.` | `A free 20-minute call, weekday afternoons or Saturdays.` |
| 113 (JSON-LD Offer) | `A 20-minute call on a Friday or Saturday to find the one place...` | `A 20-minute call, any weekday afternoon or Saturday, to find the one place...` |
| 145 (JSON-LD FAQ) and 803 (FAQ copy) | `Calls run on Fridays and Saturdays. Book at least 12 hours ahead.` | `Calls run Monday to Friday from noon to 5pm and Saturday from 3 to 5pm Eastern. Book at least 12 hours ahead.` |
| 649 (`.terms`) | `20 minutes, Fridays and Saturdays` | `20 minutes, weekday afternoons and Saturdays` |
| 727 (booking copy) | `Choose a Friday or Saturday slot. Book at least 12 hours ahead.` | `Choose a weekday afternoon or Saturday slot. Book at least 12 hours ahead.` |
| 731 (`Days` dd) | `<dd>Fridays and Saturdays</dd>` | `<dd>Mon–Fri 12–5pm, Sat 3–5pm ET</dd>` |
| 744 (slot facade) | `<h3>Friday</h3>` Morning / Midday / Afternoon | `<h3>Mon–Fri</h3><ul><li>12–1pm</li><li>1–3pm</li><li>3–5pm</li></ul>` |
| 745 (slot facade) | `<h3>Saturday</h3>` Morning / Midday / Afternoon | `<h3>Saturday</h3><ul><li>3–5pm</li></ul>` |

Lines 744-745 matter most: today the site offers Saturday morning and midday, which can't be booked, and it never shows Mon-Thu.

**Unknown:** whether `main` is exactly what's deployed (ANVIL didn't check). On Kenneth's yes, the steps are: apply on `main`, eyeball the page locally, then deploy the way the site normally ships.
