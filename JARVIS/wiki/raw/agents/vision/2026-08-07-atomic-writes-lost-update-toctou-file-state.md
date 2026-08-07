---
agent: vision
query: Atomic writes and lost-update/TOCTOU races on file-backed state stores — why whole-file read-modify-write is a race even when the write is os.replace-atomic, and the lock/CAS/append-only designs that fix it
date: 2026-08-07
mode: concept
domain: cs-fundamentals
top_finding: Atomic replace protects the *write*, never the *transaction* — the race window is read→modify→write and rename(2) closes none of it. Worse on Windows, where the guarantee people cite doesn't exist: Python's own docs source it to "(this is a POSIX requirement)", `os.replace`/`fs.rename` both land on `MoveFileExW`, and Microsoft's MoveFileEx page never uses the word atomic. And the runtimes disagree on append: libuv opens `'a'` with FILE_APPEND_DATA (kernel-resolved offset), while .NET/PowerShell `File.AppendAllText` opens OPEN_ALWAYS+GENERIC_WRITE and seeks — so JARVIS's agent-bus.jsonl has two writers with different append semantics, and only the PowerShell side retries.
applies_to: [jarvis, auctus, alt-ego]
connects_to: [jarvis, alt-ego, auctus-systems-and-ops, supabase, propsignal-ai, 2026-07-30-shape-validation-at-trust-boundaries, 2026-06-17-concurrency-models-threads-vs-event-loop, 2026-06-14-transaction-isolation-levels-postgres-write-skew, 2026-06-10-idempotency-keys-safe-retries]
---

# Atomic Writes and Lost-Update / TOCTOU Races on File-Backed State Stores

VERIFY: (1) `.NET`/PowerShell append (`File.AppendAllText`, used by `bin/agents/_message.ps1:_Append-Bus`) opens `FileMode.Append` as **OPEN_ALWAYS + GENERIC_WRITE**, not `FILE_APPEND_DATA` — so it is a seek-then-write, not a kernel-atomic append, unlike libuv's `'a'`. (2) `jarvis-ui/apps/web/app/api/flag-answer/route.ts:216-219` appends to `runtime/agent-bus.jsonl` with a **bare `catch {}` and no retry**, so a transient sharing/lock collision with a concurrently-running PowerShell agent silently drops Kenneth's decision relay to that agent while the response still reports success for the others. (3) `bin/agents/_runner.ps1` per-agent mutex is **scan-then-create** (`:235` enumerate → `:316` `Set-Content $MyLock`) — a textbook TOCTOU, not an atomic acquire; this is the mechanism behind the 2026-07-31 three-concurrent-extro incident.

## Mode

**concept** — this is a CS-fundamentals brick Kenneth has now been bitten by four separate times (network decisions.json silent-reset, deals.json rename drop, deals.json BOM wipe, revengine per-process rate limit), and each fix was local. This brief names the single class underneath all four so the next one is recognized before it ships. It carries dossier density on the Windows/Win32 half because that is where the folklore is wrong and where his entire fleet runs.

## Answer

`os.replace` / `fs.rename` gives you exactly one guarantee: **no reader ever observes a partially-written file.** It gives you **zero** guarantee that the bytes you wrote were computed from the current state of that file. The race lives in the gap between the read and the write, and an atomic write at the end of that gap makes the corruption *more* durable, not less — you have atomically committed a stale snapshot over someone else's committed work. This is CWE-362 (race condition) in general and CWE-367 (TOCTOU) specifically: "the product checks the state of a resource before using that resource, but the resource's state can change between the check and the use in a way that invalidates the results of the check" [7].

Two things make it worse than the textbook version. First, **the atomicity guarantee everyone cites is a POSIX guarantee and Kenneth's fleet doesn't run on POSIX.** Python's own docs hedge it explicitly — "the renaming will be an atomic operation (**this is a POSIX requirement**)" [3] — and CPython's `internal_rename` on Windows is `MoveFileExW(src, dst, MOVEFILE_REPLACE_EXISTING)` [4], while Microsoft's MoveFileEx reference page never uses the word "atomic" anywhere [5]. Node reaches the same syscall: libuv `fs__rename` is one line, the identical `MoveFileExW` call [10]. Second, **the amplifier**: a lost update destroys one concurrent edit; a lost update whose *read* silently degraded to empty destroys the whole file. That is precisely the 2026-08-02 `readDecisions()` bug and the deals.json BOM wipe — both already documented in `[[2026-07-30-shape-validation-at-trust-boundaries]]`.

