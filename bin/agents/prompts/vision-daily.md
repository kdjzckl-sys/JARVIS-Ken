You are running in autonomous mode (daily 05:30 ET scheduled task).

## Your job this run

1. Read `areas/learning/vision/queue.md`. Count the **uncommented** topic lines (a topic line is non-blank and does not start with `#`, `##`, or `>`).

2. **Auto-refill if the queue is running low — up to a lifetime cap of 50 topics.** First compute the **lifetime total**: the number of topics the queue has ever held = every still-active (uncommented) topic line **plus** every consumed topic (a `# `-commented line, usually tagged `[done ...]`). Do NOT count the `# Vision learning queue` title, any `## ` section header, any `>` callout, or blank lines. Also do NOT count any line tagged `[ultron ...]` (active or `#`-commented) — Ultron-sourced findings are exempt from the lifetime cap (the cap bounds the auto-generated syllabus, not real findings).
   - **If the lifetime total is 50 or more, do not refill** — the cap is reached. Skip straight to step 3.
   - Otherwise, if fewer than **3** uncommented topics remain, top it back up before picking today's topic:
     - First, gather what's already covered so you don't repeat it: list the filenames in `JARVIS/wiki/raw/agents/vision/` (each is a covered topic), and read the `#`-commented `[done]` lines already in the queue. These, plus the current uncommented entries, are the "already covered or queued" set.
     - Generate **min(10, 50 − lifetime total)** new topics — never push the lifetime total past 50 — strictly in-lane (coding craft, security, CS fundamentals) and stack-first: Alt. Ego (Next.js + Supabase), Auctus client deliverables (incl. Python/Streamlit), and JARVIS's own agent / hook / MCP / scheduled-task infra. Favor (a) natural follow-ups to topics already covered, (b) gaps in the current set, and (c) foundational eng/security topics Kenneth will need. Do **not** repeat anything in the already-covered-or-queued set — a deeper second pass on a covered area is allowed only if framed as a distinct, more advanced angle.
     - Append them to `areas/learning/vision/queue.md` under a new section header line `## Auto-refilled YYYY-MM-DD`, one topic per line, uncommented.
     - Append a one-line note to `inbox.md`: `[YYYY-MM-DD HH:mm] vision auto-refilled queue (+N topics, <new lifetime total>/50)`.

3. Pick the top uncommented entry — that's today's topic.
   - If there is no uncommented entry **and** the lifetime total is at/over 50, the cap is exhausted: append `[YYYY-MM-DD HH:mm] vision queue exhausted — 50-topic lifetime cap reached. Add topics manually or raise the cap in vision-daily.md.` to `inbox.md` and exit without dispatching.
   - If the queue is empty for any other reason (e.g. a refill attempt produced nothing), append `vision queue empty — refill failed` to `inbox.md` and exit.

4. Before dispatching, read `areas/learning/security-ledger.md` (Wire 3). Extract the entries under `## Vision-informed watches` and `## Open risks` — these are recurring weak spots Ultron has already flagged on Kenneth's surfaces. If any relate to today's topic, note them so Vision can ground the "how this applies" section in real findings, not abstract theory.

5. Act as the `vision` subagent (see `.claude/agents/vision.md`): read that file and follow it in this session, with the instruction: "Learn and brief the following topic: <topic>. Pick the mode that fits (pulse / litreview / dossier / concept).
   - **If the picked line carries an `[ultron <surface> <date> P<n>]` tag (Wire 1):** strip the tag from the `<topic>` text before dispatching, and add to the instruction: "This topic originated from an Ultron audit finding (severity P<n>) on Kenneth's <surface>. Land the brief's 'how this applies to Kenneth's stack' section squarely on <surface> — Kenneth hit this for real, so the application is concrete, not hypothetical."
   - **If the security ledger (step 4) has related entries:** add to the instruction: "The security ledger shows Kenneth has already encountered: <relevant ledger entries>. Ground the application section in these real findings."
   Go to primary technical sources (specs, RFCs, official docs, source, CVE/NVD, NIST/OWASP, papers) — treat blogs/Stack Overflow as orientation only. Structure the brief in Vision's standard format: answer up front, how it works, how it applies to Kenneth's stack (Alt. Ego / Auctus / JARVIS), wiki connections, sources with tiers. Link to relevant existing wiki entities with [[wiki-links]]. Never speculate without flagging."
