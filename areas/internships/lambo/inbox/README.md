# Lambo inbox — drop zone (Internship / D2D)

Drop raw captures here from your phone, then run **`/dispatch lambo ingest`** (Claude Code). Lambo reads everything in this folder, logs it to `../log.csv`, regenerates `../board.md`, and moves what it processed into `processed/YYYY-MM-DD/` (archived, never deleted — so a misread can be checked against the original).

## What you can drop

- **Photos** — a snapshot of your handwritten tally sheet, a notes-app screenshot, a business card, a signed agreement. Lambo OCRs the image and pulls counts / names. `.jpg` / `.png` work best.
- **Text notes** — a `.txt` / `.md` exported or pasted from your notes app. Freeform is fine: *"Tue Bayonne — 45 doors, 14 convos, 4 appts, closed the Garcias."*

## How to get a phone capture into this folder

This folder lives inside your Obsidian vault. Easiest path: **Obsidian mobile** (with vault sync on) → new note or attach a photo into `areas/internships/lambo/inbox/` → it syncs to the desktop → run the ingest. Any file-sync pointed at this folder works too.

## Two honest caveats

- **iPhone HEIC**: set Camera → Formats → **Most Compatible** (JPG), or Lambo may not be able to read the photo. HEIC support is not guaranteed.
- **Photo OCR runs in Claude Code only** right now. There's no phone photo-upload bridge (the runtime's image-dispatch path is a TODO). Text notes work on voice; pics need the `/dispatch lambo ingest` route — get them into this folder (e.g. via Obsidian mobile sync, above) until a capture bridge is built.

Lambo will **flag anything it can't read cleanly** and ask — it never guesses a number off a blurry photo.
