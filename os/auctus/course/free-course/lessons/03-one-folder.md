# 03 · One folder for your operations

**Module 1. Set up once** · 6 min · Build: starter folder in place · Metric: none

## Cold open
"A chat window forgets you every time you close it. A folder doesn't. Everything in this course lives in one folder you own."

## Talk track
- The agent works where you start it, so we give it a home. Inside the starter folder:
  - Your handbook, `AGENTS.md`. All three tools read it, and we fill it in next module.
  - Exports go in `data/`. The `sample-` files are fake, so you can practice without touching real customers.
  - Real exports go one level down, in `data/private/`. Git ignores that folder, so it never gets shared by accident.
  - Anything a human sends sits in `drafts/` first. Nothing in this course sends for you.
  - Numbers land in `reports/`, saved workflows in `prompts/`, and the small pages we build later in `tools/`.
- Why bother with folders? Because next month you'll want to run the same thing again, and the instructions, the data and the output need to be in the same place every time.

## On screen
1. Download the starter folder (link under the video) and unzip it to `Documents/operations`.
2. Show the tree.
3. Create `data/private/` by hand.
4. Start your tool in the folder and ask the prompt below.

## The prompt
```
List the folders here and tell me, in one line each, what AGENTS.md says goes in them.
```

## What you should see
Each folder named with a one-line purpose that matches the "Where things live" section of `AGENTS.md`. If the tool says it has no instructions, that's what lesson 06 fixes. Note it and keep going.

## When it goes wrong
- **It starts creating files you didn't ask for.** Say "stop, don't create anything", then check the folder. Lesson 05 adds the rule that prevents this.
- **The `.gitignore` and `.env.example` files seem to be missing.** Files starting with a dot are hidden. On Windows, turn on "Hidden items" in File Explorer's View menu.

## Close
Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: writing your day down as steps.
