# Lambo inbox — drop zone (Auctus)

Drop raw captures here, then run **`/dispatch lambo ingest`** (Claude Code). Lambo reads everything, updates the deals tracker + `../log.csv`, regenerates `../board.md`, and archives processed files to `processed/YYYY-MM-DD/`.

## What you can drop

- **Photos** — a business card from a meeting, a screenshot of an email reply, a signed SOW/proposal. Lambo OCRs it and updates the matching deal's stage.
- **Text notes** — a `.txt` / `.md` from your notes app. *"Called Costanza Realtors off the Hudson list, booked a discovery call Thu. Harrison Realty — no answer, retry."*

## Auctus deals come from BMW

A deal enters the Auctus pipeline at `sourced` when you start working a [[bmw]] lead. Reference the source list by its slug (e.g. `2026-06-02-hudson-county-re-brokerages-netnew`) so Lambo can tie close-rate back to the cohort and feed it to BMW.

## Same caveats as the internship inbox

- iPhone **HEIC** → set camera to Most Compatible (JPG).
- **Photo OCR is Claude Code only** for now; there's no phone photo-upload bridge (drop photos into this folder manually, then `/dispatch lambo ingest`).

Lambo flags unreadable captures rather than guessing.
