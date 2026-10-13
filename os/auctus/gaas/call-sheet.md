# The Cycle Diagnostic — call sheet

One page. Four questions, in order. Any "no" below a line ends the call politely
and you move on — the whole point of a cheap qualifier is that you use it.

Pairs with the **Response time** presentation (`bin/sop/presentations.json`),
whose `opens_with` is already question 3. Do not open with AI. Open with the
Saturday night question and let them answer it.

---

## Q1. "What's in your CRM the day a lead comes in — and can you export it with dates?"

**Looking for:** timestamped stage history. That is the raw material; without it
there is no diagnostic and nothing to sell.

| Answer | Read | Do |
|---|---|---|
| "We use [Follow Up Boss / kvCORE / Sierra / BoomTown / Lofty], yes" | Green | Ask for a 24-month export. Scope the week. |
| "It's in the CRM but nobody updates it" | Amber | Ask when the last five leads were logged. If they can't say, treat as red. |
| "Spreadsheet" / "in my head" / "on the whiteboard" | **Red — end it** | No timestamps, no curve. Say so plainly: "Then I'd be guessing, and you'd be paying me to guess." |

**Do not** offer to build them a CRM. That is a different engagement, it is not
this one, and taking it turns a measurable product into an implementation
project with no proof at the end.

**What "can you export it" is actually buying you.** The export decides whether
there is an engagement, and you find out in about ten seconds:
`python intake.py --client <id> --file export.csv --dry-run`. It reads their
column names and their values, maps the stages, and either returns USABLE or
tells you exactly what is missing. Two things to carry off it and into the next
call:

- **A `CONTESTED` line is a question for them, not a decision for you.** It
  means two columns could be the same stage — usually a first-touch date and a
  recency date. Ask which one their agents actually fill in. Getting this wrong
  produces a report that is internally consistent and measures nothing.
- **A `REFUSE` ends it the same day.** No entry date, under ~40 opportunities,
  under two quarters of history, or no lost/archived date anywhere. Tell them
  the specific missing field and offer to re-run if they can re-export with it.
  A refusal on day one is a returned deposit; the same refusal in week two is a
  refund and a reference you will never get.

---

## Q2. "Roughly how many opportunities did you open last year?"

**Looking for:** ~100+. Below that the survival curve has nothing to fit and the
Diagnostic honestly returns NO BASELINE.

| Answer | Read | Do |
|---|---|---|
| 100+ | Green | Continue. |
| 40–100 | Amber | Continue, and say now that the result may come back "not enough data." Do not discover that for them in week two. |
| Under ~40, or a solo agent | **Red — end it** | "You don't have a cycle problem, you have a volume problem, and I'd be selling you the wrong thing." |

This is the question the volume gate cannot answer from the outside. **433 of
488 real-estate records in the book carry no size signal at all** — 89%. Only
three records in the entire store mention a transaction count. So this question
is doing real work; it is not a formality.

---

## Q3. "When a portal lead comes in at 9pm on a Saturday, what happens?"

**Looking for:** the word "Monday." This is the whole thesis compressed into one
question and the answer is almost always Monday.

Let them answer. Say nothing for a beat. Then: *"So the lead that was hottest
when it arrived is the one that waits longest."* Do not name a product yet.

| Answer | Read |
|---|---|
| "Monday" / "whoever's on floor duty sees it eventually" | The thesis is live. This is your engagement. |
| "It auto-texts them in under a minute and books" | They already solved the front of the cycle. **Pivot to Q4** — the launch lag is usually still there. |
| "We don't get portal leads" | Different business. Probably referral-only and probably too small. Check Q2 again. |

---

## Q4. "Between a seller signing and the listing going live — how many days?"

**Looking for:** a number bigger than they are comfortable saying out loud.

This is the most embarrassing dwell in the business because **nothing is waiting
on a counterparty.** No lender, no appraiser, no buyer. It is photo scheduling,
listing copy and MLS entry, and it routinely takes a week. On the validation
dataset it is the single largest removable block in the acquisition window.

| Answer | Read |
|---|---|
| "Five days, a week, sometimes more" | You have the engagement. This is the one they'll agree is indefensible. |
| "Next day, always" | Rare and genuine. Compliment it, then go back to Q3 — one of the two is always loose. |

---

## Closing the Diagnostic

> "Send me a 24-month export out of your CRM. One week, $2,499 fixed, credited
> against anything we build. You get your actual cycle time measured off your
> own deals, a stage-by-stage breakdown of where the days sit, and the number of
> those days your own best quarter proves are removable. If the answer is that
> there isn't much there, I'll tell you that and you'll have paid $2,499 to stop
> wondering."

**The last clause is the sale.** Everyone else in this category promises a
percentage before they've seen a timestamp. Offering the null result out loud is
the differentiator and it costs nothing, because the engine genuinely returns it
— it returned exactly that on Auctus's own pipeline.

## Two things never to say

1. **Any percentage before the export.** Not "usually 40–50%", not "firms like
   yours typically." You do not know and they will find out you did not know.
2. **A product name.** Do not say "Tempo." Trademark and domain are unverified
   and the mechanism sells fine unnamed — it is "the Cycle Diagnostic," which is
   a description, not a brand.