The fix ranking is not close. **Stop doing whole-file read-modify-write.** Append-only log + derived projection (which agent-bus.jsonl already is) has no lost-update window by construction. Where you must mutate, use a real CAS or a real OS-level lock — and on Windows the OS-level lock is `CreateFile` with `CREATE_NEW` or `dwShareMode=0`, which is a kernel test-and-set, not a scan-then-create in userspace. For anything with more than one writer and any real value, the correct answer is a database; that is the whole argument for finishing Alt. Ego's flat-file→Supabase migration before beta.

## How it works

### Three guarantees people collapse into one word

| Guarantee | What it means | What provides it | What it does *not* stop |
|---|---|---|---|
| **No torn read** | A concurrent reader sees the old file or the new file, never half | `rename(2)` over the target | Lost updates |
| **Durability** | Data survives power loss | `fsync()` on the file **and the containing directory**; SQLite's whole rollback-journal dance exists for this [8] | Lost updates |
| **No lost update** | Your write was computed from the state you're overwriting | A lock, a CAS, or an append-only design | Nothing — this is the one that's missing |

Temp-file + rename buys you the first. Most codebases stop there and believe they bought the third.

### Why the RMW window is the actual bug

```
P1: read  {a:1}          ─────────────────────────┐
P2:            read  {a:1} ──────┐                │
P2:                 write {a:1,b:2}  ← atomic ✓   │
P1:                                    write {a:1,c:3}  ← atomic ✓, b is gone
```

Both writes were atomic. Both succeeded. Both returned 200. `b` is unrecoverable. POSIX rename does exactly what it promises — "if newpath already exists, it will be atomically replaced, so that there is no point at which another process attempting to access newpath will find it missing" [2] — and that promise is orthogonal to the loss. MITRE's mitigation list opens with the right instruction: "the most basic advice for TOCTOU vulnerabilities is to **not perform a check before the use**," and then "ensure that locking occurs **before** the check, as opposed to afterwards" [7].

Note also the **event-loop version of this**, already established in `[[2026-06-17-concurrency-models-threads-vs-event-loop]]`: "single-threaded" does not save you. Every `await` in a Next.js route handler is a yield point, so two concurrent requests inside *one* Node process interleave their read and write exactly as two processes would. Node's own docs say it outright: "The promise APIs use the underlying Node.js threadpool… **These operations are not synchronized or threadsafe. Care must be taken when performing multiple concurrent modifications on the same file or data corruption may occur.**" [6]

### The Windows layer — where the folklore breaks

