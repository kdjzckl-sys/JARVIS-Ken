# 18 · Build or buy

**Module 7. Ship one small internal tool** · 8 min · Build: `reports/build-or-buy.md` · Metric: C

## Cold open
"You'll hear people say AI killed software, so you should rebuild everything you pay for. Some of what you pay for is a form on top of a spreadsheet, and you can replace it. Some of it holds your payments and your customers' logins, and you shouldn't touch it. Here's how to tell which is which."

## Talk track
- Five questions per tool:
  - what you actually use;
  - how many people use it, and how often;
  - whether it holds money, legal records or logins;
  - whether it has to run when your laptop is off;
  - what it costs.
- **Keep** anything that handles payments, signatures, compliance or customer logins. Rebuilding those means you own the security and the backups, and that's a job, not an afternoon.
- **Replace candidate** only when it's mostly a table or a form over data you already export, used by a few people, works fine offline, and costs more than an hour of your time a month.
- **Downgrade** is often the real answer: fewer seats, a lower tier, annual billing.
- This step only produces verdicts. Lesson 19 builds the one replace candidate, if you have one.

## On screen
1. Open last lesson's spend audit.
2. Run the prompt and answer the questions for three tools: one obvious keep (accounting), one downgrade (extra seats), one replace candidate (a simple job-tracking board).
3. Read the three verdicts.

## The prompt
```
Follow the instructions in prompts/build-or-buy.md for: <tool 1>, <tool 2>, <tool 3>
```

## What you should see
Three verdicts with one line of reasoning each. Most people get more downgrades than replacements, and that's fine. A downgrade is money too.

## When it goes wrong
- **It says REPLACE for your accounting software.** Point at question 3. The rule says keep.
- **You want to replace something customers log into.** That's not a one-page internal tool. Leave it, or get someone to build it properly with security review.

## Close
Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: building the one page.
