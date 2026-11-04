# jarvis-muse v2: Muse as the remote channel between Kenneth and JARVIS

**Kenneth, 2026-11-04:** "i want muse to be the communicator of tasks and etc between me and my jarvis so it works whenever
i want it to when i don't have my computer."
**His decisions (same day, in answer to ANVIL):**
1. Task power = **capture + status**. A task sent through Muse lands in JARVIS's queue and gets routed. Nothing executes
   on words that came through Meta.
2. Approvals = **"yes it should everything i should be able to approve like my keel web app"**: approve from Muse.

Status at writing: **design only.** v1 (read-only notes, os/forge/muse-mcp/server.py) is built and inert behind the
ratification gate. v2 is not built. The box was out of memory at writing time (bash fork failed at commit >= 96%).

## What v2 adds (5 tools on the same gateway)
| Tool | Does | Writes | Class A to Meta |
|---|---|---|---|
| `send_to_jarvis(text)` | queues a task or note for JARVIS | `<state>/tasks.jsonl` (outside the repo) | Kenneth's own words |
| `task_status(id)` | queued / routed / done, plus where it went | none | status only |
| `get_brief()` | the command channel's A5 brief (NEEDS KENNETH, lanes, SENT AS YOU) through the egress filter | none | yes, filtered |
| `list_pending()` | items waiting for approval: lane, short summary, `hash16`, expiry. Recipient and names redacted | none | redacted |
| `decide(hash16, approve/reject, code)` | approve or reject one staged item with the 6-digit TOTP step-up | the command-channel ledger | the decision |

## How approvals work, and the one place ANVIL narrows "everything"
The approval core already has this path: `decide_by_prefix("approve <hash16> <code>")` (command-channel approvals.py:596).
The prefix must match exactly one pending, unexpired item. decide() then compares the full sha256 to the bytes on file and
requires a single-use TOTP step-up. v2 adds a third surface, `muse`, next to `teams` and `cockpit`.

- **Approve and reject: yes, through Muse, for every lane the core carries.** That is Kenneth's answer.
- **Edits: no, cockpit only.** An edit is new text, and Muse would be the one supplying it. That turns an approval channel
  into a way for Meta to put words in Kenneth's mouth. The core already treats an edit as a new item that needs its own
  approval. On Muse the edit verb is simply absent.
- **What Kenneth reads before approving:** Muse shows a redacted summary (recipient and third-party names stripped by the
  egress filter). The exact bytes, recipient included, are on the cockpit over Tailscale, which works on his phone away from
  the computer. Same pattern as the Teams card ("read the exact text on the cockpit; reply approve <hash16> <code>"). The
  hash he types binds the approval to those exact bytes.
- **Residual:** Muse controls what Kenneth sees on Muse. A compromised Muse can't stage new content (only JARVIS stages),
  but it could show item A's summary while submitting item B's hash, so B would be another JARVIS-drafted item. Lane caps
  and kill switches bound that, and every Muse approval is listed in the next brief under SENT AS YOU. Reading on the cockpit
  closes it.

## Where tasks go (kernel wiring, JARVIS's to apply)
The gateway writes ONLY to its own state dir. It never writes inbox.md or inbox/routed/ (kernel walls; a server ANVIL
wrote must not route around them). JARVIS adds one reader: /morning (or chairman's daily run) drains `<state>/tasks.jsonl`
into inbox.md and routes it as usual, writing the route back so `task_status` can answer. Proposal to JARVIS, not applied.

## Availability: what "whenever I want" can and can't mean
- JARVIS runs on the laptop. Asleep, on a dead battery or off means nothing answers. The keeper holds the box awake on AC.
  On battery under 20% it lets go by design.
- When the box is down, the tunnel is down and Muse's call fails fast. Muse runs in Meta's cloud, so it can hold the task
  and retry. That is the only off-box queue in this design.
- No JARVIS-side off-box queue: ultron's 2026-10-21 ruling (os/forge/audits/2026-10-21-cockpit-offbox-state-classes.md)
  says text never crosses off-box. A relay that stores tasks would need that ruling reopened.
- No push. An MCP server can't start a conversation with its client. Updates arrive when Kenneth asks Muse. Real push is
  the staged Twilio lane (os/forge/research/2026-10-21-voice-call-lane.md), which needs its own /decide.

## Must land before a Muse approval surface goes live
1. `/board` ratifies the expanded proposal (os/forge/proposals/2026-11-04-muse-mcp-class-a-egress.md, v2 addendum).
2. Command channel A2 carry-overs from ultron's 10-22 re-gate: **NEW-1** split a verify-only TOTP key so executors can't
   approve; **NEW-2** enable() with step-up + MAC'd .enabled + an ENABLE ledger line; move the TOTP seed out of
   jarvis-voice/.env into DPAPI and rotate it (Kenneth).
3. stark builds: the `muse` surface + identity model in approvals.py (no tenant GUID on Muse: a configured approver id bound
   to the Muse bearer token) and the 5 tools above, with tests and mutants.
4. ultron gates the core change and the gateway together (stark never self-certifies, and neither does ANVIL).
5. JARVIS wires the task-queue reader. Kenneth: token, serve, Tailscale Funnel to 127.0.0.1:3391, add the connector in Muse.

## Open, unverified
- How Muse takes an MCP server: third-party write-ups say Muse Code uses a settings file and the consumer app builds its own
  connectors. Not checked against Meta's docs.
- What Meta keeps from connector traffic (retention, training). The /board has to find out.
- Whether anything is staged in the approval core today. A listing of the state dir showed anchors/, lanes/ and ledger/
  before the shell failed. No items/ was seen. Probably nothing pending; unverified.
