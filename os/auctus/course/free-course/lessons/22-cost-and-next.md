# 22 · Cost per run, and what's next

**Module 8. Guardrails** · 9 min · Build: cost of one run measured, a weekly schedule written · Metric: dollars per run

## Cold open
"Last thing: what does all this cost to run? Most people never check, and then they get a bill, or hit a limit at 9 a.m. on a Monday."

## Talk track
- Measure one run. Claude Code's non-interactive mode can print its own cost estimate. On a subscription plan you don't pay per run, but the number tells you how fast you'll hit your limits. Codex and Gemini show usage in their own screens and plan pages.
- What drives the cost, in plain English:
  - **The handbook is sent with every request.** A 600-line `AGENTS.md` is paid for on every call. Keep it under 200 lines.
  - **What the model writes costs more than what it reads.** On Claude's API pricing, output costs several times as much as input. Short, structured outputs are cheaper and easier to check.
  - **Start fresh between unrelated jobs.** A long conversation gets resent each turn. In a session, clear it when you switch tasks; saved prompts run fresh anyway.
  - **Use the smaller model for mechanical jobs.** Sorting and formatting don't need the most expensive model. Checking numbers might.
  - **Every connected tool adds to every request.** Only keep the MCP servers you use.
- Then write your week down in `AGENTS.md`:
  - Monday 8:00, lead triage;
  - Wednesday, quote follow-ups;
  - Friday, the Friday page plus verify;
  - first of the month, the spend audit.
- Run them by hand for a month before scheduling anything.

## On screen

| | Measure one run |
|---|---|
| Claude Code | `claude -p "Follow the instructions in prompts/lead-triage.md" --allowedTools "Read,Write" --output-format json`, then read `total_cost_usd` |
| Codex | run it, then check usage in your ChatGPT or OpenAI account |
| Gemini | run it, then check usage in your Google AI Studio or plan page |

1. Measure the lead triage once.
2. Write the weekly schedule into `AGENTS.md`.
3. Recap the course: the baselines table now has before and after numbers in it.

## The prompt
```
Read the "Our numbers" table in AGENTS.md. For each task with a before and after, show the change in minutes per week and the total. Use only numbers in the table.
```

## What you should see
Your own before-and-after, in minutes a week. That's the course's whole result, measured by you.

## When it goes wrong
- **No "after" numbers.** You built it but didn't time it. Time one run this week and fill it in.
- **The cost surprised you.** Check the handbook length and the number of MCP servers first. Those are the usual culprits.

## Close
That's the course. If you want one sourced number a week about how businesses actually run, the newsletter is The Bottleneck at auctussystemsops.com/newsletter. And if you'd like to look at your numbers with me and see which workflow is worth building properly in your business, the 20-minute call is free at auctussystemsops.com. It's me on the call, not a sales team.
