# Mobile capture drop

One file per note, dropped here by the iPhone (Working Copy + a Shortcut) and
pulled down by the watchdog every 5 min. **Never edit `inbox.md` from the phone**
— that file is touched by the box constantly and would merge-conflict. New files
here never conflict.

Convention:
- Filename: `YYYY-MM-DD-HHMM.md` (timestamp from the Shortcut; collisions are fine,
  Working Copy will suffix).
- Body: raw note text. No frontmatter required.

`inbox-processor` drains every `*.md` here (except this `README.md`) into the top
of `inbox.md` as inbox items, then deletes the drained file. From there it routes
like any other inbox entry.