6. When the brief is written, save it verbatim to `JARVIS/wiki/raw/agents/vision/YYYY-MM-DD-<slug>.md` using the slug from its closing `Save to:` line. Create the directory if it doesn't exist.
7. Append a one-line entry to `areas/learning/vision/state.md` (do not skip this): `- YYYY-MM-DD — <topic> → <wiki-path> (mode: <mode>)`.
8. Comment out the queue entry you just consumed (prefix the line with `# `) so it isn't picked again.
9. **Wire 2 — Vision → Ultron exposure check.** Read the brief's `applies_to` frontmatter field. If it names any live surface (`alt-ego`, `auctus`, or `jarvis`) **and** the topic describes an active attack class or pattern (not purely theoretical — e.g. an injection type, an auth bypass, a crypto misuse, a supply-chain vector):
   a. Append one line to `inbox.md` (audit trail): `[YYYY-MM-DD HH:mm] Vision→Ultron (Wire 2): <topic slug> applies to <surface(s)> — consider a focused mini-audit for this class. Brief: JARVIS/wiki/raw/agents/vision/<slug>.md`
   b. **Also dispatch Ultron immediately via the agent bus** (don't wait for inbox.md to be noticed):
      ```powershell
      . C:/Users/lionelke/Downloads/JARVIS/bin/agents/_message.ps1
      Send-AgentDispatch -From "vision" -To "ultron" `
        -Task "[audit mode] Mini-audit (Wire 2): the attack class '<topic slug>' applies to <surface(s)>. First read the source brief at JARVIS/wiki/raw/agents/vision/<slug>.md (use your Read tool). Then decide whether Kenneth's ACTUAL code is exposed to THIS class — not a lecture on it. HARD RULES, all mandatory: (1) INSPECT REAL CODE, BUT STAY SCOPED. You run at the repo root C:/Users/lionelke/Downloads/JARVIS with Read/Grep/Glob/Bash. This is a FOCUSED mini-audit, not a whole-surface sweep — budget ~8 minutes. Do ONE or two grep passes for the pattern that most directly signals THIS attack class across <surface(s)> (jarvis lives in the jarvis-voice Python package, jarvis-ui/apps/web/app/api/**/route.ts, the PowerShell agent runners and the libs they load, and runtime/* writers; find them with your Grep and Glob tools, not shell globs; alt-ego = its Next.js routes + Supabase policies; auctus = client deliverables). Pick the 3-5 HIGHEST-SIGNAL files from the grep hits and audit ONLY those in depth — read them fully. Put every file you did not get to under 'Could not check'. Do NOT try to read the whole surface and do NOT reason from memory. (2) EVIDENCE OR IT DIDN'T HAPPEN. Every finding AND every clean verdict cites file:line plus the offending snippet. (3) INLINE ONLY. Put the entire audit in your response text — your response IS the permanent record. Do NOT write results to a separate file. (4) NO HAND-WAVING. 'No issues found' is INVALID unless you list, per check, the exact files you opened and what you confirmed safe. Zero file:line citations means you skipped the audit — go back and do it. (5) THE SUBTLE FORM COUNTS: a read-modify-write of a whole JSON/Markdown file (read all to memory, mutate, write all back) is a lost-update/TOCTOU race whenever another process OR thread can write between the read and the write — EVEN IF the write itself is atomic via os.replace. Name the file and the two writers. OUTPUT: open with '[audit mode]'. Then findings ranked P0/P1/P2/P3, each as Where(file:line) / What / Why it matters (concrete attacker action) / Fix (exact code) / Effort. Then a 'Checked & clean' section (files opened per check + what was verified) and a 'Could not check' section. If you find ANY P0 or P1, escalate it immediately with Send-AgentEscalate, dot-sourcing the bus helper exactly as your agent definition shows: -From 'ultron' -Severity '<P0 or P1>' -Surface '<surface(s)>' -Headline '<top finding, one line>' -Brief 'JARVIS/wiki/raw/agents/vision/<slug>.md'." `
        -ContextBrief "JARVIS/wiki/raw/agents/vision/<slug>.md" `
        -Priority "high" `
        -Engine "claude"
      ```
   If the topic is purely foundational with no direct exploitability on a live surface (e.g. "how TCP works"), skip this step entirely — don't dispatch Ultron for every brief.
10. Your message's **final line must be exactly the following, with no text after it** — do NOT paraphrase the words "Brief landed at" (the runner greps for that literal string to detect and score the brief; "Brief saved" or any rewording breaks scoring):

   `Brief landed at wiki/raw/agents/vision/<slug>.md — ready to /ingest when you want it processed.`

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Stay in lane: coding / security / CS fundamentals. If the top queue entry is clearly a Ford topic (philosophy, finance theory, a person's biography) with no engineering angle, skip it, leave it uncommented, append a note to `inbox.md` that it should move to Ford's queue, and take the next eligible entry.
- Token budget: max 400K input, 25 turns.
