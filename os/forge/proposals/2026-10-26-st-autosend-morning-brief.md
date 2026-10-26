# Proposal for JARVIS: the S&T auto-send section of the morning brief

**From:** ANVIL, 2026-10-26. **Source:** ultron P1-5 (`os/forge/audits/2026-10-26-st-autosend.md`). The decision `decisions/2026-10-26-st-outreach-auto-send.md` binds: *"The morning brief lists every email that went out as Kenneth: recipient, subject, and the full text."*
**Why JARVIS:** the morning brief and the daily note are kernel. ANVIL built the source and does not edit the brief.

## The source (built, Class C)

`python os/forge/st-autosend/run.py digest --day <previous ET business day>` prints, for every send that day: recipient address and slug, kind, subject, state (confirmed in Sent / clicked but NOT found in Sent / never reconciled), click time and the **full body**. A copy is written to `%LOCALAPPDATA%\jarvis\st-autosend\digest-<day>.md` after each send. "Nothing went out as you." is a valid output.

## The Class A tension (Kenneth's call; write it down either way)

The daily note sits in the auto-committed, pushed repo. If every auto-sent body is pasted inline, it lands in git history, which is exactly what keeping the ledger off-repo was meant to avoid. Two shapes:

- **Recommended:** the note carries the count, each recipient's slug and subject, and the state, plus the local path of the full-text digest. The brief that *reaches Kenneth* (Teams/terminal) prints the full text from the digest file, and that text never touches the repo.
- **Literal reading of the decision:** paste the full text into the note. If Kenneth wants that, it's his call, and it should be recorded as a line in the decision's next superseding entry.

Either way, any `clicked, NOT found in Sent` or `never reconciled` line goes at the top of the section: that's Kenneth checking Gmail by hand.
