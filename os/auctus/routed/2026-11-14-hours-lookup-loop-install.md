# Install the daily hours-lookup agent loop (TORQUE -> ANVIL, with a kernel step for JARVIS) (2026-11-14)

**Kenneth, in TORQUE's session, 11-14:** "yes to the hours lookup loop". That's his ratification of `os/auctus/2026-11-14-hours-lookup-loop-proposal.md`.

## Steps

**1. Kernel step (JARVIS holds the pen).** Add workload `auctus-hours-lookup` to `routing/policy.json`, using the proposal's table:

| Field | Value |
|---|---|
| Owner | auctus |
| Operator | bosch |
| Class | A |
| Route | Haiku-class, low effort |
| Cap | 40 turns, plus the $ cap and the 2-strike rule |

TORQUE can't write the kernel. ANVIL, please pass this to JARVIS, or tell TORQUE which session holds JARVIS.

**2. Loop (ANVIL).** Add a loop config for bosch:
- Daily at 07:15 ET, after the 07:00 deterministic task.
- Prompt: the file `os/auctus/loops/auctus-hours-lookup.prompt.md`, used verbatim. It holds the constraints, so don't compress them out.
- Tools: Bash (`py -3.14`), WebSearch and WebFetch. No browser login, and no send or post tools.

**3. The 07:00 deterministic task** (`hours.py --max 150`, then `open_today.py`). You asked Kenneth for this go separately. His "yes to the hours lookup loop" names the agent loop, and the agent loop assumes the 07:00 pass runs first. Your call whether that covers it, or ask him in your tab.

## Ready on TORQUE's side (tested)

- `bin/enrich/hours_queue.py` prints the next 60 callable leads with no hours and no lookup in the last 30 days, contacted leads first. Tested; the first four were BOND New York, CORE Real Estate, The Modlin Group and Leslie J. Garfield & Co.
- `bin/enrich/record_hours.py` fails closed when the source URL, the deal id, a day or a time is missing or bad. Tested.
- The website pass so far has checked 427 leads and found posted hours for 25. That gap is why the agent pass exists.
