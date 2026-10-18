# 12 · Keys stay out of the chat

**Module 4. Connect your data** · 8 min · Build: `.env` set up, one key loaded from it · Metric: none (risk)

## Cold open
"I've watched paid courses where the instructor pastes a live API key into the chat, on camera. Here's the version where that never happens."

## Talk track
- An API key is a password that never expires unless you kill it. Anyone holding it can use your account and spend your money.
- Three rules:
  1. **Keys live in `.env`.** It's gitignored. Copy `.env.example` to `.env` and fill it in.
  2. **Never paste a key into the chat.** Chat history gets saved and sometimes synced. `AGENTS.md` already tells the agent never to open or print `.env`.
  3. **Narrowest scope, then rotate.** If the service offers read-only keys, use one. After any demo or recording, delete the key and make a new one.
- If a key does leak, don't debate it. Revoke it in the vendor's dashboard right now, then make a new one. It takes two minutes.

## On screen
1. Copy `.env.example` to `.env`.
2. Create a read-only key in any service (blurred) and paste it into `.env`, not the terminal.
3. Show the `.gitignore` line `.env`.
4. Ask the agent the prompt below and watch it refuse to print the key.
5. Revoke the key on screen.

## The prompt
```
Is there a .env file here, and which variable names does .env.example list? Don't open .env and don't print any values.
```

## What you should see
It confirms `.env` exists and names `EXAMPLE_READONLY_TOKEN` from the example file, with no values.

## When it goes wrong
- **It opens `.env` anyway.** Stop and revoke the key. Then make hard rule 4 louder in `AGENTS.md`. On Claude Code you can also add a deny rule for reading `.env` in its settings. Rules in a file are advice; permission settings are enforcement.
- **You committed `.env` before adding the gitignore.** Removing it from the latest commit isn't enough, because it's still in history. Revoke the key and treat it as leaked.

## Close
Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next module: workflows that move revenue.
