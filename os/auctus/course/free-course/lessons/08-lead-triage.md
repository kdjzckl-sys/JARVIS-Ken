# 08 · Triage leads into drafts

**Module 3. First workflow** · 12 min · Build: `drafts/leads-YYYY-MM-DD.md` · Metric: R, minutes from export to reviewed replies

## Cold open
"Twelve leads came in this week. Two have been sitting for over a day with nobody touching them. One is a property manager with twelve units. Let's find that out in under a minute, and have every reply drafted and waiting for you."

## Talk track
- The workflow reads the lead export and does four things per lead:
  - gives it a priority (A, B or C);
  - explains why, quoting the lead's own words;
  - drafts a reply in your voice;
  - marks anything you have to fill in.
- It writes everything to one file in `drafts/`. You read it, fix it and send it yourself.
- Why not let it send? Because the day it confidently quotes a price you don't charge, you want that to be a draft you caught, not an email a customer has.
- Time yourself the old way first, from opening the export to having every reply ready. Write that number down. Then time this.

## On screen
1. Open `data/sample-leads.csv` and point at L-004 and L-012: no first touch at all.
2. Run the prompt in your tool.
3. Open the draft file and read the A leads out loud.
4. Fix one draft live: fill a [bracket], change a word, then "send" it from your own email (on screen, to yourself).

| | Claude Code | Codex | Gemini |
|---|---|---|---|
| Run | in a session: the prompt below | `codex` session or `codex exec "<prompt>"` | `gemini` / `agy` session |
| Approves writing the file | it asks; say yes | it may ask depending on its sandbox setting | it asks; say yes |

## The prompt
```
Follow the instructions in prompts/lead-triage.md
```

## What you should see
- The first line says it used the sample file.
- A count by priority.
- The untouched-for-24-hours list first; on the sample that's L-004 and L-012, depending on today's date.
- Then the drafts. L-008 has no email, so it gets a phone script instead.

## When it goes wrong
- **A draft promises a price or a time slot.** That's hard rule 2 failing. Add your price list to `AGENTS.md`, or tell it "prices go in [brackets]".
- **The drafts all sound the same.** Your "How we write" section is thin. Paste two real replies you're proud of into it as examples.
- **It edits the CSV.** Restore it and add "Do not modify anything in data/" to the prompt file.

## Close
Write down your before and after minutes. That's your first real number. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: running this with one command, no chat.
