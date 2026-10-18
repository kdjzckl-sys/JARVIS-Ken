# One-page internal board

Build `tools/board.html`: one self-contained HTML file with no server, no build step and no external scripts, that opens by double-clicking.

- It has a button to pick a CSV from my computer (for practice, `data/sample-leads.csv` or `data/sample-quotes.csv`). The file is read in the browser only. Nothing is uploaded.
- It shows the rows as cards in columns by `status`.
- There is a text filter at the top that matches any field.
- Each column shows a count and, if an `amount_usd` column exists, a dollar total.
- There is an "Export" button that downloads the filtered rows as CSV.
- Plain, readable styling. It works on a laptop and a phone screen.

When done:
1. Tell me how to open it.
2. List anything you weren't able to do.
3. Confirm it makes no network requests by listing every URL that appears in the file. The answer should be none.
