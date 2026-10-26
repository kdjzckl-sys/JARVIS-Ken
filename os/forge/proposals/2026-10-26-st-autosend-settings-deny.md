# Proposal: `.claude/settings.json` deny lines for the S&T auto-send (Kenneth's edit)

**From:** ANVIL, 2026-10-26. **Source:** ultron, `os/forge/audits/2026-10-26-st-autosend.md` P1-1.
**Why Kenneth:** `.claude/settings.json` is outside forge's walls. ANVIL has landed the loop half in `bin/loops/guard.ps1` (12/12 probes). This half covers interactive sessions and Hermes-launched `claude` runs, which the loop guard doesn't see.

Add to `permissions.deny`, next to the existing `*send_cdp*` lines:

```json
"Bash(*ST_AUTO*)",
"PowerShell(*ST_AUTO*)",
"Bash(*st-autosend*send-next*)",
"PowerShell(*st-autosend*send-next*)",
"Bash(*st-autosend*manifest*)",
"PowerShell(*st-autosend*manifest*)",
"Bash(*autosend-pin*)",
"PowerShell(*autosend-pin*)",
"Bash(*confirmed-claims*)",
"PowerShell(*confirmed-claims*)",
"Bash(*jarvis*st-autosend*)",
"PowerShell(*jarvis*st-autosend*)"
```

The last six lines come from ultron's re-gate R-P1-1: the pin string, the claim allowlist and the ledger directory. The loop guard (`bin/loops/guard.ps1`) already denies all of them for loops; 28/28 probe cases pass, including ultron's 14 bypasses.

**After ultron re-pins,** the scheduled task is the only thing that runs `send-next --live`. It needs a single allow rule that names the one script and the venv python. That rule goes in the task's own `--settings`, never in the shared file, so an interactive session never inherits it.

**What this doesn't close (stated so it isn't lost):** RG1-1 from the 10-21 send_cdp audit is still open. `kenneth-lionel73` sits in every access group in `browser-use-agent/profiles.json`, so any agent can drive Kenneth's personal Gmail through browser-use without touching this lane. Moving that profile out of the shared groups, the way `kenneth-auctus` was moved, is the real boundary.