**1. There is no documented atomic-replace guarantee.** `MOVEFILE_REPLACE_EXISTING` is described only as: "If a file named *lpNewFileName* exists, the function replaces its contents with the contents of the *lpExistingFileName* file, provided that security requirements regarding access control lists (ACLs) are met" [5]. No atomicity language. Both CPython [4] and libuv [10] call it and both inherit whatever NTFS actually provides. *(inference — NTFS is journaled and the replace is very probably atomic in practice on a local volume; the point is that **you have no contract**, so don't cite one in a design review.)*

**2. The kernel refuses to rename over an open handle.** From the IFS reference, verbatim: "**A file cannot be renamed if a file with the same name exists and has open handles**" [11]. That is the primary-source root cause of the deals.json rename drop. `ERROR_SHARING_VIOLATION` maps through libuv to `UV_EBUSY`, `ERROR_ACCESS_DENIED` to `UV_EPERM` [12] — which is exactly why the `RENAME_RETRY_CODES` set in `deals.ts`/`network.ts` (`EPERM, EACCES, EBUSY, EEXIST, ENOTEMPTY`) is correct rather than a shotgun.

**3. But it wasn't Node's own poll that caused it.** I tried to refute this and the source refutes the obvious story. libuv opens *every* file with all three share flags, with a comment saying why: "Here is where we deviate significantly from what CRT's `_open()` does. We indiscriminately use all the sharing modes, **to match UNIX semantics**. In particular, this ensures that the file can be deleted even whilst it's open" [10, `src/win/fs.c:499-512`]. `FILE_SHARE_DELETE` is what permits rename — Microsoft: "**Delete access allows both delete and rename operations**" [9]. So a Node reader does *not* block a Node rename. **.NET does.** `System.IO.File`'s read and append paths open with `FileShare.Read` — no `FILE_SHARE_DELETE` [13]. So the blocker is a non-Node handle: a PowerShell agent, Windows Search indexer, antivirus, or an editor. That reframes the fix: the retry loop is a mitigation, and the real reduction is fewer cross-runtime readers on the hot files.

**4. The escape hatch neither runtime uses.** Windows 10 RS1 (1607) added `FileRenameInformationEx` with `FILE_RENAME_POSIX_SEMANTICS`: "If `FILE_RENAME_REPLACE_IF_EXISTS` is also specified, **allow replacing a file even if there are existing handles to it**. Existing handles to the replaced file continue to be valid… Any subsequent opens of the target name will open the renamed file, not the replaced file" [11]. That is POSIX rename semantics on Windows. Neither CPython nor libuv uses it — both are still on plain `MoveFileExW`. *(Not actionable from JS/Python today without native interop; worth knowing the ceiling.)*

### Appends are not automatically safe either

POSIX gives a real guarantee: with `O_APPEND`, "the file offset shall be set to the end of the file prior to each write and **no intervening file modification operation shall occur** between changing the file offset and the write operation" [14]. That's what makes JSONL append-only logs safe under concurrency. But POSIX also warns: "This volume of POSIX.1-2017 **does not specify the behavior of concurrent writes to a regular file from multiple threads**, except that each write is atomic" [14].

On Windows the analogue is `FILE_APPEND_DATA`, and **the two runtimes in JARVIS disagree**:

- **libuv (Node):** `if (flags & UV_FS_O_APPEND) { access &= ~FILE_WRITE_DATA; access |= FILE_APPEND_DATA; }` [10, `src/win/fs.c:494-497`] — kernel resolves the offset at write time. Correct O_APPEND equivalent. ✅
- **.NET (PowerShell):** `SafeFileHandle.CreateFile` computes `fAccess` as `GENERIC_READ|GENERIC_WRITE` from `FileAccess` only, and then: `if (mode == FileMode.Append) { mode = FileMode.OpenOrCreate; }` [15]. **`FILE_APPEND_DATA` never appears.** It is `OPEN_ALWAYS` + `GENERIC_WRITE` + a seek to end. Two writers can resolve the same end offset. ❌

In practice .NET's restrictive `FileShare.Read` usually *serializes* the writers by making the second open fail rather than letting them interleave — so the observed symptom is a sharing violation, not silent overwrite. That converts a data-loss bug into a **retry-or-drop** bug, which is the shape JARVIS actually sees.

### The four designs that fix it, ranked

1. **Append-only log + derived projection.** No RMW window exists. Writers only append; readers fold. Compaction is a separate, single-writer, offline job. This is what `agent-bus.jsonl` is, and it's why the bus has never lost state the way `decisions.json` did.
2. **Compare-and-swap on content.** Read → hash the exact bytes → write only if the on-disk bytes still hash the same. Do **not** CAS on mtime: NTFS last-write timestamps are coarse and lazily updated, so two writes inside one tick are indistinguishable *(unverified — I did not find a primary Microsoft statement pinning current NTFS mtime granularity; treat as a reason to prefer content hashing, not as a measured number)*. CAS still needs the check-and-write to be atomic, which on a filesystem means it degenerates to (3) unless you accept a small residual window.
3. **A real OS lock.** On Windows the atomic acquire is `CreateFile(..., dwShareMode = 0, CREATE_NEW)`: "If this parameter is zero and CreateFile succeeds, the file or device **cannot be shared and cannot be opened again until the handle to the file or device is closed**" [9]. The kernel does the test-and-set — no userspace window. `CREATE_NEW` fails if the file exists, giving you a lock file with the same property. Hold the handle for the critical section; a hard-killed process drops the handle and the lock evaporates. Compare: a lock file you *create and then close* is only advisory and needs stale detection.
4. **Use a database.** SQLite's entire atomic-commit design exists because a filesystem gives you none of this: a rollback journal written and `fsync`'d *before* the data pages, coordinated by shared→reserved→exclusive file locks so that "there can only be a single reserved lock on the database file. Hence **only a single process can be attempting to write to the database at one time**" [8]. Kenneth is hand-rolling a worse version of this in TypeScript and PowerShell. Postgres just gives it to him — and `UPDATE … WHERE version = $expected` is CAS with a transaction under it (`[[2026-06-14-transaction-isolation-levels-postgres-write-skew]]`).

## How this applies to Kenneth's stack

### JARVIS — `recordDecision` still has an unguarded lost-update window (P2, open)

`jarvis-ui/apps/web/lib/network.ts` is now the best-defended file in the repo on the *read* side — `readDecisions()` throws on non-object root, on `.decisions` being an array/string, and on a populated file with no `.decisions` key, with a comment naming the deals.json wipe. That closed the *amplifier*. It did not close the *race*. `recordDecision` is:

```
:524  const snapshot = await readNetwork();
:548  const file = await readDecisions();     ← READ
:552  file.decisions[key] = {...}
:563  await writeDecisions(file);             ← WRITE
```

No mutex, no CAS. Two rapid clicks (or a click plus a retried fetch) in one Next.js process interleave at any `await` between `:548` and `:563` and the first verdict is atomically overwritten by the second. `[[2026-07-30-shape-validation-at-trust-boundaries]]` flagged this in its VERIFY block; it is still there. The cheapest correct fix is a **module-scope promise chain** serializing every `recordDecision` in-process — 5 lines — plus a content-hash CAS in `writeDecisions` for the cross-process case (dev server + prod build + any script). The file header currently asserts "One writer per file means no cross-process lock is needed"; that is true for *processes* and false for *concurrent requests*, and the comment should say so.

### JARVIS — `_runner.ps1` per-agent mutex is TOCTOU, and it has already fired

`bin/agents/_runner.ps1:235` enumerates `runtime\locks\${Agent}-*.lock` and exits if a live one exists; `:316` then writes `$MyLock`. Between those two points sits ~80 lines including two PerformanceCounter constructions and a wait loop that can sleep up to 900 seconds. **Two triggers entering that window both see no lock and both proceed.** The file's own comment records the outcome: "Observed 2026-07-31: three concurrent extro instances. The third rewrote the daily brief from a snapshot taken before the other two committed, so two of the three passes were destroyed and ~$21 bought one usable brief." That is the RMW race and the TOCTOU race in one incident.

Fix: acquire before you check, per CWE-367 [7]. Replace `Set-Content $MyLock` with a held handle:

```powershell
$lockFs = [System.IO.File]::Open($MyLock, 'CreateNew', 'Write', 'None')
```

`CreateNew` is the kernel test-and-set (`CREATE_NEW`), `'None'` share mode makes it exclusive [9], and holding the `FileStream` open for the run means a hard kill releases it automatically — which also deletes the need for the 4h-stale and PID-liveness heuristics that currently exist to clean up debris. Do the acquire **first**, then the fleet-cap counting.

Also note: `runtime/locks/vision-33952.lock` currently contains a UTF-8 BOM (`﻿vision 2026-08-07T12:21:10`). Harmless here — nothing parses the contents — but it is the same PowerShell-writer class that produced the deals.json BOM wipe. Any lock file whose *contents* ever become load-bearing inherits that bug.

### JARVIS — the bus has two writers with mismatched append semantics and mismatched error handling

- `bin/agents/_message.ps1:_Append-Bus` → `[System.IO.File]::AppendAllText` → OPEN_ALWAYS + GENERIC_WRITE + FileShare.Read [13][15]. Retries 8× with jitter, then **`Write-Warning` and `return`** — a dropped bus message with no non-zero exit.
- `jarvis-ui/apps/web/app/api/flag-answer/route.ts:216` → `fs.appendFile` → FILE_APPEND_DATA + all share flags [10]. **`catch {}` — no retry, no log.** The target is simply omitted from `dispatched` and the response reports partial success as success.

So the Node side is the weaker one, and it is the side carrying *Kenneth's own decisions* to agents. A PowerShell agent appending to the bus in the same instant holds a `FileShare.Read` handle; Node's open requests `GENERIC_WRITE`, conflicts, throws `EBUSY`, and the relay evaporates. Port `Add-LineSafe`'s retry (`_runner.ps1:57`) into `route.ts` and surface the failure in the API response rather than swallowing it. Same treatment for the `inbox.md` append at `:248` — note the asymmetry that PowerShell retries `inbox.md` 6× and Node retries it 0×.

`runtime/agent-bus-cursor.json` deserves a look for the same reason: a cursor file is by definition read-modify-write, and a lost cursor update is either replayed work or skipped work.

### Auctus — `deals.json`

The `writeDeals` temp+rename+retry path is correct and the comments are accurate. Two refinements from the primary sources: (a) the culprit is a **non-Node** handle (PowerShell / indexer / AV), because libuv deliberately shares delete access [10][9] — so excluding the vault from Windows Search + Defender real-time scan is a real mitigation, not superstition; (b) `writeDeals` is still a whole-file RMW, so under two concurrent cockpit saves a note can be lost *even with every rename succeeding*. Pipeline notes and `phone_verified` have both already been destroyed once each on this file. It is the highest-value candidate in the repo for either an append-only edit log or an actual SQLite file.

### Alt. Ego — this is the migration argument

Memory records Alt. Ego as running "flat-file stores to migrate before beta" on Supabase us-east-1. Everything above is the reason to finish that before a second user exists. A flat-file store with one user has no concurrency; a beta with fifty does, and Postgres hands him row-level locking, `SELECT … FOR UPDATE`, optimistic CAS via a `version` column, and SERIALIZABLE with 40001 retry — all things he would otherwise reimplement badly in Node on NTFS. This also lands the `[[2026-06-10-idempotency-keys-safe-retries]]` thread: an idempotency key stored in a JSON file is not idempotent, because the check and the insert are not atomic. It has to be a unique constraint.

### Rev Engine — same family, different substrate

The 2026-07-29 finding "in-memory rate limit is per-process only" is this brief's class with the file swapped for a heap: **state that is not actually shared behaves correctly in dev and fails silently under a second instance.** The generalized rule worth carrying: *before trusting any shared-state read, enumerate every process and thread that can write it.* For JARVIS's `runtime/` that enumeration is at least three runtimes — PowerShell/.NET, CPython (jarvis_voice), and Node (Next.js route handlers) — with different sharing modes, different append semantics, and different BOM defaults. Every one of those three differences has already caused a production incident here.

## How this connects to the wiki

- **Strengthens:** `[[2026-07-30-shape-validation-at-trust-boundaries]]` — that brief closed the read-side amplifier and explicitly flagged the unguarded `recordDecision` window; this one supplies the concurrency theory and the fix for it.
- **Strengthens:** `[[2026-06-17-concurrency-models-threads-vs-event-loop]]` — its "logical races across yield points" section is exactly the in-process half of this; the file-backed store is the concrete instance.
- **Strengthens:** `[[2026-06-14-transaction-isolation-levels-postgres-write-skew]]` — lost update is the anomaly the file store cannot prevent and Postgres can; this is the practical argument for the DB.
- **Strengthens:** `[[2026-06-10-idempotency-keys-safe-retries]]` — an idempotency key in a JSON file is not idempotent; the uniqueness must be enforced by something atomic.
- **Strengthens:** `[[jarvis]]`, `[[auctus-systems-and-ops]]`, `[[alt-ego]]`, `[[supabase]]`.
- **Contradicts:** the header comment in `jarvis-ui/apps/web/lib/network.ts:45` — "One writer per file means no cross-process lock is needed (unlike deals.ts)." Correct about processes, wrong about concurrent requests inside one process. Not a wiki page, but it is the load-bearing false belief.
- **New page worth writing:** `[[file-backed-state-concurrency]]` — the durable concept page: three-guarantee table, the RMW diagram, the Windows-vs-POSIX divergence table, the four fix designs ranked, and the four JARVIS incidents as the evidence base.
- **New page worth writing:** `[[toctou-race-conditions]]` — CWE-362/367 as a first-class concept, since it will keep recurring across auth checks, lock acquisition, and file access.

## Where we're uncertain

- **NTFS's actual atomicity for `MoveFileEx` replace is undocumented.** I could not find any Microsoft statement affirming or denying it. In practice it is almost certainly atomic on a local volume; on SMB/network shares assume nothing. Never cite "os.replace is atomic" in a Windows design review without this caveat.
- **NTFS mtime granularity** — I found no current primary source pinning it. Prefer content-hash CAS over mtime CAS regardless; this is a reason, not a measurement.
- **Version pins:** CPython source read from the `3.13` branch; local interpreter is 3.11.15, and `internal_rename` has been stable for years but I did not diff 3.11. libuv from `v1.x` HEAD (2026-08-07) — Kenneth's bundled Node may pin an older libuv; the `FILE_APPEND_DATA` and share-mode lines are longstanding but the exact bundled version is unverified. .NET source from `dotnet/runtime` `main`; PowerShell 5.1 runs on .NET Framework, not .NET Core, and I read the **Core** sources — *(unverified: whether .NET Framework's `File.AppendAllText` differs. Given `_message.ps1` may run under either `powershell.exe` (Framework) or `pwsh` (Core), confirm which before relying on the exact flags. The `FileShare.Read` behavior is consistent across both as far as I can tell.)*
- **I did not measure the `recordDecision` race**, I read it. A two-concurrent-POST test against `/api/network/decision` would confirm in about ten lines and should be written before the fix, not after.
- **fsync is out of scope here and unaddressed in the codebase.** Every temp+rename path in `deals.ts`/`network.ts` writes the temp file and renames without `fsync`ing either the file or the directory. That is a *durability* gap (power loss), distinct from everything above, and probably acceptable for this data — but it is unexamined.

