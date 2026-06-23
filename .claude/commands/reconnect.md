---
description: Run a who-went-quiet sweep across the network CRM — Extro surfaces overdue contacts by cadence and drafts re-engagement messages Kenneth sends.
---

# /reconnect [network]

Find who's gone quiet before the thread dies. Extro reads the relationship CRM, ranks contacts by how overdue they are against each network's cadence, and drafts a re-engagement message per overdue person in Kenneth's voice. Optional arg scopes to one network (recruiting | auctus | alt-ego | college). Kenneth sends every message himself — this never automates LinkedIn.

## Read
- `compass.md` and `memory.md` for current priorities (which network is hot this quarter).
- Today's daily note in `journal/daily/YYYY-MM-DD.md` for anything in-flight.
- `areas/network/state.md` and `areas/network/extro/state.md` (Extro's run log + CRM state).
- The CRM contact files under `areas/network/` — that's the source of truth for last-touch dates and cadence.

## Steps
1. Load the CRM. If it's empty or has no real contacts, STOP the sweep and say so plainly — do not invent names. Point Kenneth to seed it (export LinkedIn Connections CSV → 8–12 real names with network tag + last-touch date), then offer to continue once seeded.
2. If scoped to one network via arg, filter to it. Otherwise sweep all four.
3. For each contact, compute days-since-last-touch and compare to that network's max cadence: recruiting 4–8 wks (don't burn them), Auctus 2–12 wks, Alt.Ego long/genuine, college weekly-to-quarterly. Flag anyone past their interval as overdue.
4. Dispatch **extro** in CRM + draft mode with the overdue list. Have it return, per person: name, network, days overdue, the real hook for re-contact (last conversation thread, a specific reason now), and one send-ready draft matched to that network's voice.
5. Present overdue contacts ranked by days-overdue × network priority (from compass). For each, show the draft inline.
6. After Kenneth sends, update last-touch dates in the CRM files. Do not pre-mark anything as sent.

## Rules
- Extro returns inline drafts in CRM/draft mode — no wiki brief expected for a routine sweep; don't go looking for a file.
- Never fabricate a contact, a last-touch date, or a shared history. Empty CRM = empty output + a seed nudge.
- Never write a cold message that fakes warmth. If there's no real prior connection, lead with a sharp specific reason instead.
- Two-currency rule: every draft must trade fairly. Kill any first-touch that asks for 30 min with nothing offered back.
- This is not a task tracker. Surface who's overdue and draft the message; do not create reminders or store "follow up later" state.
- Never auto-send or auto-connect. Kenneth copy-pastes and sends manually — a banned account ends his whole network.
