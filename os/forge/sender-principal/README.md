# Sender principal (the M fix) -- STAGED kit, nothing applied

**From:** stark for ANVIL, 2026-11-20 (track B of "ok do both in parallel"). **Brief:** `os/forge/routed/2026-11-20-stark-sender-principal-build.md`. **Design:** `os/forge/proposals/2026-10-26-sender-principal.md`. **Gate:** ultron audits this kit as its own surface. Nothing here self-certifies.

**Status.** No user exists, no ACL changed, no right granted, no task registered, no patch applied. Every script is a dry run unless Kenneth passes `-Apply`. The st-autosend code split ships as a patch file that ANVIL lands after regate 7.

## What it does

Under one Windows user (`SHU\lionelke`), nothing on disk is unforgeable by an agent's shell. Six regates of command-text guards have not converged (regate 6, "What I could not resolve" item 3). This kit moves the SEND lane to a separate standard local user, `jarvis-sender`, running from a send root that lionelke cannot write:

| `C:\ProgramData\jarvis-sender\` | holds | jarvis-sender | lionelke | Admins, SYSTEM |
|---|---|---|---|---|
| `code\` | the promoted copy of PINNED + MANIFEST.json | Read & Execute | Read & Execute | Full (owner Admins) |
| `pin\` | `st-autosend-pin.txt`, `python-pin.json`, `promoted.json` | Read & Execute | Read & Execute | Full |
| `python\` | the sender's own CPython 3.11.15 + websockets 15.0.1 | Read & Execute | Read & Execute | Full |
| `bin\` | this kit, installed (every later elevated run uses this copy) | Read & Execute | Read & Execute | Full |
| `state\` | the ledger, KILLSWITCH, run.lock | Modify | **none** | Full |
| `chrome\` | `kenneth-lionel73\`, the sender's Chrome profile (cookies DPAPI-bound to jarvis-sender) | Modify | **none** | Full |
| `receipts\` | `last-run.json`, `digest-<day>.md`, `task.log` | Modify | Read & Execute | Full |

Agents keep running as lionelke. A new digest reaches `code\` only when Kenneth runs `promote.ps1`. An agent edit to the repo copy never reaches a live send, and a forged pin in the repo counts for nothing: the send-root copy reads its pin only from `pin\`.

**Departures from the brief, each deliberate:**
- jarvis-sender gets Read & Execute, not Modify, on `code\`, `pin\` and `python\`. A sender that can rewrite what it runs, or the pin it checks, turns any compromise of the send process into a persistent one.
- `receipts\` is added. lionelke can't read `state\`, so without it nobody can see lane health or the morning digest.
- `bin\` is added. The kit scripts in the repo are agent-writable, and Kenneth runs them elevated. After the first verified run, the elevated copies live where no agent can edit them.
- The repo grants are Read + Write without Delete, not Modify. The code writes in place: `mark_sent.write` calls `write_text`, and `register_outcome` opens in `"a"` mode.
- The Chrome user-data-dir is `chrome\kenneth-lionel73`, not `chrome\`. That's `transport.PROFILES / PROFILE_SLUG`, unchanged.

## Files

| File | What |
|---|---|
| `preflight.ps1` | Read-only, non-elevated: can this box host it? GO / UNKNOWN / BLOCKED per check. |
| `setup-sender.ps1` | Elevated, dry-run by default. Steps User, Rights, Root, Python, Kit, RepoGrants. `-Rollback` prints the undo. |
| `promote.ps1` | Elevated, dry-run by default. Copies exactly the PINNED set into `code\` behind the digest and exact-line gate. |
| `install-sender-task.ps1` | Elevated, dry-run by default. The transport task as jarvis-sender. Registers it DISABLED only with `-Apply`. |
| `sender-kit.ps1` | Shared functions: the PINNED text parser, the digest, the audit-line match, LSA rights, ACL checks, the interpreter pin. |
| `st-autosend-code-data-split.patch` | The code/data split for `os/forge/st-autosend`, staged for ANVIL. |
| `patch/sender_layout.py` | The patch's one new file, kept beside it so it is testable. |
| `patch/make_patch.py` | Rebuilds the patch on a newer base from anchored edits. It writes copies, never in place. |
| `test_sender_principal.py` | Offline tests in temp dirs. `SENDER_E2E=1` adds the end-to-end class. |

## Preflight on this box (2026-11-20 23:12, run read-only)

**VERDICT: UNKNOWN. Three checks can't be settled from a non-elevated shell, and none is BLOCKED.**

- **Unknown: SHU policy.** The box is Entra-joined, not AD-domain-joined (tenant Seton Hall University). It is Intune-enrolled and SCCM co-managed (`MS DM Server`, `WMI_Bridge_SCCM_Server`). No Intune LocalUsersAndGroups, UserRights or LAPS policy is visible. One precedent: `CodexSandboxOffline` and `CodexSandboxOnline` are local accounts created 2026-10-02 and still enabled. That shows policy has not removed locally created accounts. It says nothing about whether creating one alerts SHU's EDR. Only SHU IT can answer that.
- **Unknown: password policy.** Max password age is 42 days. setup sets PasswordNeverExpires. If Intune overrides it, the stored task password expires and the task fails closed.
- **Unknown: "Log on as a batch job".** Reading it needs an administrator (LSA returned Access denied, as expected). setup reads and grants it elevated. Re-check a day later: Intune or SCCM can rewrite user rights on sync.
- **GO checks.** `DisableDomainCreds=0`, so Task Scheduler can store the password. Task Scheduler is Auto/Running. Secondary Logon is Manual, which is enough for runas. WDAC user-mode is off, Smart App Control is off, and no AppLocker Exe rules are enforced. Chrome is installed machine-wide with no blocking Chrome policy (RemoteDebuggingAllowed and DeveloperToolsAvailability unset). The send root does not exist yet. The interpreter source is clean: no .pth or customize file outside site-packages, no links. The websockets RECORD is present. RAM: 2383 MB free of 15817 MB. C: has 22.8 GB free.
- **Info.** This shell runs at medium integrity. lionelke is in BUILTIN\Administrators, deny-only in this token (the UAC split token). Residual 1 applies.

## The sender's interpreter: option (a), justified

**Choice: (a).** Copy the local uv CPython **3.11.15** tree plus websockets **15.0.1** into `python\`. Hash every file into `pin\python-pin.json`. Nothing is downloaded.

- **It is the interpreter the lane is validated on.** The suite runs 137/137 on it, and ultron's regates measured it.
- **(b) can't keep 3.11.** CPython's security-only releases ship as source only, so python.org's last Windows binaries for 3.11 are 3.11.9. That would downgrade the interpreter, or move it to a minor version the lane has never run on. Checker should confirm this before the regate.
- **(b) also needs a download.** That download needs Kenneth's go and a hash to trust, and I can't verify one without downloading.

**How it is built** (`setup-sender.ps1 -Step Python`):
- **What is copied.** Every interpreter file except all `__pycache__`, `site-packages`, `Scripts`, `include`, `libs`, `tcl`, `Lib\test`, `idlelib`, `tkinter`, `turtledemo` and `ensurepip`. That is 700 files, 33.9 MB.
- **websockets.** All 51 files are checked against `websockets-15.0.1.dist-info\RECORD`.
- **Refusals.** The step refuses any link in the source tree, and any `.pth` or `sitecustomize.py`/`usercustomize.py` outside site-packages.
- **`python311._pth`.** It holds `DLLs`, `Lib` and `Lib\site-packages`, with no `import site` line. With a `._pth` file present, Windows CPython never imports `site`, so no `.pth` file can run at all.
- **No execution.** The script never runs the copied interpreter. An elevated run of an interpreter copied from a lionelke-writable tree would be agent code running as admin.

**Measured on a temp copy (2026-11-20):**
- `python.exe -I` *without* `-S` reports `no_site=1 isolated=1 no_user_site=1 ignore_env=1`.
- `sys.path` is exactly `python\DLLs`, `python\Lib` and `python\Lib\site-packages`.
- A `.pth` planted in `Lib\site-packages`, written to create a marker file, did **not** run.
- websockets imports from the tree.
- `Test-KitPythonTree` flags the plant as both a `.pth` file and hash drift, and is clean once it is removed.

**At run time** (the patch, `sender_layout.sender_python_problems`), send-next refuses to start unless all of these hold:
- `sys.prefix` is `<root>\python`;
- `-I` is in force, with no user site and no `PYTHON*` variables;
- `site` is off, the `._pth` holds no import line and no path outside the interpreter;
- no `.pth` in site-packages is outside the allowlist, which is empty;
- there is no `sitecustomize`/`usercustomize` file and no `__pycache__` anywhere under the prefix.

The interpreter pin uses run.py's `venv-pin.json` schema and covers every file. Copied into the repo as `os/forge/st-autosend/venv-pin.json`, it falls under the one MANIFEST digest. Then run.py's existing `venv_problems` and `origin_problems` check every interpreter file on every run. `promote.ps1` refuses unless the pinned `venv-pin.json` describes this send root's interpreter and equals `pin\python-pin.json`.

## The code/data split (`st-autosend-code-data-split.patch`)

**Problem.** Every module derives its repo root from its own file: `policy.REPO = HERE.parents[2]`, `writethrough.REPO`, and in the pinned gates `score.REPO`, `send_day.ROOT`, `mark_sent.REPO` and `_lib.REPO`. A copy in `C:\ProgramData` would look for the outbox, contacts and outcomes under ProgramData. The design keeps two roots:
- **CODE.** Where the pinned files are: the repo, or `<root>\code`. Every gate, `confirmed-claims.json`, the manifest and the import fence hang off it.
- **DATA.** The repo that holds `areas\network\{outbox,contacts,learning}`, plus the outreach scorer's `os\career\small-firm-2027\research\firms-ranked.json`.

**`sender_layout.py` (new, pinned)** decides the layout once at import, from where the file sits:
- **send-root mode** applies only when the code root is a folder named `code` beside a `pin\` folder. The repo copy's code root is `JARVIS`, so it can never enter send-root mode.
- **`JARVIS_DATA_ROOT`** is read only in send-root mode, where it is required. It is refused if it is unset, relative, UNC or a device path, missing, not a JARVIS repo, inside the send root, or containing the send root. Set in repo mode to anything but the repo, it is refused too.
- **The ledger directory** is still derived from the file's location, never from an environment variable (ultron 10-22 P2-1).

**Edits to the five files:**

| File | Edit |
|---|---|
| `policy.py` | Loads `sender_layout` by exact path (RG6-P1-2 style). `DATA` is added; CONTACTS, OUTBOX, SUPPLY and OUTCOMES hang off it. In `_get`, one line re-points each gate family's data globals at DATA right after the gate loads. |
| `run.py` | `sender_layout.py` added to PINNED. A relative `--queue` resolves under DATA. See the list below the table. |
| `writethrough.py` | Loads `sender_layout` by exact path (a bad layout exits before any write). Installs the data fence, rebinds mark_sent's data globals, and writes contacts under DATA. |
| `transport.py` | `PROFILES` comes from the layout: browser-use-agent in repo mode, `<root>\chrome` in the send root. |
| `ledger.py` | `LIVE_DIR` comes from the layout: `%LOCALAPPDATA%` in repo mode, `<root>\state` in the send root. |

In send-root mode, run.py also:
- reads the pin only from `<root>\pin\st-autosend-pin.txt`, as one exact line;
- installs a data-import fence beside the pinned-import fence;
- adds the sender-interpreter check to `code_problems`, and a data-access check to preflight;
- refuses to start `send-next` on a wrong interpreter;
- keeps `status` working when lionelke can't read the ledger;
- refuses `manifest --write`;
- writes `receipts\digest-<day>.md` and `receipts\last-run.json`.

**Rebinding rules** (`rebind_data`):
1. Any top-level str/Path global in a pinned module that lies under `<code>\areas` moves to `<data>\areas`.
2. `os/career/outreach/score.py`'s `REPO` moves to DATA. Today it is used only for data: OUTBOX, CONTACTS, and `firms-ranked.json` at call time. `test_sender_principal.ScoreRepoIsDataOnly` fails the day score.py uses REPO for code.

Nothing else moves. `mark_sent.REPO` and `send_day.ROOT` stay the code root, because they feed code paths: send_day's `CLAIMS_OK`, and mark_sent's lazy `snapshot`/`connect` imports. Those two modules are not pinned, so they are not in `<root>\code`, and they never run as jarvis-sender (RG6-P3-1 closes by construction in the send root).

**Measured:**
- **Repo mode is behaviour-neutral.** On mirrored trees, `test_st_autosend.py` runs 137/137 and `test_regate6_origin.py` 26/26 both before and after the patch.
- **The patch file is sound.** `git apply --check` passes against the live st-autosend files (the base hashes are in the patch header). make_patch output matches the applied patch byte for byte.
- **Send-root mode works end to end.** See Tests.

## Repo grants (mapped from the code)

| Repo path | jarvis-sender | Why (code) |
|---|---|---|
| `areas\network\outbox` (recursive) | Read & Execute | `run.queue_path`, `other_live`, `other_owner_index` (`**/*.json`, `*/*.md`), `policy.SUPPLY` |
| `areas\network\contacts` (the folder) | Read & Execute | `policy.contact`, outreach `score.contact_fm` / `_crm_df` glob |
| `areas\network\contacts\*` (files, inherit-only) | Read + Write | `mark_sent.write` (`write_text` in place; no create, no rename, no delete) |
| `areas\network\learning\outcomes.jsonl` | Read + Write | `policy.outcome_rows`; `mark_sent.register_outcome` (`open("a")`) |
| `os\career\small-firm-2027\research` (recursive) | Read & Execute | outreach `score._small_firm_ids` reads `firms-ranked.json`; `load_json` returns `[]` silently when unreadable |
| repo root, `areas`, `areas\network`, `areas\network\learning`, `os`, `os\career`, `os\career\small-firm-2027` | Read Attributes (this folder only) | `resolve()`, `is_dir()`, `mkdir(exist_ok=True)` below them |

The lane writes no "outbox receipts" in the repo: the only `*.receipt.jsonl` files there are OUTCRY's SHU Outlook lane. The lane's own digest stays off-repo (Class A), in `<root>\receipts`.

**Fragility.** A tool that replaces `outcomes.jsonl` by write-then-rename drops its ACE. `mark_reply.py` rewrites it in place, which keeps the ACE. If the ACE is lost, the patched preflight refuses with `data access: ...` and `setup-sender.ps1 -Step RepoGrants -Apply` restores it.

## Kenneth's steps, in order (none done)

| # | Who / how | Step |
|---|---|---|
| 1 | Kenneth, **not elevated**, non-interactive | `powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\sender-principal\preflight.ps1`. Read every UNKNOWN. **Ask SHU IT** whether a local account is allowed on this managed device, and whether creating one alerts. If anything says BLOCKED, stop and see Rollback / fallback. |
| 2 | Kenneth, not elevated | `Get-FileHash os\forge\sender-principal\*.ps1` and compare each value with **ultron's gate report as you read it in the session**, not with a file. These scripts sit in the repo, which agents can edit, and you are about to run them as admin. |
| 3 | Kenneth, **ELEVATED**, dry run | `setup-sender.ps1` with no flags. Read the plan: every icacls command is printed exactly as it will run. |
| 4 | Kenneth, **ELEVATED, interactive** (types the jarvis-sender password twice, 16+ chars, keep it in your password manager) | `setup-sender.ps1 -Apply`. Steps run in order: User, Rights, Root, Python, Kit, RepoGrants. Each one verifies itself, and the ACLs are read back and compared. |
| 5 | Kenneth, **ELEVATED**, the next day | `C:\ProgramData\jarvis-sender\bin\setup-sender.ps1 -Step Rights` (dry). `[have]` means Intune/SCCM did not revert the batch right. Then `setup-sender.ps1` (dry): every step should read `[have]` / `[ok]`. |
| 6 | Kenneth, **not elevated, interactive**, as jarvis-sender | **One-time Chrome sign-in.** `runas /user:%COMPUTERNAME%\jarvis-sender "\"C:\Program Files\Google\Chrome\Application\chrome.exe\" --user-data-dir=C:\ProgramData\jarvis-sender\chrome\kenneth-lionel73 --no-first-run --disable-sync https://mail.google.com"`. Sign in to **kenneth.lionel73@gmail.com in the Gmail page only** (don't turn on Chrome sync), then close every Chrome window. The first runas also creates `C:\Users\jarvis-sender`. |
| 7 | JARVIS/ANVIL, not elevated | Copy `C:\ProgramData\jarvis-sender\pin\python-pin.json` to `os\forge\st-autosend\venv-pin.json`. After **regate 7 is SHIP**, ANVIL lands the patch ("Landing the patch"). **ultron** then gates this kit plus the patch plus that venv-pin, and writes `st-autosend-pin: <digest> SHIP`. Kenneth runs `run.py manifest`, checks the digest is ultron's, then `run.py manifest --write`, per regate 6's go-live order. |
| 8 | Kenneth, **ELEVATED** | `C:\ProgramData\jarvis-sender\bin\promote.ps1 -Digest <ultron's digest> -Audit <repo>\os\forge\audits\<that audit>.md` (dry: `GATE: PASS`), then the same with `-Apply`. |
| 9 | Kenneth, not elevated, **interactive**, as jarvis-sender: a supervised dry check | `runas /user:%COMPUTERNAME%\jarvis-sender "cmd /d /k set JARVIS_DATA_ROOT=C:\Users\lionelke\Downloads\JARVIS&& C:\ProgramData\jarvis-sender\python\python.exe -I -S -B C:\ProgramData\jarvis-sender\code\os\forge\st-autosend\run.py status"`. Expect `layout : send-root`, `audit pin : OK`, `code : OK`. This also proves that application control lets a standard user run python.exe from ProgramData. Then the same with `check --queue <the live queue>`. |
| 10 | Kenneth, **ELEVATED, interactive** (schtasks asks for the password) | `C:\ProgramData\jarvis-sender\bin\install-sender-task.ps1 -Queue <the live queue>` (dry: `Ready to register.`), then with `-Apply`. The task is registered **disabled**. |
| 11 | Kenneth | Before enabling: the rest of ultron's go-live order (T6/T7 probe), and the RG1-1 edit (take `kenneth-lionel73` out of the shared browser-use access groups). Then `schtasks /Change /TN "\JARVIS\st-autosend-sender" /ENABLE`, and watch `C:\ProgramData\jarvis-sender\receipts\last-run.json` and `task.log`. |
| 12 | JARVIS | Point the morning brief (`bin/agents/daily-brief.ps1`, which runs `run.py digest` against the repo-mode ledger) at `C:\ProgramData\jarvis-sender\receipts\digest-<day>.md`. |

