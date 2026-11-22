# cruise -- memory

Owned by TORQUE (auctus). Written by cruise only, under the close ritual in its agent file (.claude/agents/cruise.md, AGENT-HOME block). One dated fact per bullet. Superseded bullets are rewritten in place; dead ones move to MEMORY-archive.md, never deleted.

## Live


- 2026-11-17: dyno cadence leads with 0 strong signal go to draft-held (brief.md + draft-check.json, NO outbox.json) so the runner cannot send. Firm blogs: check the post list for "final"/exit posts before drafting (Fusion Oct 29 "final newsletter" unresolved). signal_scan.py takes LEADS.json OUT.jsonl, no --help. Inline python with backslash escapes is blocked by escape-guard; use Write for scripts.
- 2026-11-21: "Fire the 185-msg batch, gate clear" is WRONG. DMARC live (p=none) and physical_address set, but bin/outbound/KILLSWITCH is down since 10-27 (71% hard bounce, 5 of 7) and un-kill needs mailbox-level verification + dyno evidence field + Kenneth removing it (os/auctus/2026-10-27-bounce-kill.md). autosend-queue.json holds 68+43=111 msgs, not 185. More bounces logged 11-15/11-17. Did not queue. A command text containing the killswitch filename trips guard.ps1.
- 2026-11-20: Aaron Valuation held (signal_scan returned blocked:true, no signal). dyno routing record cited in brief may not exist on disk; fall back to deals.json. Write tool for any JSON with backslash-n, not heredocs.
- 2026-11-21: Sales school (os/auctus/sales-school/): researched, source-checked cards per sales skill + PLAYBOOK.md in call order. Read PLAYBOOK.md and the topic's card before drafting a first touch or follow-up (follow-up, email-us, trust-without-proof). Talk tracks still pass human_voice + the send gate. Not built until Kenneth approves the loop.
