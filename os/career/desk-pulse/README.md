# Desk pulse: every S&T desk, every bank, for coffee chats

**Owner:** `career` OS (OUTCRY). Landed 2026-11-09 on Kenneth's ask: "updates on all S&T desks across all banks so i can talk about them in coffee chats."

Where it shows: `/markets`, center column, the **s&t desks** tab (served by `/api/markets/desks` from `areas/personal/kenny/desk-brief.md`).

## How it runs

1. `JARVIS-Agent-Kenny-Desks` fires Sun-Thu at 19:00 ET (`bin/agents/registry.ps1`) and runs `bin/agents/prompts/kenny-desks.md`.
2. Kenny reads the ten desks off the day's tape (`commentary.md`), sweeps the street for desk moves (last 72 h), and refreshes five bank cards in `cards/<slug>.md`, oldest first.
3. `desk_pulse.py check` lints the cards (no URL, no card; every desk move dated and linked; moves older than 90 days dropped), then `desk_pulse.py build` writes `desk-brief.md` plus a dated copy in `archive/`.

22 banks / 5 a night = the whole board turns over about once a week. A card older than 8 days prints **VERIFY**.

```
py -3 os/career/desk-pulse/desk_pulse.py status     # card age per bank
py -3 os/career/desk-pulse/desk_pulse.py next 5     # tonight's rotation + workbook lines
py -3 os/career/desk-pulse/desk_pulse.py check
py -3 os/career/desk-pulse/desk_pulse.py build
```

Run a pass by hand: `Start-ScheduledTask JARVIS-Agent-Kenny-Desks`.

## Files

- `banks.json`: the 22 sell-side banks (same names as `st-workbook/banks_content.py`), with IR site and fiscal-calendar notes.
- `cards/<slug>.md`: one card per bank, written by Kenny. Revenue comes from the bank's own release, labeled in its fiscal terms.
- `today.md`: tonight's desk read + street moves, written by Kenny.
- `archive/YYYY-MM-DD.md`: every built brief.

## Limits

- `_runner.ps1` takes turn and token caps from kenny's FIRST registry entry (20 turns, 300K), so the pass is written to fit 20 turns.
- `desk_pulse.py` is Class C. The Kenny pass is Class A like every kenny read: Anthropic lane only.
