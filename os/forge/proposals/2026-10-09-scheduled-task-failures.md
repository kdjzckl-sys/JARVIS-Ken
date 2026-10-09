# Scheduled-task failures, 10-08 10:23 and 10-09 07:01: finding

ANVIL, 2026-10-09. Routed by JARVIS (item 5 of the content-models thread). Diagnosis only. The cause is power, not config, so nothing was applied.

## Verdict

Both mass failures were caused by the laptop running on battery overnight. RAM was not the cause either night: none of the resource-exhaustion signatures (0xC000012D, 0xFFFF0000, 0xC0000142) appear, and the runner's commit gate deferred nothing.

| night | what the box did | evidence |
|---|---|---|
| 10-07 to 10-08 | **Battery ran flat. Windows powered off at 00:43 and stayed off until 10:14.** | Battery report: 10-07 23:14 at 20,920 mWh (Active, AC=0), then 10-08 00:34 at 2,990 mWh, then 00:43:31 Suspend at 880 mWh. System log: 1074 power-off (winlogon on behalf of SYSTEM, code 0x500ff) at 00:43:43, Kernel-General 13 shutdown at 00:43:51, boot (12) at 10:14:38. |
| 10-08 to 10-09 | **Unplugged at 00:30, then in Modern Standby from 00:58 and in battery "austerity" from 01:19 to 07:01.** No wake timer fired. | Kernel-Power 105 (power source change) at 00:30:26. Battery report: 00:30:36 AC=0, then 00:58 ConnectedStandby, then 01:20:16 Suspend, drawing ~1 Wh in 6 h because everything was frozen. Kernel-Power 506/507 at 01:19:51: *"Austerity Battery Drain Budget Exceeded"*. The next wake is at 07:01:08 (power source change, "AC/DC Display Burst"). |

The battery drain is the number to remember. Awake on battery, the box draws about 13 W: 10-07 23:14 to 10-08 00:34 burned 17.9 Wh in 80 min. The pack is 35.7 Wh full-charge, 41 Wh design, 463 cycles. So **a full battery buys about 2.5 hours of overnight fleet**. The battery has died three times in two days: 10-07 15:06 (890 mWh), 10-08 00:43 (880 mWh) and 10-08 12:05 (830 mWh).

## Why each signature appeared

- **0x800710E0 at 10-08 10:23 and 10-09 10:12.** This is the shepherd working as designed. `StartWhenAvailable=$false` makes Windows refuse a queued occurrence instead of dumping it, and `catchup-shepherd.ps1` replays refusals one per 5-min tick under the commit ceiling. Kenny's six market reads are skip-on-miss on purpose.
- **The 07:01:13 burst on 10-09.** Plugging in at 07:01:08 woke the box for a display burst. Every timer that came due during S0 low-power idle fired in the same second: Chairman, Inbox, Vision, Workout and Career-Sweep at 07:01:13, Autoresearch-* at 07:01:16. None of them were "missed" (S0 is technically on), so they launched instead of being refused. Then **the box went back into Modern Standby 56 seconds later** (07:02:09, Kernel-Power 506 "Idle Timeout"; the lid was closed). Agents started inside a 1-minute wake window.
- **Exit 1 with no trace.** Chairman at 07:01:13 left no runner log, no usage line and no inbox line. That means the runner died before its first ledger write. On 10-08 Kenny's afternoon runs died on `ENOTFOUND` at 17:18 (API unreachable, on battery) and on `no_brief` at 18:04 (a 35-min run that straddled the 17:34 standby). These are battery or standby casualties, not agent faults.
- **Why Chairman's brief was never replayed.** `catchup-shepherd.ps1` line 112 counts only launch-failure codes as a miss. A runner that exits 1 before it spends anything looks like "it ran", so the 05:00 executive brief was lost silently. That is the same silent-loss class as the 08-17 `0x800710E0` entry.

## What would fix it, by owner

1. **Kenneth (the actual fix): keep the box on AC overnight.** Every reliability fix since 06-27 (standby-ac 0, WakeToRun, wake timers, jitter, the shepherd) assumes AC. On battery, Windows' austerity mode overrides all of them, and at ~13 W awake no setting can keep a 35 Wh pack alive from 02:00 to 07:00. Making DC never sleep would only kill the battery sooner. That is the 10-07 night: dead at 00:43, then off for 9.5 h.
2. **Kenneth (diagnostics, needs admin): enable the Task Scheduler operational log.** Run `wevtutil sl Microsoft-Windows-TaskScheduler/Operational /e:true` from an elevated shell. ANVIL tried and got "Access is denied" because the session isn't elevated. Without that log, a runner that dies before its first ledger write (Chairman 07:01) leaves no evidence of why. Reversible with `/e:false`.
3. **ANVIL (code, staged, not applied): close the silent-loss gap in the shepherd.** Treat `LastTaskResult = 0x1` as a miss *only if* the usage ledger has no line for that agent at or after `LastRunTime`. If no ledger line exists, nothing spent and nothing filed, so a replay can't double-run. Sketch for `catchup-shepherd.ps1` after line 240:

   ```powershell
   if ($code -eq '1') {
       $agentTok = ($task.TaskName -replace '^JARVIS-Agent-','').ToLower()
       $since = $info.LastRunTime.ToString('yyyy-MM-ddTHH:mm:ss')
       $hit = Select-String -Path $usageLog -Pattern ("^(\S+) agent=$agentTok ") |
              Where-Object { $_.Matches[0].Groups[1].Value -ge $since } | Select-Object -First 1
       if (-not $hit) { $why = "exit 0x1 with no ledger line since $since - died before running" }
       else { continue }
   } elseif ($null -eq $code -or $launchFailure -notcontains $code) { continue }
   ```

   It needs a mapping check for the non-`Agent-` tasks (Daily-Brief, Goal-Runner) and a test on a scratch ledger before it goes live. That's ANVIL's to build once Kenneth says go.

## Manual recovery for today

The 05:00 Chairman executive brief never ran. If Kenneth wants it: `Start-ScheduledTask JARVIS-Agent-Chairman`. That costs one Chairman run, about $0.80 on recent runs. The 07:30 morning digest *did* land (`JARVIS/wiki/raw/agents/chairman/morning-digest-2026-10-09.md`).

## Reproduce

- `powercfg /batteryreport /xml /output <scratch>\br.xml /duration 4`, then read `RecentUsage/UsageEntry`.
- `Get-WinEvent -FilterHashtable @{LogName='System'; StartTime='2026-10-07 18:00'; Id=12,13,105,506,507,1074}`
- `runtime/catchup-state.json`: `JARVIS-Agent-Chairman` was last released for `2026-10-08T05:00`, so today's occurrence was never replayed.
