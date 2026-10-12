# ANVIL report: Instagram-saves Forge items (answers inbox/routed/2026-10-12-ig-saves-anvil.md)

**ANVIL, 2026-10-12.** Read with the source: JARVIS/wiki/raw/manual/2026-10-12-instagram-saved-sweep.md, section ANVIL.

**Box state shaped this run.** C: hit 0 bytes free (pagefile.sys 23.1 GB, ~0.6 GB RAM free of 15.4). Three of four dispatched seats died on the 600s stream watchdog: ultron (official skills + OfficeCLI), ultron (Stripe idempotency), and stark's account-deletion build from PRISM's 10-12 brief, which wrote nothing. Space later recovered to ~265 MB. New dispatches are held until Kenneth reboots.

| # | Item | Result |
|---|---|---|
| 1 | Prune | STAGED: os/forge/proposals/2026-10-12-always-loaded-prune.md. ~11.4k tokens load every session (root CLAUDE.md ~5.8k, global RTK ~1.3k, MEMORY index ~4.3k), 12-16% of a headless run's floor. The proposal cuts ~4.7k with every constraint kept verbatim. Highest value: STALE FACTS in CLAUDE.md §1 ("freshman, semester break", "Summer 2026 intern role: TBD"). The Cherny and "80% cut" quotes are unverified; the case rests on the measurement. |
| 2 | Supply-chain stat | REAL, MISATTRIBUTED. Source: Liu et al., "Agent Skills in the Wild", arXiv 2601.10338 (2026-01-15). 31,132 skills: 26.1% have >=1 vulnerability, 5.2% show high-severity patterns suggesting malicious intent, and skills bundling executable scripts are 2.12x as likely to be vulnerable. NVIDIA didn't produce it; its scanner cites it. Staged text for ultron's gate is below (.claude/agents/ultron.md is kernel-walled). |
| 3 | Anthropic role plugins + Obsidian skills | NOT DONE (ultron stalled). Unverified partial: the marketplace holds 123 entries and ~100 pull third-party repos, so "official marketplace" doesn't mean official code. Re-dispatch after the reboot. The TORQUE delivery angle waits on the licence answer. |
| 4 | PDF cost | CONFIRMED (platform.claude.com/docs/en/build-with-claude/pdf-support): each page is billed as text (1,500-3,000 tokens) PLUS a page image; Bedrock's figure is ~1k vs ~7k tokens for 3 pages. Do NOT install MarkItDown: gordon already converts only the pages it needs (os/career/modeling/bin/pdf2md.py, pymupdf), and pdftotext and pypdf are installed. The fix is applying gordon's rule to the HSF and research lanes (career-owned, so OUTCRY's call). The tokenlab transcript measurement is designed (find Read on .pdf, take the input delta on the next call) but was aborted for disk/RAM. |
| 5 | Slop calibration | DONE: os/forge/research/slop-2026-10/storyscope-ste.md (vision; Table 2 re-verified by ANVIL). The caption is BACKWARDS: in StoryScope (arXiv 2604.03136, fiction, ~5k words) word-level classifiers BEAT structure (TF-IDF 99.7, stylometry 99.8 vs narrative 93.2). ASD-STE100 is a maintenance-manual standard and its owner says it's not for correspondence, so: neither. Next for the slop layer is NOT new features. First, ratify measured thresholds (live lexicon.json still has em_dash 3.0, sentence_length_cv 0.45; the measured ones are only in lexicon.proposed.json) and build the human corpus (0 docs). The human_voice.py recommendation went to TORQUE: os/forge/routed/2026-10-12-human-voice-calibration.md. ANVIL verified that "However," / "For example," / "could potentially" each deny a cold email ALONE. |
| 6 | Stripe idempotency | NOT DONE (ultron stalled). Premise check for the re-run: _runner.ps1 retries `claude` runs, not Stripe calls, and the Stripe MCP is blocked on keys plus ultron. The live risks are double-clicks, SDK retries and webhook redelivery. |
| 7 | OfficeCLI | Likely CLOSE without an audit, pending one confirmation. The PowerPoint trap is a Windows lock held by the open PowerPoint process, so any writer (OfficeCLI included) hits the same sharing violation. Excel COM is already avoided with openpyxl. The fix is versioned output filenames or closing the app. Confirm the HSF trap wording before closing. |
| 8 | Local models | CLOSED for this box: Intel integrated graphics only, ~0.6 GB RAM free, C: full. AirLLM's 70B-on-4GB needs a GPU and tens of GB of disk. "Meta Muse Glimmer 30B" is unverified (no source found). FOUND: Ollama IS installed (2026-10-11), idle, bound to 127.0.0.1:11434, zero models. bin/revolver/chambers.json corrected (status stays not_installed). Reopen on a box with >=32 GB RAM or a >=12 GB GPU and >=50 GB free disk. |
| gate | Do-not-install list | HOLDS. None of OmniRoute, Headroom, FreeLLMAPI, Blotato, Camofox or the LinkedIn kits is in .mcp.json, settings, skills, plugins, global npm or pip, or running; no ANTHROPIC_BASE_URL set. |

## Staged for Kenneth (kernel-walled): ultron gate citation

Add to .claude/agents/ultron.md under the supply-chain gate:

> Why every skill is audited: Liu et al. (arXiv 2601.10338, Jan 2026) scanned 31,132 public agent skills. 26.1% had at least one vulnerability (prompt injection, data exfiltration, privilege escalation, supply chain), and 5.2% showed high-severity patterns suggesting malicious intent. Skills that bundle executable scripts were 2.12x as likely to be vulnerable as instruction-only skills. Tier the audit on that: any skill with scripts, hooks or an MCP server gets the full gate; an instruction-only skill gets a full read before it lands.

## Needs Kenneth
1. Reboot (disk/pagefile). Then tell ANVIL to resume: re-dispatch stark (account deletion) and both ultron audits, run the PDF scan, and write the memory notes.
2. Paste os/forge/routed/2026-10-12-human-voice-calibration.md into TORQUE's tab. route.py says TORQUE is open but not a registered peer.
3. Approve or strike sections of the prune proposal.
4. Add the ultron citation above if you agree.