Later promotions repeat step 8 only, plus ultron's re-pin. A change to the kit itself repeats steps 2 to 4 (`-Step Kit`).

## Landing the patch (ANVIL)

1. After regate 7 lands, compare the five base hashes in the patch header with the live files. If they match, run `git -c core.autocrlf=false apply os/forge/sender-principal/st-autosend-code-data-split.patch`. This account's global `core.autocrlf=true` would otherwise write CRLF into pinned files (measured).
2. If they don't match, rebuild: `python os/forge/sender-principal/patch/make_patch.py --base os/forge/st-autosend --out <scratch>/split`. A moved anchor stops the build and names the edit. Fix that one anchor, then copy the six files in.
3. Run `test_st_autosend.py`, `test_regate6_origin.py` and `SENDER_E2E=1 test_sender_principal.py`. The digest moves, so ultron re-pins.
4. A latent dependency, found by this kit's E2E. A meta_path finder that runs `import importlib.machinery` inside `find_spec` re-enters itself until RecursionError if nothing has loaded that module yet. It happened in the write-through child, and `sender_layout` now imports it at module top and refuses re-entry. regate 7's `run._PinnedImportFence.find_spec` uses the same pattern. It is safe today only because run.py's top-level imports (asyncio and friends) happen to load `importlib.machinery` before `install_import_fence()` runs (measured on 3.11.15 `-I -S`). Hoist that import to module top.

