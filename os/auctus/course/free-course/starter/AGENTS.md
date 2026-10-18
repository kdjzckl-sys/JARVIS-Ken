# Operations handbook

This file is the single source of truth for every AI tool in this folder. Claude Code, Codex and Gemini all read it. Keep it under 200 lines: every line is sent on every request.

Fill in each `<…>` line. Lesson 05 has the agent interview you to do it.

## The business

- Name: <business name>
- What we sell, in one sentence: <…>
- Who buys it: <…>
- Where we work: <…>
- Busiest days and hours: <…>

## Hard rules (never break these)

1. **Nothing gets sent.** Emails, texts, DMs, posts, invoices: write them as drafts in `drafts/`. A person sends them.
2. **No invented numbers.** Every figure you report must come from a file in `data/`. Name the file and the row or column. If the data isn't there, write "not in the data". Never estimate silently.
3. **Real customer data stays in `data/private/`.** Never copy it into `prompts/`, `reports/` or anything outside this folder.
4. **Never print, log or repeat a key, password or token.** Keys live in `.env`, which you never open or display.
5. **Ask before deleting or overwriting** anything outside `drafts/` and `reports/`.

## How we write

- Voice: <e.g. direct, short sentences, no exclamation marks, first names>
- Sign-off: <e.g. "– Dana">
- Never say: <words or phrases you hate>
- Replies to leads: under 120 words, one question, one next step with a specific day and time.

## Where things live

- `data/`: exports (CSV). `data/sample-*` are fake practice files. `data/private/` holds real exports and is gitignored.
- `drafts/`: anything meant for a human to review and send.
- `reports/`: numbers and summaries.
- `prompts/`: saved workflows. Run one with "Follow the instructions in prompts/<file>".
- `tools/`: small internal pages.

## Our numbers (baselines from lesson 04, update monthly)

| Task | Minutes per week today | Date measured |
|---|---|---|
| <task> | <n> | <date> |

## Price list

<Paste or link your current prices. Quote drafts in lesson 15 read this section. If a price isn't here, the draft says "price needed".>
