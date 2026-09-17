# Positioning — the honest number as the differentiator

**Draft. Nothing here is live.** Kenneth ratifies before any of it reaches the
site, a sequence or a call. The only price already public is the $2,500
Diagnostic, and it is not re-quoted upward.

---

## 1. The strategic bet

Every competitor in done-for-you AI ops sells a percentage up front. Sureflow
and the rotating peers spotter watches all do it; the category norm is a number
on the landing page with nothing underneath it.

**The bet is that refusing to do that is worth more than doing it.** Specifically:

- We publish a *method*, not a number.
- We say out loud that we will return a null result if the data supports one —
  and we can say it credibly because the engine did exactly that on our own
  pipeline and the write-up is in the repo.
- The first deliverable is a measurement the client keeps whether or not they
  buy the build.

This is the only move available to a firm with no case study, and it happens to
be the strongest one. `docs/outreach-sop.md` already frames the whole business
this way: *"No client list yet. So here's the machine."*

**Risk, stated:** a prospect comparing three vendors sees two numbers and a
method. Some will pick a number. Those are the ones who churn on the first
monthly report, and losing them at the top of the funnel is cheaper than losing
them at month four.

---

## 2. Site copy — draft block

For the Response time section. Register matched to the existing line
(*"Response time is the single largest controllable variable in close rate, and
yours lives in someone's inbox."*)

> ### We will not tell you a number before we've seen your data.
>
> Every firm selling cycle compression leads with a percentage. They cannot know
> it. They have not seen a single one of your timestamps.
>
> Here is what we do instead. You send a two-year export from your CRM. We fit a
> survival curve to your actual opportunities — including the ones still open,
> which is the part most reporting quietly drops, and the part that makes every
> published cycle time too fast. Then we measure one thing: the gap between your
> median at each stage and **your own best quarter** at that same stage.
>
> That gap is the number. Not a benchmark, not an industry average, not our last
> client. Time your operation has already proven it can hit, and then didn't hit
> on the other three quarters.
>
> Sometimes the gap is large. Sometimes it is 41%. Sometimes there isn't one and
> we tell you that and you stop wondering. One week, $2,500, credited against
> anything we build.
>
> **What we will never put in a contract:** days on market, appraisal
> turnaround, or title scheduling. Those clocks belong to the market, a lender
> and a settlement agent. Anyone who commits to them is selling you something
> they do not control.

**Note on "41%":** it is the validation figure, and it must be labelled as such
wherever it appears — it is the output of a seeded synthetic dataset, not a
client result. The sentence above is deliberately built so the number reads as
*an example of a possible answer*, not as a promise. If that nuance cannot
survive the page design, **cut the number and keep the sentence.**

---

## 3. The one-line version, by channel

| Where | Line |
|---|---|
| Cold call open | *"When a portal lead comes in at 9pm on a Saturday — what actually happens to it?"* |
| Cold email subject | `the week between signing and going live` |
| LinkedIn hook | *"Every vendor selling you a faster sales cycle quoted you a percentage before they saw a single timestamp. Here's what they'd have to measure to know."* |
| In person | *"I measure how long your deals actually take, against what your own best quarter already proves you can do. Then I remove that difference."* |

---

## 4. Objection handling

**"What kind of results do you get?"**
> "I've got one honest answer and you won't love it: no client results yet — this
> is new. What I do have is the measurement engine, and I'll walk you through it
> running on a generated dataset so you can see exactly what you'd get back. If
> you want a vendor with a case study, that's a completely fair thing to want."

Then walk the demo. `python gaas.py run --client demo-brokerage --adapter
synthetic --model re-listing`. It is banner-stamped SYNTHETIC in every artefact
and **it is never described as a client.**

**"Can you cut it in half?"**
> "Probably not, and I'd rather say that now than in month three. On the
> dataset I validated against, the honest answer came out at 41% and the tool
> refused the 50% target. Whether yours is bigger or smaller than that is
> genuinely a question about your data, not about my software."

**"Why is the diagnostic paid?"**
> "Because it's the work. A free audit is a sales call with a PDF at the end.
> This is a week of actually measuring your pipeline, you keep the output, and
> it comes off the build if you go ahead."

**"Our CRM data is a mess."**
> "That's most people. The question is narrower than it sounds — I need a date
> on each stage. I don't need the notes to be good."
>
> If it's genuinely unusable, end it. Do not sell a data-cleanup project as a
> diagnostic.

**"How do I know you won't just cherry-pick the numbers?"**
> "Three ways, and they're in the report before you ask. Cycle time is always
> printed next to the conversion rate, so you'd see it if I'd shortened the
> cycle by dropping hard deals. Deals still open count as at least their current
> age instead of disappearing. And the stage definitions get frozen on day one,
> because the easiest way to fake this is to quietly start counting voicemails
> as contact."

This is the strongest thing in the whole offer. **Lead with it if the prospect
is sophisticated.**

---

## 5. What still has to happen before any of this ships

- [ ] Kenneth ratifies the §2 copy, or cuts the 41%.
- [ ] Ultron's audit clears `clients/` handling before any real export lands.
- [ ] `bin/sop/presentations.json` carries the Diagnostic as a draft block only;
      it is not marked site-verbatim because it is not on the site yet.
- [ ] No product name in any external asset until trademark and domain clear.
