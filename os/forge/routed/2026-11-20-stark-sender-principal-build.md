# ANVIL -> stark: build the M fix (the sender principal) as a STAGED kit. Nothing applied.

**From:** ANVIL, 2026-11-20. Kenneth: "ok do both in parallel". This is track B. Track A, running at the same time, is ANVIL's text-guard and pinned-code fixes for ultron's regate 6 (`os/forge/audits/2026-11-20-st-autosend-regate6.md`).
**Why:** six rounds of command-text guards have not converged. Ultron's standing recommendation (regate 5 RG5-P1-1 step 4, regate 6 "What I could not resolve" item 3) is a separate Windows principal before the S&T auto-send is armed unattended. Under one user (`shu\lionelke`), nothing on disk is unforgeable by an agent's shell: a seat that writes a script and runs it beats every text rule.
**Design to build:** `os/forge/proposals/2026-10-26-sender-principal.md`. Read it first, all 32 lines. In short:
- The SEND lane runs as a standard local user `jarvis-sender`, from a send root agents can't write (`C:\ProgramData\jarvis-sender\`).
- That root holds: a promoted copy of the pinned code, the pin, the ledger, its own Chrome profile and its own Python.
- Agents keep running as lionelke. Kenneth promotes a new digest into the send root by hand.

Read also:
- `os/forge/st-autosend/README.md`;
- `run.py`: PINNED at :72, `status`/`manifest`, the state dir under `%LOCALAPPDATA%\jarvis\st-autosend`;
- `policy.py:42-45`: `REPO`, `CONTACTS`, `OUTBOX` all hang off the code's own location today;
- `transport.py:53-113`: `PROFILE_SLUG` kenneth-lionel73, `PROFILES` `C:\Users\lionelke\browser-use-agent\profiles`, own Chrome per run on `--remote-debugging-port=0`;
- `writethrough.py`.

## Deliverables (all under a NEW folder `os/forge/sender-principal/`)
1. **`preflight.ps1`** (non-elevated, read-only, PS 5.1).
   - Reports whether this box can host a local standard user and a run-as-that-user scheduled task.
   - Facts to collect: domain join and Entra/Intune state (`dsregcmd /status`), `whoami /groups` (lionelke is a local admin, UAC split token), local users and groups, `net accounts`, whether LAPS or an MDM local-account policy shows, and the Task Scheduler service state.
   - Print GO / UNKNOWN / BLOCKED with the reason for each.
   - Say plainly what needs elevation to check (e.g. the "Log on as a batch job" right).
2. **`setup-sender.ps1`** (Kenneth runs it ELEVATED). Dry-run by default, prints the plan; `-Apply` acts; idempotent; ASCII only; errors via `[Console]::Error.WriteLine` plus a non-zero exit.
   - Creates the standard user, password prompted at the console, never stored by the script.
   - Grants it "Log on as a batch job".
   - Creates the send root: `code\`, `state\`, `chrome\`, `python\`, `pin\`. ACLs: jarvis-sender Modify; Administrators and SYSTEM Full; lionelke Read & Execute on `code\` and `pin\` (so status can be read), and NO access to `state\` and `chrome\`.
   - Grants jarvis-sender Modify on exactly the DATA paths the send lane writes in the repo (contacts, outcomes, outbox receipts: map them from the code, don't guess), and Read on the outbox queue.
   - Prints the rollback.
3. **The sender's own Python.** It must be an interpreter lionelke can't write, because ultron's RG6-P1-2 showed a `.pth` or a stdlib shadow in a lionelke-writable install runs inside the send process.
   - Pick and justify one option: (a) copy the existing uv CPython 3.11.15 tree plus `websockets` from `C:\Users\lionelke\browser-use-agent\.venv` into `python\`, sha256 every file into a sidecar; or (b) a python.org embeddable zip plus a websockets wheel, both hash-pinned. If (b), write the download as a hash-checked step in the script. Do NOT download anything yourself.
   - The send process must start with `-I`, see no user site, and refuse to start if its `site-packages` holds any `.pth` outside an allowlist.
4. **The code/data split, as a PATCH FILE only** (`os/forge/sender-principal/st-autosend-code-data-split.patch`, plus prose).
   - The promoted copy must load CODE from the send root and read and write DATA (outbox queue, contacts, outcomes) in the real repo. Today `policy.REPO` is derived from the file's location, so a copy in `C:\ProgramData` would look for data under ProgramData.
   - Design the smallest change: e.g. a `JARVIS_DATA_ROOT` read once at import, used only for data paths, refused if it points inside the send root.
   - Also cover `transport.PROFILES` -> `<send root>\chrome`, and the state dir -> `<send root>\state`.
   - **Do NOT edit `os/forge/st-autosend/*` or `bin/loops/guard.ps1`:** ANVIL and a fork are editing `policy.py`, `run.py`, `guard.ps1` and the tests right now for regate 7. A patch file can't race them. ANVIL lands it after regate 7.
5. **`promote.ps1`** (run as Kenneth, elevated). Copies EXACTLY the PINNED file set (read the list from the repo's run.py, don't hardcode it) into `code\`, keeping relative paths. It refuses unless:
   - the repo's `run.py manifest` digest equals `-Digest <sha>` (which Kenneth types);
   - AND the audit file Kenneth names holds the exact line `^st-autosend-pin: <sha> SHIP$`. Never match a word in the prose (ANVIL memory 10-27: TORQUE's installer passed on "relationship").

   After the copy, re-hash `code\` and compare. Write the pin line into `pin\`. Dry-run by default.
6. **`transport-task.xml` or `install-sender-task.ps1`**: the transport task definition, running as jarvis-sender with `-I`, an explicit `--queue`, and "run whether logged on or not". NOT registered. Kenneth registers it, and only after regate 7 SHIP plus his promote.
7. **`README.md`**:
   - Kenneth's ordered steps, each marked elevated or not, interactive or not. Include the one-time Chrome sign-in to Gmail as jarvis-sender: `runas /user:jarvis-sender` with `--user-data-dir=<send root>\chrome`.
   - Rollback.
   - The residuals, stated plainly: lionelke is a local admin, so an ELEVATED agent defeats this (agents don't elevate today, and UAC is not a boundary); SHU policy may forbid local accounts, with the SYSTEM-task fallback from the 10-26 proposal; RAM of about 400-600 MB while a send runs.
   - Whether this also satisfies ultron's wording "run unattended agents as a separate low-privilege Windows user", or what it leaves open. That is for ultron to rule on.
8. **Tests** (`test_sender_principal.py`, offline, temp dirs only): promote's digest and pin-line gate (exact-line match, a prose decoy refused), the data-root refusal (a data root inside the send root), the `.pth` allowlist check, and a PS parse check of every .ps1.

## Hard limits
- Do not create a user, change an ACL, grant a right, register a task, elevate, touch any Chrome profile, download anything, send anything, or run `--live`, `manifest --write` or the arm variable.
- Write only inside `os/forge/sender-principal/`.
- PowerShell 5.1, ASCII only (PS 5.1 reads BOM-less files as ANSI). Write files with the Write tool; the repo's escape-guard hook blocks backslash escapes in heredocs.
- Never self-certify security. This kit goes to ultron as its own gate, so end your report with the surfaces ultron must audit.

Report: what you built, test results, every open question (above all, what preflight says about SHU policy), and the patch's summary.
