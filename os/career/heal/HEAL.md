# Career self-healing board (OUTCRY)

Written by `os/career/heal/heal.py` on every scan; don't hand-edit it. Last scan: **2026-11-21 13:01**.

Policy: **ratified** (2026-11-21 12:23, recommended: Kenneth 2026-11-21: 'the approves you do the install, they are fine'). Healers set to auto fix their own tickets.

| healer | mode now | last scan |
|---|---|---|
| memory-lf | auto | ok |
| memory-size | propose | ok |
| stale-temp | auto | ok |
| tracker-missed | auto | ok |
| resume-drift | auto | ok (25 PDFs checked, GPA 3.9) |
| packet-facts | propose | ok (GPA 3.9, coverage Industrials) |
| stale-dates | propose | ok |
| sent-reconcile | auto | skipped: no Sent Items dump from today and Outlook is not open |
| shu-recipients | auto | skipped: Outlook is not open (this loop never opens it: ~1.2 GB) |
| sender-pin | propose | ok (19 pinned files) |
| tests | propose | ok (5 suites) |

## Waiting on your approval (0)

Nothing.

## Report only: someone else has to act (2)

- **memory-size** `ms-fff603` os/career/MEMORY.md is 208 lines (cap ~150): archive pass due (owner: OUTCRY session)
  > Move superseded bullets to os/career/MEMORY-archive.md (append-only). Needs judgment about which bullets are spent, so an OUTCRY session does it, not this loop.
- **sender-pin** `sp-495586` sender pin moved: 6 forge file(s) differ from MANIFEST.json (owner: ANVIL / Kenneth)
  > Files: bin/loops/agent-loop.ps1, bin/loops/guard.ps1, os/forge/st-autosend/run.py, os/forge/st-autosend/transport.py, os/forge/st-autosend/venv-pin.json, os/forge/st-autosend/writethrough.py
  > Latest audit: 2026-11-21-st-autosend-regate8.md: SHIP on 3efa8c02e507ef15ab23c236979cc9997c4a9587f014c9aae0d11903a38a60ae (pinned content). Do not write the manifest yet: land RG8-P1-1 first (it moves guard.ps1, so regate 9 is a guard-only delta). The unattended arm stays gated on Track B
  > ANVIL's delta, not OUTCRY's. The manifest write is Kenneth's keystroke, only at a digest an audit marks SHIP and says to write.

## Healed recently

- 2026-11-21 13:05 `rd-dcd358` resume-drift: resolved. standing resume 'IB (Scotiabank)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
- 2026-11-21 13:04 `rd-a23862` resume-drift: resolved. standing resume 'S&T (Evercore ISI)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
- 2026-11-21 13:03 `rd-723d27` resume-drift: resolved. ats resume 'Scotiabank IB': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
- 2026-11-21 13:02 `rd-6a8738` resume-drift: resolved. standing resume 'STRATEGY': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
- 2026-11-21 13:01 `rd-5c1692` resume-drift: resolved. standing resume 'MARKETS (Bank of China)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
- 2026-11-21 12:47 `rd-0e82fa` resume-drift: resolved. ats resume 'Bank of China MKD': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
- 2026-11-21 12:47 `rd-536e54` resume-drift: resolved. standing resume 'S&T (RBC Conduit)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
- 2026-11-21 12:47 `rd-fa9239` resume-drift: resolved. standing resume 'BUYSIDE-SELLSIDE (PE)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
- 2026-11-21 12:24 `st-b357a8` stale-temp: resolved. stale Word temp file Resumes - ATS 11-11\_fit-e60baa960646.docx (221 h old)
- 2026-11-21 12:24 `st-fcc84c` stale-temp: resolved. stale Word temp file resume-2026-08\_fit-2c78bf6879d1.docx (231 h old)
- 2026-11-21 12:23 `ml-386762` memory-lf: resolved. os/career/agents/dean/MEMORY.md has CRLF (it was committed LF) line endings
- 2026-11-21 12:23 `ml-64c43d` memory-lf: resolved. os/career/agents/gordon/MEMORY.md has CRLF (it was committed LF) line endings
