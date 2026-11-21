# Career self-healing board (OUTCRY)

Written by `os/career/heal/heal.py` on every scan; don't hand-edit it. Last scan: **2026-11-21 12:25**.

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

## Waiting on your approval (8)

- **resume-drift** `rd-0e82fa` ats resume 'Bank of China MKD': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
  > Rebuilds this one page from content.py (Word COM, one page at a time).
  fix: `py -3 bin/resume/ats_plain.py boc`
  approve: `py -3 os/career/heal/heal.py approve rd-0e82fa`
- **resume-drift** `rd-536e54` standing resume 'S&T (RBC Conduit)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
  > Rebuilds this one page from content.py (Word COM, one page at a time).
  fix: `py -3 bin/resume/fit_one.py rbc_conduit`
  approve: `py -3 os/career/heal/heal.py approve rd-536e54`
- **resume-drift** `rd-5c1692` standing resume 'MARKETS (Bank of China)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
  > Rebuilds this one page from content.py (Word COM, one page at a time).
  fix: `py -3 bin/resume/fit_one.py boc_mkd`
  approve: `py -3 os/career/heal/heal.py approve rd-5c1692`
- **resume-drift** `rd-6a8738` standing resume 'STRATEGY': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
  > Rebuilds this one page from content.py (Word COM, one page at a time).
  fix: `py -3 bin/resume/fit_one.py strategy`
  approve: `py -3 os/career/heal/heal.py approve rd-6a8738`
- **resume-drift** `rd-723d27` ats resume 'Scotiabank IB': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
  > Rebuilds this one page from content.py (Word COM, one page at a time).
  fix: `py -3 bin/resume/ats_plain.py scotia`
  approve: `py -3 os/career/heal/heal.py approve rd-723d27`
- **resume-drift** `rd-a23862` standing resume 'S&T (Evercore ISI)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
  > Rebuilds this one page from content.py (Word COM, one page at a time).
  fix: `py -3 bin/resume/fit_one.py evercore_isi`
  approve: `py -3 os/career/heal/heal.py approve rd-a23862`
- **resume-drift** `rd-dcd358` standing resume 'IB (Scotiabank)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
  > Rebuilds this one page from content.py (Word COM, one page at a time).
  fix: `py -3 bin/resume/fit_one.py scotia_ib`
  approve: `py -3 os/career/heal/heal.py approve rd-dcd358`
- **resume-drift** `rd-fa9239` standing resume 'BUYSIDE-SELLSIDE (PE)': no 'GPA: 3.9'; retired fact /Expected GPA/; retired fact /healthcare[- ]sector/; retired fact /GPA:?\s*(?:3\.7|3\.8)(?!\d)/
  > Rebuilds this one page from content.py (Word COM, one page at a time).
  fix: `py -3 bin/resume/fit_one.py buyside_pe`
  approve: `py -3 os/career/heal/heal.py approve rd-fa9239`

## Report only: someone else has to act (2)

- **memory-size** `ms-fff603` os/career/MEMORY.md is 208 lines (cap ~150): archive pass due (owner: OUTCRY session)
  > Move superseded bullets to os/career/MEMORY-archive.md (append-only). Needs judgment about which bullets are spent, so an OUTCRY session does it, not this loop.
- **sender-pin** `sp-495586` sender pin moved: 6 forge file(s) differ from MANIFEST.json (owner: ANVIL / Kenneth)
  > Files: bin/loops/agent-loop.ps1, bin/loops/guard.ps1, os/forge/st-autosend/run.py, os/forge/st-autosend/transport.py, os/forge/st-autosend/venv-pin.json, os/forge/st-autosend/writethrough.py
  > Latest audit: 2026-11-21-st-autosend-regate8.md: SHIP on 3efa8c02e507ef15ab23c236979cc9997c4a9587f014c9aae0d11903a38a60ae (pinned content). Do not write the manifest yet: land RG8-P1-1 first (it moves guard.ps1, so regate 9 is a guard-only delta). The unattended arm stays gated on Track B
  > ANVIL's delta, not OUTCRY's. The manifest write is Kenneth's keystroke, only at a digest an audit marks SHIP and says to write.

## Healed recently

- 2026-11-21 12:24 `st-b357a8` stale-temp: resolved. stale Word temp file Resumes - ATS 11-11\_fit-e60baa960646.docx (221 h old)
- 2026-11-21 12:24 `st-fcc84c` stale-temp: resolved. stale Word temp file resume-2026-08\_fit-2c78bf6879d1.docx (231 h old)
- 2026-11-21 12:23 `ml-386762` memory-lf: resolved. os/career/agents/dean/MEMORY.md has CRLF (it was committed LF) line endings
- 2026-11-21 12:23 `ml-64c43d` memory-lf: resolved. os/career/agents/gordon/MEMORY.md has CRLF (it was committed LF) line endings
- 2026-11-21 12:23 `ml-ae104c` memory-lf: resolved. os/career/agents/belfort/MEMORY.md has CRLF (it was committed LF) line endings
- 2026-11-21 12:23 `ml-e483db` memory-lf: resolved. os/career/MEMORY-archive.md has CRLF (it was committed LF) line endings
- 2026-11-21 12:23 `ml-fd4d33` memory-lf: resolved. os/career/agents/kenny/MEMORY.md has CRLF (it was committed LF) line endings
- 2026-11-21 01:37 `pf-268465` packet-facts: resolved. areas/career/roles/bridgewater-investment-associate-intern-2028.md L125 states a retired fact
- 2026-11-21 01:37 `pf-bd385d` packet-facts: resolved. areas/career/roles/bessemer-summer-analyst-2028.md L88 states a retired fact
- 2026-11-21 01:37 `pf-fe7530` packet-facts: resolved. areas/career/drafts/bridgewater-investment-associate-intern-2028.md L120 states a retired fact
- 2026-11-21 01:37 `t-0d8c88` tests: resolved. test suite bin/career/test_seat_gate.py is red (rc=5)
- 2026-11-21 01:37 `t-3c4bda` tests: resolved. test suite bin/network/test_apply_findings.py is red (rc=5)
