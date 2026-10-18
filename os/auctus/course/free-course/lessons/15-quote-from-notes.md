# 15 · From call notes to a quote draft

**Module 5. Revenue workflows** · 10 min · Build: `drafts/quote-<client>.md` · Metric: R, hours from call to quote sent

## Cold open
"The customer asked for pricing by Friday. Here's how it goes out the same afternoon, built only from what they told you and what you actually charge."

## Talk track
- Input: your rough call notes and the price list in `AGENTS.md`. Output: a quote draft plus a short cover email.
- The rule that makes this safe: any item without a price in your list gets [PRICE NEEDED]. The agent never estimates a price. If it did, you'd be quoting numbers you never set.
- At the end it lists every sentence it can't trace back to the notes or the price list, and fixes them. Watch that step closely. Skip it and you're back to quoting what a model guessed.
- Things the notes call uncertain (in the sample, an old grease trap that needs a site visit) go under "needs a site visit", not into the price.

## On screen
1. Open `data/sample-call-notes.md`.
2. Put three practice prices in `AGENTS.md`, labeled as practice.
3. Run the prompt.
4. Read the quote. Point at [PRICE NEEDED] for the on-call hours if you didn't set that price.
5. Point at the "unsupported sentences" list.

## The prompt
```
Follow the instructions in prompts/quote-from-notes.md for data/sample-call-notes.md
```

## What you should see
A clean draft. Riverside's replacement is in "needs a site visit". Terms say net 30 and a November start, because the notes say so.

## When it goes wrong
- **It quotes a number for something not in your price list.** Delete it, add "never estimate prices" to the prompt, and run it again.
- **The scope includes something the customer didn't ask for.** That's an upsell the model invented. Cut it. If you want to offer it, add it yourself.
- **Your quotes need a template or letterhead.** Keep this as the content step and paste it into your template. Formatting is the easy part.

## Close
Track call-to-quote hours for the next five quotes. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next module: the Friday page.
