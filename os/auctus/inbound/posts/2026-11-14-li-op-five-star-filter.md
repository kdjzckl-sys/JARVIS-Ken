# LinkedIn (personal profile): "The 5-star filter"

DRAFT ONLY. Kenneth posts by hand from his personal profile. Nothing schedules or publishes.

- **Asset id:** `li-op-five-star-filter`
- **Post day:** Sat 2026-11-14. This is the fallback for calendar slot 17, which only runs as calculator results if there's data.
- **CTA:** free 20-min call
- **Audience:** local service owners being sold review tools
- **Headline changed from the staged "The 5-star filter is illegal".** That overclaims. Here is what the primary sources actually say:
  - **Google, verified.** The Maps user-generated content policy, "Prohibited & restricted content", lists businesses that "Discourage or prohibit negative reviews, or selectively solicit positive reviews from customers". Source: https://support.google.com/contributionpolicy/answer/7400114, read 2026-10-16 through r.jina.ai because Google's page doesn't render to a fetcher.
  - **FTC Endorsement Guides, 16 CFR 255.2(d), verified.** Advertisers "should not take actions that have the effect of distorting or otherwise misrepresenting what consumers think of their products", and that covers procuring and suppressing reviews. These are **guides** (how the FTC reads Section 5), not a rule with its own penalty. Read on the eCFR API, 2026-10-16.
  - **FTC Consumer Reviews Rule, 16 CFR 465.7(b), verified.** It bars misrepresenting that the reviews shown on a business's own review pages are most or all of them while it suppresses reviews by rating. It covers the business's **own** site or platform, not Google. §465.4 separately bars incentives conditioned on a particular sentiment. Read on the eCFR API, 2026-10-16.
  - So the post says the practice **breaks Google's rules** and is the kind of distortion the FTC calls deceptive. It does **not** say "illegal".

### POST (paste this)

If someone sells you a review tool, ask what happens to the unhappy customers.

A common setup texts every customer a question first, how did we do, and only sends your Google link to people who answer with four or five stars. Anyone who answers lower gets a private form instead.

Google's own policy names this exact move. Businesses may not "selectively solicit positive reviews from customers", and reviews that break the policy can be removed.

On the federal side, FTC guidance on reviews tells businesses not to take steps that distort what customers actually think. Deciding who gets the link is one of those steps.

Fixing it is boring. Send everyone the same link with the same words, then answer the bad reviews in public, quickly, like a person would.

A 4.6 with real replies reads better than a 5.0 nobody believes.

If you want to know what your setup does today, I do free 20-minute calls. Link in the comments.

### FIRST COMMENT (post immediately, then pin)

Google's policy (see "Prohibited & restricted content"): https://support.google.com/contributionpolicy/answer/7400114

Free 20-minute call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-op-five-star-filter

### LOG RIGHT AFTER POSTING (one command; the post is pre-queued in os/auctus/inbound/queue.jsonl)

```
python os/auctus/inbound/inbound.py posted li-op-five-star-filter
```
