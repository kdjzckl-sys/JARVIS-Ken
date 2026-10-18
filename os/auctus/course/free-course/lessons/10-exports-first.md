# 10 · Exports before integrations

**Module 4. Connect your data** · 6 min · Build: three real exports in `data/private/` · Metric: none

## Cold open
"Everyone wants the agent plugged straight into their CRM on day one. Don't. Week one, you export a CSV. It's boring, it can't break your CRM, and it tells you whether the workflow is worth connecting at all."

## Talk track
- Almost every tool a small business uses can export: CRM leads, invoices, quotes, card transactions, bookings. Find the "Export" or "Download CSV" button.
- An export is read-only by nature. The agent can't change your CRM through a file sitting in a folder.
- `data/private/` is gitignored, so real exports stay on your machine and out of anything you share.
- Name them so the prompts find them: `leads-2026-10-16.csv`, `quotes-…`, `spend-…`. The prompt files look for the newest file starting with that word.
- Connect a live system only after a workflow has run on exports for a few weeks and you know you'll keep it. That's lesson 11.

## On screen
1. Export leads from a CRM. Show the menu path generically and blur everything.
2. Save it into `data/private/` with the naming pattern.
3. Run the lead triage again. Line 1 should now say it used your file, not the sample.

## The prompt
```
List the files in data/private/ and, for each CSV, its column names and row count. Don't show any row contents.
```

## What you should see
Column names and counts only. If your column names differ from the sample's (`received_at`, `first_touch_at`…), note them. Lesson 13's prompt needs to know.

## When it goes wrong
- **It prints customer rows on screen while you're recording.** Stop recording. The prompt says not to, so add "never print row contents" to `AGENTS.md`.
- **Columns don't match the prompts.** Edit the prompt file to use your column names. Don't rename columns in the export: next week's export will have the original names again.

## Close
Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: MCP, in plain English.
