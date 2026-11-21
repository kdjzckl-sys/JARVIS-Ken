# Career self-healing board (OUTCRY)

Written by `os/career/heal/heal.py` on every scan; don't hand-edit it. Last scan: **2026-11-21 01:35**.

Policy: **not ratified**. Nothing fixes itself yet: every fix below waits for `approve`. To let the safe ones run on their own: `py -3 os/career/heal/heal.py ratify recommended --by "<your words>"`.

| healer | mode now | last scan |
|---|---|---|
| memory-lf | propose | ok |
| memory-size | propose | ok |
| stale-temp | propose | ok |
| tracker-missed | propose | ok |
| resume-drift | propose | ok (17 PDFs checked, GPA 3.9) |
| packet-facts | propose | ok (GPA 3.9, coverage Industrials) |
| stale-dates | propose | ok |
| sent-reconcile | propose | skipped: no Sent Items dump from today and Outlook is not open |
| shu-recipients | propose | skipped: Outlook is not open (this loop never opens it: ~1.2 GB) |
| sender-pin | propose | ok (19 pinned files) |
| tests | propose | ok (5 suites) |

## Waiting on your approval (10)

- **memory-lf** `ml-386762` os/career/agents/dean/MEMORY.md has CRLF line endings
  approve: `py -3 os/career/heal/heal.py approve ml-386762`
- **memory-lf** `ml-64c43d` os/career/agents/gordon/MEMORY.md has CRLF line endings
  approve: `py -3 os/career/heal/heal.py approve ml-64c43d`
- **memory-lf** `ml-ae104c` os/career/agents/belfort/MEMORY.md has CRLF line endings
  approve: `py -3 os/career/heal/heal.py approve ml-ae104c`
- **memory-lf** `ml-e483db` os/career/MEMORY-archive.md has CRLF line endings
  approve: `py -3 os/career/heal/heal.py approve ml-e483db`
- **memory-lf** `ml-fd4d33` os/career/agents/kenny/MEMORY.md has CRLF line endings
  approve: `py -3 os/career/heal/heal.py approve ml-fd4d33`
- **packet-facts** `pf-268465` areas/career/roles/bridgewater-investment-associate-intern-2028.md L125 states a retired fact
  > - | GPA band | **3.7-4.0**. The page prints "GPA: 3.9 / 4.0". |
  > + | GPA band | **3.9-4.0**. The page prints "GPA: 3.9 / 4.0". |
  approve: `py -3 os/career/heal/heal.py approve pf-268465`
- **packet-facts** `pf-bd385d` areas/career/roles/bessemer-summer-analyst-2028.md L88 states a retired fact
  > - | GPA | **3.7-3.9** | PDF prints 3.9 / 4.0. The form's bands are 4.0 and above / 3.7-3.9 / 3.0-3.6 / 2.9 and below; 3.9 falls in the second. |
  > + | GPA | **3.9-3.9** | PDF prints 3.9 / 4.0. The form's bands are 4.0 and above / 3.7-3.9 / 3.0-3.6 / 2.9 and below; 3.9 falls in the second. |
  approve: `py -3 os/career/heal/heal.py approve pf-bd385d`
- **packet-facts** `pf-fe7530` areas/career/drafts/bridgewater-investment-associate-intern-2028.md L120 states a retired fact
  > - | GPA band | **3.7-4.0**. The page prints "GPA: 3.9 / 4.0". |
  > + | GPA band | **3.9-4.0**. The page prints "GPA: 3.9 / 4.0". |
  approve: `py -3 os/career/heal/heal.py approve pf-fe7530`
- **stale-temp** `st-b357a8` stale Word temp file Resumes - ATS 11-11\_fit-e60baa960646.docx (221 h old)
  approve: `py -3 os/career/heal/heal.py approve st-b357a8`
- **stale-temp** `st-fcc84c` stale Word temp file resume-2026-08\_fit-2c78bf6879d1.docx (221 h old)
  approve: `py -3 os/career/heal/heal.py approve st-fcc84c`

## Report only: someone else has to act (5)

- **memory-size** `ms-fff603` os/career/MEMORY.md is 194 lines (cap ~150): archive pass due (owner: OUTCRY session)
  > Move superseded bullets to os/career/MEMORY-archive.md (append-only). Needs judgment about which bullets are spent, so an OUTCRY session does it, not this loop.
- **sender-pin** `sp-495586` sender pin moved: 6 forge file(s) differ from MANIFEST.json (owner: ANVIL / Kenneth)
  > Files: bin/loops/agent-loop.ps1, bin/loops/guard.ps1, os/forge/st-autosend/run.py, os/forge/st-autosend/transport.py, os/forge/st-autosend/venv-pin.json, os/forge/st-autosend/writethrough.py
  > Latest audit: 2026-11-21-st-autosend-regate8.md: SHIP on 3efa8c02e507ef15ab23c236979cc9997c4a9587f014c9aae0d11903a38a60ae (pinned content). Do not write the manifest yet: land RG8-P1-1 first (it moves guard.ps1, so regate 9 is a guard-only delta). The unattended arm stays gated on Track B
  > ANVIL's delta, not OUTCRY's. The manifest write is Kenneth's keystroke, only at a digest an audit marks SHIP and says to write.
- **tests** `t-0d8c88` test suite bin/career/test_seat_gate.py is red (rc=5) (owner: OUTCRY session / heal-agent)
  > no tests ran in 0.13s
- **tests** `t-3c4bda` test suite bin/network/test_apply_findings.py is red (rc=5) (owner: OUTCRY session / heal-agent)
  > no tests ran in 0.12s
- **tests** `t-c15f88` test suite bin/career/test_apply_board.py is red (rc=5) (owner: OUTCRY session / heal-agent)
  > no tests ran in 0.15s

## Healed recently

Nothing yet.
