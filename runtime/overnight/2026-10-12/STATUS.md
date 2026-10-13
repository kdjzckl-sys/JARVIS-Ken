# Overnight run status (rewritten every dispatcher tick)

Updated 2026-10-13 12:23 | running 0/4 | commit free 1580 MB | disk free 7131 MB | HOLD: past window_end 2026-10-13T12:00:00

| worker | status | runs | started | progress | next |
|---|---|---|---|---|---|
| strl-model | done | 1 | 2026-10-12T23:40:43 | STATUS: DONE | Nothing. strl-deck builds from 2026-10-13-deck-numbers-v7.md. |
| eclub | blocked | 2 | 2026-10-13T07:33:54 | STATUS: BLOCKED - auto-mode classifier denied the send-JSON build 3x (07:34: "Auto-Mode Bypass") and denied reading the Winston brief; 0 sent, 0 Outlook drafts staged | At 07:30 resume: |
| network | done | 1 | 2026-10-12T23:43:55 | STATUS: DONE | Nothing. Every research pass has finished. Wave 7a's final file holds exactly the 3 already built (G... |
| desks-pdf | done | 1 | 2026-10-12T23:43:55 | STATUS: DONE | Nothing. Optional: /ingest the vault brief; rerun calc.py with live SOFR/UST levels before a superda... |
| auctus-page | done | 1 | 2026-10-12T23:49:10 | STATUS: DONE | Nothing. Kenneth's call. |
| strl-deck | done | 0 |  | STATUS: DONE | Nothing. |
| trading-floor | done | 1 | 2026-10-13T00:24:48 | STATUS: DONE | Nothing. Launch: `npm run dev` in C:/Users/lionelke/Downloads/trading-floor, open http://127.0.0.1:3... |
| altego-yellow | blocked | 1 | 2026-10-13T01:08:59 | STATUS: BLOCKED - gate PASSED, but the classifier denied git push to beta/friends (Production Deploy); Kenneth runs push + Render deploy | - None for the worker. Kenneth runs the steps in section 3 of the status note. |
| reels-scripts | done | 1 | 2026-10-13T01:18:54 | STATUS: DONE | Nothing. If the PDF needs a rebuild after you edit the .md files: run build_html.py in the scratch f... |
| creator-brain | done | 1 | 2026-10-13T01:18:54 | STATUS: DONE | Nothing. Hub page: JARVIS\wiki\pages\entities\creator-brain.md |
| uber-nba | done | 1 | 2026-10-13T01:38:55 | STATUS: DONE | Nothing for this worker. Kenneth: start the sim, then `node C:\Users\lionelke\Downloads\trading-floo... |
| cd-warrant | done | 0 |  | STATUS: DONE | Nothing. Kenneth reads the proposal and picks A/B/C. |
| cd-defense | done | 0 |  | STATUS: DONE | Nothing required. Optional: rerun `py -I prototype/proxy.py` (resumes from cache) when RAM allows. |
| cd-presence | done | 0 |  | STATUS: DONE | Nothing. If cd-defense later writes os/forge/ventures/defense-intel/content/, swap its post 1 in for... |
| cd-reels | done | 0 |  | STATUS: DONE | Nothing. Defense reel waits on prototype data. |