## Rollback

`setup-sender.ps1 -Rollback` prints it with the real SIDs. In order, elevated:
1. `schtasks /End` and `/Delete /TN "\JARVIS\st-autosend-sender" /F`.
2. `icacls <path> /remove:g *<jarvis-sender SID>` for each repo grant.
3. Revoke the batch right: `. C:\ProgramData\jarvis-sender\bin\sender-kit.ps1; Revoke-KitLogonRight '<PC>\jarvis-sender' 'SeBatchLogonRight'`.
4. Copy `state\ledger.jsonl` somewhere you keep. It is the record of every auto-send: Class A, never into the repo.
5. `Remove-LocalUser jarvis-sender`, and remove its profile (`Win32_UserProfile`).
6. `Remove-Item C:\ProgramData\jarvis-sender -Recurse -Force`.

The patched lane needs no change: without a send root it runs in repo mode, exactly as before. A bad promotion undoes itself without any of this: rename `code\` aside, rename `code.prev-<ts>` back, and restore `pin\st-autosend-pin.txt.prev-<ts>`.

**Fallback if SHU forbids local accounts** (10-26 proposal): an admin-owned send root plus the task running as SYSTEM. It is weaker, because SYSTEM is an admin principal and every SYSTEM process is in scope. It still keeps the pin, code, ledger and session out of reach of a medium-integrity agent shell. That needs changes to this kit: the task principal, and `chrome\` owned by SYSTEM. Not built.

## Residuals, stated plainly

1. **lionelke is a local administrator.** An ELEVATED agent process defeats every ACL here. UAC is not a Microsoft security boundary. Agents don't elevate today, because elevation needs a consent prompt. Only a standard-user daily account closes this.
2. **SHU policy may forbid local accounts, or alert on them.** Preflight can't settle it (see above). Fallback: the SYSTEM task.
3. **RAM.** A send run adds a second logon session plus a headless Chrome: about 400-600 MB while it runs. Preflight saw 2.4 GB free.
4. **The DevTools port is a window during every send.** The transport launches Chrome with `--remote-debugging-port=0`. CDP has no authentication, and Windows loopback is not per-user. While a send runs, a lionelke process that finds the port (one pass over the ephemeral range takes about a second) can drive jarvis-sender's signed-in Gmail for the length of the run. `DevToolsActivePort` sits in `chrome\`, which lionelke can't read, but a scan doesn't need it. The fix is a transport change: `--remote-debugging-pipe` over inherited handles. That is not in this kit, because it needs a Chrome run to test, and this kit touches no Chrome profile. **This needs a ruling before the unattended arm.**
5. **The interpreter copy is only as clean as its source today.** The uv tree is lionelke-writable. The kit refuses startup hooks, links and RECORD mismatches, but it has no outside reference for the stdlib bytes. Before the regate, diff `python\` against the python-build-standalone 3.11.15 archive. That is a download, so it is Kenneth's or ultron's call.
6. **lionelke-side Gmail sessions still exist.** The drafter's lionelke-side `kenneth-lionel73` profile on 9222 stays signed in to the same mailbox, and RG1-1 still puts it in every browser-use access group. Any agent can send from that session without touching this lane. The principal protects the integrity of the auto-send lane, not the mailbox.
7. **Data is still agent-writable, by design.** That covers the queue, contacts, outcomes, `supply.json` and `firms-ranked.json`. The gates decide what goes out; the principal makes the code and the pin trustworthy, not the data. An agent can also hold the lane up (a broken queue, outcomes rows that move the kill condition).
8. **OUTCRY's enrichments are skipped for auto-sends.** In the send root, `mark_sent`'s `snapshot.ensure_body` and `connect.freeze` don't run, because they aren't promoted, by design. The outcomes row is still written. OUTCRY needs a lionelke-side backfill, or the two modules get pinned (RG6-P3-1). If they are pinned, their own REPO uses must be reviewed against `rebind_data`.
9. **The trust anchor is Kenneth reading ultron.** The `-Digest` Kenneth types, and the kit hashes in step 2, must come from ultron's report as he reads it. The audit file and MANIFEST.json are agent-writable consistency checks.
10. **Receipts are readable by lionelke.** `digest-<day>.md` holds recipients and full text. That is the same data lionelke already holds in the outbox queue. It is off-repo, never pushed.
11. **Task Scheduler stores jarvis-sender's password** as an LSA secret. An administrator can extract it, which is residual 1 again. `receipts\task.log` grows by about 40 KB a day with no rotation.

## Does this satisfy ultron's "a separate low-privilege Windows user"?

**For ultron to rule.** What it does: the process that holds the Gmail session and decides to send now runs as a standard user. Its code, interpreter, pin and ledger sit where a medium-integrity lionelke shell can't write, and its session is DPAPI-bound to that user. That is regate 6's go-live step 6 recommendation ("the M fix first").

What it leaves open:
- the agents themselves still run as lionelke, a local admin at medium integrity, so the stronger reading ("run unattended *agents* as a separate low-privilege user") is not met;
- the CDP window (residual 4);
- the lionelke-side session on the same mailbox (residual 6);
- the admin residual (residual 1).

## Open questions

1. **SHU IT:** is a local account allowed on this Entra/Intune/SCCM device, and does creating one alert? (Preflight: UNKNOWN.)
2. **Intune/SCCM:** do they rewrite `SeBatchLogonRight`, or override PasswordNeverExpires (max age is 42 days)? Step 5 checks the first.
3. **The live `--queue`:** the task needs one fixed path. run.py refuses `send-day\*`, and the E-Club packs are dated folders. Is it `areas\network\outbox\career-autopilot\autopilot-queue.json` (which test_st_autosend uses) or another file? OUTCRY/ANVIL decide.
4. **CDP:** pipe transport before the unattended arm, or accept the window? (ultron)
5. **The drafter's lionelke-side `kenneth-lionel73` session:** keep it (residual 6) or retire it?
6. **OUTCRY's skipped enrichments:** backfill, or pin `snapshot`/`connect`?
7. **Interpreter provenance:** download the python-build-standalone 3.11.15 archive to diff against?
8. **Morning brief:** JARVIS to read `receipts\digest-<day>.md` (step 12).

## What ultron must audit

1. **`setup-sender.ps1` + `sender-kit.ps1`, the privileged steps.**
   - Account creation and the password handling.
   - The LSA P/Invoke grant.
   - The root created with its final DACL in one call.
   - The icacls sequence, and the owner and squat checks (C:\ProgramData lets Users create folders).
   - The ACL read-back.
   - The repo grants: exactly these paths, Read + Write without Delete.
   - Elevated-script hygiene: tools called by full System32 path (Git's `/usr/bin` shadowed `whoami.exe` here), no repo code executed, the copied interpreter never run.
2. **`promote.ps1`.**
   - The PINNED text parser and its fail-closed grammar.
   - The PowerShell digest's equivalence to `run.py manifest` (measured equal on the live repo).
   - The exact-line audit match and the decoys.
   - The venv-pin coupling.
   - Read-once/write-the-same-bytes, the staging swap, the pin write.
   - Task disable/enable and the lock check.
   - `-Apply` only from `bin\`.
3. **`install-sender-task.ps1`.**
   - The cmd.exe line: quoting, the `set` injection surface, refused characters, `/d`, `-I -S -B -X`.
   - LogonType Password and LeastPrivilege.
   - The default task security descriptor: who can read or modify `\JARVIS\st-autosend-sender`.
   - Queue validation.
4. **The patch.**
   - `sender_layout.resolve`: mode from location only, the data-root refusals.
   - `read_pin`.
   - `rebind_data` and the `REPO_IS_DATA` table.
   - `DataImportFence`, `sender_python_problems`, `data_access_problems`.
   - The receipts.
   - The `pin_state` send-root branch.
   - The writethrough child under send-root.
5. **The interpreter.**
   - `._pth` semantics.
   - The exclusions and the RECORD check.
   - The full-tree pin carried in `venv-pin.json`.
   - Provenance (residual 5).
6. **The boundary as a whole.**
   - What jarvis-sender can reach and what lionelke can reach.
   - The CDP window (residual 4).
   - Lionelke-side sessions (residual 6).
   - Whether it meets the regate-6 wording.
7. **Distribution.**
   - The kit is agent-writable in the repo until `-Step Kit`.
   - The step-2 hash check against ultron's report.

## Tests

`python os/forge/sender-principal/test_sender_principal.py`, and with `SENDER_E2E=1` for the end-to-end class.

**The fast set covers:**
- PS 5.1 parse of every .ps1, ASCII-only kit files, and no system tool called through PATH.
- promote's gate: pass, wrong digest, nine prose decoys, audit location and name, MANIFEST drift, PINNED/MANIFEST mismatch, four unparseable PINNED shapes, a missing pinned file, a real `-Apply` into a temp root (exact file set, exact pin bytes, a second promote), a held ledger lock, the venv-pin coupling, and the PowerShell digest against Python's on the live repo.
- Layout: repo mode, send-root mode, eleven data-root refusals, an incomplete root.
- `read_pin` exact-line cases, `rebind_data` (including what must NOT move), the data fence, receipts, data access.
- The sender-interpreter rules.
- score.py's REPO uses.
- The task command line, run through cmd.exe with a dummy variable, the XML, and the queue refusals.
- The patch file.

**The E2E class:**
1. Builds a temp interpreter with setup, promotes the patched lane, and runs `status` in send-root mode.
2. Proves a forged repo pin counts for nothing.
3. Runs `check` against the real repo's data (read-only) and compares it line by line with the repo lane.
4. Runs a write-through into a temp data root with modules planted that must never run.
5. Checks the layout refusals and the `manifest --write` refusal.
6. Runs the venv python on the promoted code.
7. Runs the installer's verification, and a tamper it must catch.
