# 09 · Run it again without chatting

**Module 3. First workflow** · 9 min · Build: a one-line command that runs the triage · Metric: T, minutes per run before vs after

## Cold open
"If you have to have a conversation every time, it's not a workflow, it's a habit. One command, same result, any morning."

## Talk track
- All three tools have a mode where you hand over a task and they run it and exit. No chat.
- The prompt is already saved in `prompts/`, so the command is short: "follow the instructions in this file".
- Writing files without anyone at the keyboard means giving permission ahead of time. Give the smallest permission that works: read and write files in this folder, nothing else.
- Once it runs cleanly by hand for a week, you can put it on a schedule (Task Scheduler on Windows, cron on Mac or Linux). I'd run it by hand that first week anyway. You learn more watching it.

## On screen

| | Command |
|---|---|
| Claude Code | `claude -p "Follow the instructions in prompts/lead-triage.md" --allowedTools "Read,Write"` |
| Codex | `codex exec "Follow the instructions in prompts/lead-triage.md"` |
| Gemini CLI | `gemini -p "Follow the instructions in prompts/lead-triage.md"` |

1. Delete yesterday's draft file.
2. Run the command for your tool.
3. Open the new draft. Compare it with yesterday's: same structure?

## The prompt
The same saved file as lesson 08. Nothing new to write.

## What you should see
The command runs, prints a short summary and exits. A new `drafts/leads-<date>.md` appears.

## When it goes wrong
- **Claude stops and says it needs permission.** The tool it wanted isn't in `--allowedTools`. Read which one, and only add it if you agree it should have it.
- **Codex says it can't write files.** It's running read-only. Check `codex exec --help` for the sandbox option that allows writing inside the folder, and use that one, not the "no sandbox" one.
- **Gemini waits for approval with nobody there.** In a script, no one can approve. Check `gemini --help` for the approval-mode option that auto-approves file edits only.
- **The output changes shape every run.** Make the prompt file stricter about the format: give it the exact headings.

## Close
Write down how long a run takes now. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next module: connecting your real data.
