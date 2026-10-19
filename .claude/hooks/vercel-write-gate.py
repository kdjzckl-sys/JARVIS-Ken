"""vercel-write-gate.py -- PreToolUse gate for the four Vercel write tools.

Why (Ultron 2026-10-19, jarvis-mcp-vercel P1-1): VERCEL_ALLOW_WRITE is live in
.mcp.json, and every session started from the repo root loads the `vercel`
server, including the 32 scheduled headless agents that run under
--dangerously-skip-permissions and read untrusted web, mail and log text daily.
A flag can't tell those runs apart from Kenneth. This hook can:

  permission_mode bypassPermissions / dontAsk, or missing -> DENY
      (no human is there to ask, so the answer is no)
  any other mode, auto mode included                      -> ASK
      (Kenneth confirms every promote / rollback / redeploy / set_env)

Fails CLOSED: unparseable input denies, and the settings entry carries
`onFailure: "block"`, so a crash, a timeout or a missing interpreter blocks
the call instead of letting it run (Ultron re-verify 2026-10-19 N-1). The
matcher in .claude/settings.json sends only the four write tools here.

The prompt shows set_env's value. Kenneth can't judge a write he can't see,
and the value is already in the model's own tool call (re-verify N-2).
"""
import json
import sys

WRITE_TOOLS = {
    "mcp__vercel__vercel_promote",
    "mcp__vercel__vercel_rollback",
    "mcp__vercel__vercel_redeploy",
    "mcp__vercel__vercel_set_env",
}
NO_HUMAN_MODES = {"bypassPermissions", "dontAsk"}


def decide(event):
    tool = event.get("tool_name", "")
    if tool not in WRITE_TOOLS:
        return None
    mode = event.get("permission_mode")
    if not mode or mode in NO_HUMAN_MODES:
        return ("deny", f"Vercel writes need a human to confirm them, and this session runs as "
                        f"'{mode or 'unknown'}'. Leave the change for an interactive session "
                        f"(vercel-write-gate, Ultron 2026-10-19 P1-1).")
    args = event.get("tool_input") or {}
    shown = {k: (v[:300] + "...[truncated]" if isinstance(v, str) and len(v) > 300 else v) for k, v in args.items()}
    return ("ask", f"Vercel WRITE: {tool.rsplit('__', 1)[-1]} {json.dumps(shown, ensure_ascii=True)}")


def main():
    try:
        event = json.loads(sys.stdin.read() or "{}")
    except Exception:  # noqa: BLE001 - fail closed
        event = {"tool_name": next(iter(WRITE_TOOLS)), "permission_mode": None}
    verdict = decide(event)
    if verdict is None:
        return 0
    decision, reason = verdict
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason,
    }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