## If Kenneth wants to push further

1. **Dossier: SQLite as the JARVIS state substrate.** Every file in `runtime/` that is read-modify-written is a table. `better-sqlite3` in Next.js + `System.Data.SQLite`/`PSSQLite` in PowerShell + `sqlite3` stdlib in Python gives all three runtimes one WAL-coordinated writer discipline, and deletes the retry loops, the BOM handling, the lock-file heuristics, and the shape guards in one move. The question worth answering is whether WAL mode behaves under three runtimes and Windows Defender.
2. **Pulse: write the two-concurrent-POST failing test first.** Reproduce the `recordDecision` lost update, then fix it, then keep the test. Ultron can cite the test rather than the argument on the next audit — which is the whole point of the Vision→Ultron handoff.

## Sources

Accessed 2026-08-07. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **POSIX.1-2017 / Open Group Base Specifications — `rename()`.** https://pubs.opengroup.org/onlinepubs/9699919799/functions/rename.html — "a link named *new* shall remain visible to other threads throughout the renaming operation and refer either to the file referred to by *new* or *old* before the operation began"; rationale: "That specification requires that the action of the function be atomic." Tier: **primary**.
2. **Linux `rename(2)` man page.** https://man7.org/linux/man-pages/man2/rename.2.html — "If newpath already exists, it will be atomically replaced, so that there is no point at which another process attempting to access newpath will find it missing"; EXDEV; RENAME_NOREPLACE. Tier: **primary**.
3. **CPython `Doc/library/os.rst` (3.13), `os.rename` / `os.replace`.** https://raw.githubusercontent.com/python/cpython/3.13/Doc/library/os.rst — "If successful, the renaming will be an atomic operation (this is a POSIX requirement)"; "On Windows, if *dst* exists a `FileExistsError` is always raised." The parenthetical is the load-bearing hedge. Tier: **primary**.
4. **CPython `Modules/posixmodule.c` (3.13), `internal_rename` at :5791.** https://raw.githubusercontent.com/python/cpython/3.13/Modules/posixmodule.c — `int flags = is_replace ? MOVEFILE_REPLACE_EXISTING : 0;` … `result = MoveFileExW(src->wide, dst->wide, flags);`. Proves `os.replace` on Windows is MoveFileEx. Tier: **primary**.
5. **Microsoft Learn — `MoveFileExW` (winbase.h).** https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-movefileexw — full `MOVEFILE_REPLACE_EXISTING` / `MOVEFILE_WRITE_THROUGH` semantics; the word "atomic" appears nowhere on the page. Tier: **primary**.
6. **Node.js `fs` documentation (v26.7.0), Promises API.** https://nodejs.org/docs/latest/api/fs.html — "These operations are not synchronized or threadsafe. Care must be taken when performing multiple concurrent modifications on the same file or data corruption may occur." Tier: **primary**.
7. **MITRE CWE-367: Time-of-check Time-of-use (TOCTOU) Race Condition.** https://cwe.mitre.org/data/definitions/367.html — description + mitigations ("do not perform a check before the use"; "ensure that locking occurs before the check"). ChildOf CWE-362. Tier: **primary**.
8. **MITRE CWE-362: Concurrent Execution using Shared Resource with Improper Synchronization.** https://cwe.mitre.org/data/definitions/362.html — the exclusivity/atomicity property definitions and the "interfering code sequence" framing. Tier: **primary**.
9. **SQLite — "Atomic Commit In SQLite".** https://www.sqlite.org/atomiccommit.html — rollback journal, fsync ordering, the OS assumptions, and the shared/reserved/exclusive lock protocol ("only a single process can be attempting to write to the database at one time"). The reference design for what Kenneth is hand-rolling. Tier: **primary**.
10. **Microsoft Learn — `CreateFileW` (fileapi.h), `dwShareMode`.** https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilew — "If this parameter is zero and CreateFile succeeds, the file or device cannot be shared and cannot be opened again until the handle… is closed"; `FILE_SHARE_DELETE` — "Delete access allows both delete and rename operations." Tier: **primary**.
11. **libuv `src/win/fs.c` (v1.x).** https://raw.githubusercontent.com/libuv/libuv/v1.x/src/win/fs.c — `:494-497` `FILE_APPEND_DATA` for `O_APPEND`; `:499-512` the deliberate all-share-modes comment; `:2337` `fs__rename` = `MoveFileExW(..., MOVEFILE_REPLACE_EXISTING)`. Tier: **primary**.
12. **Microsoft Learn — `FILE_RENAME_INFORMATION` (ntifs.h).** https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ntifs/ns-ntifs-_file_rename_information — "A file cannot be renamed if a file with the same name exists and has open handles"; `FILE_RENAME_POSIX_SEMANTICS` (Win10 RS1+) — "allow replacing a file even if there are existing handles to it." Tier: **primary**.
13. **libuv `src/win/error.c` (v1.x).** https://raw.githubusercontent.com/libuv/libuv/v1.x/src/win/error.c — `ERROR_SHARING_VIOLATION → UV_EBUSY`, `ERROR_LOCK_VIOLATION → UV_EBUSY`, `ERROR_ACCESS_DENIED → UV_EPERM`. Validates the `RENAME_RETRY_CODES` set. Tier: **primary**.
14. **.NET `System.Private.CoreLib/src/System/IO/File.cs` (main).** https://raw.githubusercontent.com/dotnet/runtime/main/src/libraries/System.Private.CoreLib/src/System/IO/File.cs — every read/write/append path opens with `FileShare.Read`; append paths use `OpenHandle(path, FileMode.Append, FileAccess.Write, FileShare.Read)`. No `FILE_SHARE_DELETE`. Tier: **primary**.
15. **.NET `SafeFileHandle.Windows.cs` (main), `CreateFile`.** https://raw.githubusercontent.com/dotnet/runtime/main/src/libraries/System.Private.CoreLib/src/Microsoft/Win32/SafeHandles/SafeFileHandle.Windows.cs — `fAccess` derived only from `FileAccess` (GENERIC_READ/GENERIC_WRITE); `if (mode == FileMode.Append) { mode = FileMode.OpenOrCreate; }`. `FILE_APPEND_DATA` is never requested. Tier: **primary**.
16. **POSIX.1-2017 — `write()`.** https://pubs.opengroup.org/onlinepubs/9699919799/functions/write.html — O_APPEND: "the file offset shall be set to the end of the file prior to each write and no intervening file modification operation shall occur"; and "does not specify the behavior of concurrent writes to a regular file from multiple threads, except that each write is atomic." Tier: **primary**.
17. **JARVIS repo, read directly 2026-08-07** — `jarvis-ui/apps/web/lib/network.ts`, `lib/deals.ts`, `app/api/flag-answer/route.ts`, `bin/agents/_runner.ps1`, `bin/agents/_message.ps1`, `runtime/locks/*.lock`. Tier: **primary** (own source).

### Triangulation notes

- **"Atomic replace is a POSIX guarantee, not a Windows one"**: triangulated across [1][2][3][4][5]. POSIX and Linux state it explicitly; CPython's docs attribute it to POSIX and CPython's source routes Windows to MoveFileEx; Microsoft's MoveFileEx page never claims it. Four sources converge; no source contradicts.
- **"Windows blocks rename over an open handle"**: [12] (kernel-level, definitive), [10] (`FILE_SHARE_DELETE` = "delete and rename"), [13] (the error codes it produces), and Kenneth's own reproduced deals.json incident. Converge.
- **"libuv shares delete access, .NET does not"** — the asymmetry that reframes the deals.json root cause: [11] vs [14]. Read both sources directly; they disagree by design, and libuv's comment says why. This is the claim I most want independently re-checked because it changes the mitigation.
- **"Append semantics differ between runtimes"**: [11] (`FILE_APPEND_DATA`) vs [15] (`OPEN_ALWAYS`+`GENERIC_WRITE`, no append flag), against the POSIX baseline in [16]. Two independent source trees, read directly. Caveat carried in Uncertainty: I read .NET Core, and PowerShell 5.1 is .NET Framework.
